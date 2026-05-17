from langchain_community.embeddings import HuggingFaceEmbeddings
from app.config import MODEL_NAME


def get_embedding_model():
    return HuggingFaceEmbeddings(
        model_name=MODEL_NAME
    )
