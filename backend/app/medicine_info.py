
medicine_db = {

    "paracetamol": {
        "use": "Fever and pain relief",
        "dosage": "500mg after food"
    },

    "cetirizine": {
        "use": "Allergy treatment",
        "dosage": "10mg at night"
    }
}

def get_medicine_info(name):

    name = name.lower()

    if name in medicine_db:
        return medicine_db[name]

    return {
        "message": "Medicine not found"
    }