import pytesseract

from pdf2image import convert_from_path

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


POPPLER_PATH = r"E:\poppler-26.02.0\Library\bin"


def extract_pdf_text(pdf_path):

    images = convert_from_path(

        pdf_path,

        poppler_path=POPPLER_PATH

    )

    text = ""

    for image in images:

        page = pytesseract.image_to_string(image)

        text += page + "\n"

    return text


def analyze_blood_report(pdf_path):

    text = extract_pdf_text(pdf_path)

    return text