import fitz  # PyMuPDF


def extract_text_from_pdf(file_path):
    text = ""

    try:
        doc = fitz.open(file_path)

        for page in doc:
            text += page.get_text()

        return clean_text(text)

    except Exception as e:
        print("Error reading PDF:", e)
        return None


def clean_text(text):
    # Basic cleaning
    text = text.replace('\n', ' ')
    text = text.replace('\t', ' ')
    text = " ".join(text.split())  # remove extra spaces
    return text.lower()