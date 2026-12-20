
from pypdf import PdfReader
from docx import Document as DocxDocument


def extract_text(file_path, filename):
    extension = filename.lower().split(".")[-1]

    if extension == "pdf":
        reader = PdfReader(file_path)

        text = ""
        for page in reader.pages:
            text += page.extract_text() or ""

        return text

    elif extension == "txt":
        with open(file_path, "r", encoding="utf-8") as file:
            return file.read()

    elif extension == "docx":
        document = DocxDocument(file_path)

        text = ""
        for paragraph in document.paragraphs:
            text += paragraph.text + "\n"

        return text

    else:
        raise ValueError("Unsupported file format")
