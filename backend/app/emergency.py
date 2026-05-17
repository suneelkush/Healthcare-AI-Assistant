
danger_keywords = [

    "heart attack",
    "blood vomiting",
    "suicide",
    "unconscious",
    "severe chest pain"
]

def detect_emergency(text):

    text = text.lower()

    for word in danger_keywords:

        if word in text:
            return True

    return False