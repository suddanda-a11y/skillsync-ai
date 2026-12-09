
import fitz


def extract_text_from_pdf(uploaded_file):

    # Read PDF file bytes
    pdf_bytes = uploaded_file.getvalue()

    # Open PDF using PyMuPDF
    document = fitz.open(
        stream=pdf_bytes,
        filetype="pdf"
    )

    # Extract text from every page
    extracted_text = ""

    for page in document:
        extracted_text += page.get_text() + "\n"

    # Close PDF
    document.close()

    return extracted_text
