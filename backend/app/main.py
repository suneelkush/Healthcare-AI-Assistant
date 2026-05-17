from fastapi import (
    FastAPI,
    UploadFile,
    File
)

from fastapi.middleware.cors import CORSMiddleware

from app.models import (
    ChatRequest,
    ChatResponse
)

from app.agent import generate_response

from app.symptoms_model import (
    predict_disease
)

from app.medicine_info import (
    get_medicine_info
)

from app.emergency import (
    detect_emergency
)

from app.hospital import (
    get_hospitals
)

from app.report_analysis import (
    extract_text_from_pdf,
    analyze_report
)

app = FastAPI()

# =====================================
# CORS
# =====================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =====================================
# HOME
# =====================================

@app.get("/")
async def home():

    return {
        "message":
        "Healthcare AI Assistant Running"
    }

# =====================================
# CHAT AI
# =====================================

@app.post(
    "/ask",
    response_model=ChatResponse
)

async def ask_question(
    request: ChatRequest
):

    # Emergency detection

    if detect_emergency(
        request.question
    ):

        return ChatResponse(
            answer=
            "🚨 Medical emergency detected. Please contact emergency services immediately."
        )

    response = generate_response(
        request.question,
        request.chat_history
    )

    return ChatResponse(
        answer=response
    )

# =====================================
# SYMPTOM PREDICTION
# =====================================

@app.post("/predict")

async def predict(data: dict):

    symptoms = data["symptoms"]

    disease = predict_disease(
        symptoms
    )

    return {
        "predicted_disease":
        disease
    }

# =====================================
# MEDICINE INFO
# =====================================

@app.get("/medicine/{name}")

async def medicine(name: str):

    result = get_medicine_info(
        name
    )

    return result

# =====================================
# HOSPITALS
# =====================================

@app.get("/hospitals")

async def hospitals():

    return {
        "nearby_hospitals":
        get_hospitals()
    }

# =====================================
# PDF REPORT UPLOAD
# =====================================

@app.post("/upload-report")

async def upload_report(
    file: UploadFile = File(...)
):

    file_path = (
        f"temp_{file.filename}"
    )

    with open(
        file_path,
        "wb"
    ) as f:

        f.write(
            await file.read()
        )

    text = extract_text_from_pdf(
        file_path
    )

    analysis = analyze_report(
        text
    )

    return {

        "filename":
        file.filename,

        "report_text":
        text[:1000],

        "analysis":
        analysis
    }