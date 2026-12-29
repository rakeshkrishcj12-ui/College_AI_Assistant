
import requests
import pymupdf

from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from collections import deque

from backend.url_validator import validate_college_url


# MODULE 1: Extract webpage content
def extract_page_content(html, page_url):

    soup = BeautifulSoup(html, "html.parser")

    # Remove unnecessary elements
    for element in soup(["script", "style", "nav", "footer"]):
        element.decompose()

    # Extract webpage title
    title = (
        soup.title.get_text(strip=True)
        if soup.title
        else "No title"
    )

    # Extract readable text
    text = soup.get_text(separator=" ", strip=True)

    # Store discovered links
    page_links = []
    pdf_links = []

    base_domain = urlparse(page_url).netloc.lower()

    for link in soup.find_all("a", href=True):

        full_url = urljoin(page_url, link["href"])
        parsed_link = urlparse(full_url)

        if parsed_link.scheme not in ("http", "https"):
            continue

        # Identify PDF links
        if parsed_link.path.lower().endswith(".pdf"):

            if full_url not in pdf_links:
                pdf_links.append(full_url)

        # Identify internal webpage links
        elif parsed_link.netloc.lower() == base_domain:

            if full_url not in page_links:
                page_links.append(full_url)

    return {
        "title": title,
        "text": text,
        "page_links": page_links,
        "pdf_links": pdf_links
    }


# MODULE 2: Fetch webpage
def fetch_page(url):

    try:

        response = requests.get(
            url,
            timeout=15,
            headers={
                "User-Agent": "CollegeAI-Assistant/1.0"
            }
        )

        response.raise_for_status()

        return extract_page_content(
            response.text,
            response.url
        )

    except requests.RequestException as error:

        return {
            "error": str(error)
        }


# MODULE 3: Download and extract PDF
def fetch_pdf(pdf_url):

    try:

        response = requests.get(
            pdf_url,
            timeout=20,
            headers={
                "User-Agent": "CollegeAI-Assistant/1.0"
            },
            stream=True,
            allow_redirects=False
        )

        response.raise_for_status()

        # Check PDF content type
        content_type = response.headers.get(
            "Content-Type", ""
        ).lower()

        if "application/pdf" not in content_type:

            return {
                "error": "The requested file is not a PDF."
            }

        # Maximum PDF size: 10 MB
        max_size = 10 * 1024 * 1024

        content_length = response.headers.get("Content-Length")

        if content_length:

            try:

                if int(content_length) > max_size:

                    return {
                        "error": "PDF exceeds the 10 MB limit."
                    }

            except ValueError:

                return {
                    "error": "Invalid PDF content length."
                }

        # Download PDF content
        pdf_content = bytearray()

        for chunk in response.iter_content(chunk_size=8192):

            if not chunk:
                continue

            pdf_content.extend(chunk)

            if len(pdf_content) > max_size:

                return {
                    "error": "PDF exceeds the 10 MB limit."
                }

        # Verify PDF signature
        if not pdf_content.startswith(b"%PDF-"):

            return {
                "error": "Invalid PDF file."
            }

        # Open PDF
        document = pymupdf.open(
            stream=bytes(pdf_content),
            filetype="pdf"
        )

        extracted_text = ""

        try:

            # Extract text from every page
            for page_number, page in enumerate(document, start=1):

                extracted_text += (
                    f"\n--- Page {page_number} ---\n"
                    + page.get_text()
                )

        finally:

            document.close()

        return {
            "text": extracted_text
        }

    except (
        requests.RequestException,
        ValueError,
        pymupdf.FileDataError
    ) as error:

        return {
            "error": str(error)
        }


# MODULE 4: Crawl multiple college website pages
def crawl_website(start_url, max_pages=20, max_pdfs=10):

    # Create webpage queue
    pages_to_visit = deque([start_url])

    # Track visited webpages
    visited_pages = set()

    # Track downloaded PDF URLs
    visited_pdfs = set()

    # Store extracted information
    all_pages = []

    # Track total PDF download attempts
    pdf_count = 0

    # Visit webpages
    while pages_to_visit and len(visited_pages) < max_pages:

        current_url = pages_to_visit.popleft()

        if current_url in visited_pages:
            continue

        # Validate webpage URL
        is_valid, message, clean_url = validate_college_url(
            current_url
        )

        if not is_valid:
            continue

        # Stay within the original website
        if (
            urlparse(clean_url).netloc.lower()
            != urlparse(start_url).netloc.lower()
        ):
            continue

        visited_pages.add(clean_url)

        # Fetch webpage
        result = fetch_page(clean_url)

        if "error" in result:
            continue

        # Store webpage information
        page_data = {
            "url": clean_url,
            "title": result["title"],
            "text": result["text"],
            "pdf_links": result["pdf_links"],
            "pdf_contents": []
        }

        # Download and extract linked PDFs
        for pdf_url in result["pdf_links"]:

            # Skip duplicate PDFs
            if pdf_url in visited_pdfs:
                continue

            # Stop after reaching PDF limit
            if pdf_count >= max_pdfs:
                break

            visited_pdfs.add(pdf_url)
            pdf_count += 1

            pdf_result = fetch_pdf(pdf_url)

            if "error" in pdf_result:
                continue

            # Append each PDF only once
            page_data["pdf_contents"].append({
                "url": pdf_url,
                "text": pdf_result["text"]
            })

        # Store webpage and PDF information
        all_pages.append(page_data)

        # Add internal links to queue
        for link in result["page_links"]:

            if (
                link not in visited_pages
                and link not in pages_to_visit
            ):
                pages_to_visit.append(link)

    return all_pages
