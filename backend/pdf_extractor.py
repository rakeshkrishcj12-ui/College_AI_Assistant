
import pymupdf

def extract_pdf_text(pdf_path):

    # Step 1: Open the PDF file
    document = pymupdf.open(pdf_path)

    # Step 2: Create an empty text container
    extracted_text = ""

    # Step 3: Read every page
    for page_number, page in enumerate(document, start=1):

        page_text = page.get_text()

        extracted_text += (
            f"\n--- Page {page_number} ---\n"
            + page_text
        )

    # Step 4: Close the PDF
    document.close()

    # Step 5: Return extracted text
    return extracted_text
