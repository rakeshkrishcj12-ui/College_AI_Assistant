
import requests
import backend.crawler as crawler

from backend.crawler import extract_page_content, fetch_page


# TEST 1: Extract webpage content
def test_extract_page_content():

    html = """
    <html>
        <head>
            <title>ABC Engineering College</title>
        </head>
        <body>
            <h1>Welcome to ABC College</h1>
            <p>We offer Engineering courses.</p>
            <a href="/admissions">Admissions</a>
            <a href="/documents/fees.pdf">Fees PDF</a>
            <script>Unwanted JavaScript</script>
        </body>
    </html>
    """

    result = extract_page_content(
        html,
        "https://www.abccollege.edu.in/"
    )

    assert result["title"] == "ABC Engineering College"
    assert "Welcome to ABC College" in result["text"]
    assert "Engineering courses" in result["text"]
    assert "https://www.abccollege.edu.in/admissions" in result["page_links"]
    assert "https://www.abccollege.edu.in/documents/fees.pdf" in result["pdf_links"]
    assert "Unwanted JavaScript" not in result["text"]


# TEST 2: Fetch webpage
def test_fetch_page(monkeypatch):

    class FakeResponse:

        text = """
        <html>
            <head>
                <title>Test College</title>
            </head>
            <body>
                <h1>Welcome to Test College</h1>
            </body>
        </html>
        """

        url = "https://example.com"

        def raise_for_status(self):
            pass

    def fake_get(*args, **kwargs):
        return FakeResponse()

    monkeypatch.setattr(requests, "get", fake_get)

    result = fetch_page("https://example.com")

    assert result["title"] == "Test College"
    assert "Welcome to Test College" in result["text"]


# TEST 3: Multi-page website crawling
def test_crawl_website(monkeypatch):

    def fake_validate(url):
        return True, "Valid URL", url

    def fake_fetch(url):

        if url == "https://example.com":
            return {
                "title": "Example College",
                "text": "Welcome to Example College",
                "page_links": ["https://example.com/admissions"],
                "pdf_links": []
            }

        if url == "https://example.com/admissions":
            return {
                "title": "Admissions",
                "text": "Admission information",
                "page_links": [],
                "pdf_links": []
            }

        return {"error": "Page not found"}

    monkeypatch.setattr(crawler, "validate_college_url", fake_validate)
    monkeypatch.setattr(crawler, "fetch_page", fake_fetch)

    result = crawler.crawl_website(
        "https://example.com",
        max_pages=5
    )

    assert len(result) == 2
    assert result[0]["title"] == "Example College"
    assert result[1]["title"] == "Admissions"


# TEST 4: Website and PDF integration
def test_crawl_website_with_pdf(monkeypatch):

    def fake_validate(url):
        return True, "Valid URL", url

    def fake_fetch_page(url):
        return {
            "title": "ABC Engineering College",
            "text": "Welcome to ABC College",
            "page_links": [],
            "pdf_links": [
                "https://example.com/admission.pdf"
            ]
        }

    def fake_fetch_pdf(pdf_url):
        return {
            "text": "Admission fees: Rs. 50000"
        }

    monkeypatch.setattr(crawler, "validate_college_url", fake_validate)
    monkeypatch.setattr(crawler, "fetch_page", fake_fetch_page)
    monkeypatch.setattr(crawler, "fetch_pdf", fake_fetch_pdf)

    result = crawler.crawl_website(
        "https://example.com",
        max_pages=5
    )

    assert len(result) == 1
    assert result[0]["title"] == "ABC Engineering College"
    assert len(result[0]["pdf_contents"]) == 1
    assert "Admission fees: Rs. 50000" in result[0]["pdf_contents"][0]["text"]
