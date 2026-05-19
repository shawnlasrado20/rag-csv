from fastapi import HTTPException, UploadFile
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_classic.chains.combine_documents import create_stuff_documents_chain
from langchain_classic.chains.retrieval import create_retrieval_chain
from app.services.vector_store import load_vector_store, collection_exists, save_vector_store
from app.core.config import settings
from langchain_community.document_loaders.csv_loader import CSVLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from app.models import LoadResponse, AskResponse
import uuid
import os



def load_csv(csv_file: UploadFile) -> str:
    try:
        file_path = f"temp_{uuid.uuid4()}.csv"
        with open(file_path, "wb") as f:
            f.write(csv_file.file.read())
        loader = CSVLoader(file_path=file_path)
        documents = loader.load()
        os.remove(file_path)
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
        texts = text_splitter.split_documents(documents)
        id = str(uuid.uuid4())
        save_vector_store(id, texts)
        return LoadResponse(message="CSV file loaded successfully", collection_id=id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error loading CSV file: {e}")
    
def ask_question(collection_id: str, question: str) -> AskResponse:
    try:
        if not collection_exists(collection_id):
            raise HTTPException(status_code=404, detail=f"Collection {collection_id} not found")
        vector_store = load_vector_store(collection_id)
        retriever = vector_store.as_retriever(search_kwargs={"k": 4})
        model = ChatOpenAI(model="gpt-4o-mini", api_key=settings.openai_api_key)
        prompt = ChatPromptTemplate.from_template(
            "Answer the question based on the context below.\n\nContext: {context}\n\nQuestion: {input}"
        )
        document_chain = create_stuff_documents_chain(model, prompt)
        retrieval_chain = create_retrieval_chain(retriever, document_chain)
        response = retrieval_chain.invoke({"input": question})
        return AskResponse(answer=response["answer"], sources=[doc.metadata.get("source", "unknown") for doc in response["context"]]    )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error asking question: {e}")
    