
import pymupdf as fitz

from backend.pdf_extractor import extract_pdf_text


def test_extract_pdf_text(tmp_path):

    # Step 1: Create a sample PDF
    pdf_path = tmp_path / "college_info.pdf"

    document = fitz.open()

    page = document.new_page()

    page.insert_text(
        (50, 50),
        "ABC Engineering College"
    )

    page.insert_text(
        (50, 100),
        "Admission fees: Rs. 50000"
    )

    document.save(pdf_path)

    document.close()

    # Step 2: Extract text from the PDF
    result = extract_pdf_text(pdf_path)

    # Step 3: Check extracted information
    assert "ABC Engineering College" in result

    assert "Admission fees: Rs. 50000" in result

    assert "Page 1" in result

import backend.crawler as crawler


def test_fetch_pdf(monkeypatch):

    # Create a sample PDF in memory
    document = fitz.open()

    page = document.new_page()

    page.insert_text(
        (50, 50),
        "ABC College Admission Information"
    )

    pdf_bytes = document.tobytes()

    document.close()

    # Create a fake PDF response
    class FakeResponse:

        headers = {
            "Content-Type": "application/pdf",
            "Content-Length": str(len(pdf_bytes))
        }

        def raise_for_status(self):
            pass

        def iter_content(self, chunk_size):
            yield pdf_bytes

    def fake_get(*args, **kwargs):
        return FakeResponse()

    monkeypatch.setattr(
        crawler.requests,
        "get",
        fake_get
    )

    # Run PDF downloader
    result = crawler.fetch_pdf(
        "https://example.com/college.pdf"
    )

    # Verify extracted information
    assert "text" in result

    assert "ABC College Admission Information" in result["text"]
