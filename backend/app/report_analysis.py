
import fitz

def extract_text_from_pdf(pdf_path):

    doc = fitz.open(pdf_path)

    text = ""

    for page in doc:
        text += page.get_text()

    return text


def analyze_report(text):

    text = text.lower()

    result = []

    if "glucose" in text:
        result.append(
            "High glucose may indicate diabetes."
        )

    if "blood pressure" in text:
        result.append(
            "Blood pressure should be monitored."
        )

    if "cholesterol" in text:
        result.append(
            "High cholesterol risk detected."
        )

    if not result:
        result.append(
            "No major issue detected."
        )

    return result