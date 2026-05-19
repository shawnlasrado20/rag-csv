from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(title="rag-csv", description="")
app.include_router(router, prefix="/api/v1")
