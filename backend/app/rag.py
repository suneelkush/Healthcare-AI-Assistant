import os
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS

from app.embeddings import get_embedding_model
from app.utils import load_documents
from app.config import DATA_PATH, VECTOR_DB_PATH
from app.logger import logger

embedding_model = get_embedding_model()


def ingest_documents():
    logger.info("Loading documents...")

    docs = load_documents(DATA_PATH)

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    texts = []
    metadatas = []

    for doc in docs:
        chunks = splitter.split_text(doc["text"])

        for chunk in chunks:
            texts.append(chunk)
            metadatas.append({
                "source": doc["source"]
            })

    logger.info("Generating embeddings...")

    vectorstore = FAISS.from_texts(
        texts=texts,
        embedding=embedding_model,
        metadatas=metadatas
    )

    os.makedirs(VECTOR_DB_PATH, exist_ok=True)

    vectorstore.save_local(VECTOR_DB_PATH)

    logger.info("Documents ingested successfully")


def retrieve_context(question):
    logger.info("Loading vector database...")

    vectorstore = FAISS.load_local(
        VECTOR_DB_PATH,
        embedding_model,
        allow_dangerous_deserialization=True
    )

    docs = vectorstore.similarity_search(question, k=3)

    context = ""
    sources = []

    for doc in docs:
        context += doc.page_content + "\n"

        sources.append({
            "document": doc.metadata.get("source"),
            "chunk": doc.page_content
        })

    return context, sources
