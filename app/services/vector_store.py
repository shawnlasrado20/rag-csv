import os
import shutil
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from app.core.config import settings

openai_embeddings = OpenAIEmbeddings(api_key=settings.openai_api_key)


def save_vector_store(collection_id: str, documents):
    vector_store = FAISS.from_documents(documents, openai_embeddings)
    vector_store.save_local(os.path.join(settings.storage_path, collection_id))


def load_vector_store(collection_id: str):
    path = os.path.join(settings.storage_path, collection_id)
    return FAISS.load_local(
        path,
        openai_embeddings,
        allow_dangerous_deserialization=True
    )


def collection_exists(collection_id: str) -> bool:
    path = os.path.join(settings.storage_path, collection_id)
    return os.path.exists(path)


def delete_vector_store(collection_id: str):
    path = os.path.join(settings.storage_path, collection_id)
    shutil.rmtree(path)
