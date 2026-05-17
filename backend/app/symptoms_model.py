
disease_data = {
    "fever cough headache": "Flu",
    "chest pain shortness breath": "Heart Disease",
    "thirst frequent urination": "Diabetes",
    "skin rash itching": "Allergy"
}

def predict_disease(symptoms):

    symptoms = symptoms.lower()

    for key in disease_data:
        if key in symptoms:
            return disease_data[key]

    return "Unknown Condition"