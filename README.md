# rag-csv

A RAG (Retrieval-Augmented Generation) API that lets you upload CSV files and ask questions about their contents using OpenAI and LangChain.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate  # Mac/Linux
.venv\Scripts\activate     # Windows

pip install -r requirements.txt
```

## Configure

Add your OpenAI API key to `.env`:
```
OPENAI_API_KEY=your_key_here
```

## Run

```bash
uvicorn app.main:app --reload
```

## Endpoints

| Method | Endpoint       | Description                          |
|--------|----------------|--------------------------------------|
| GET    | /api/v1/       | Health check                         |
| POST   | /api/v1/load   | Upload a CSV file for processing     |
| POST   | /api/v1/ask    | Ask a question about an uploaded CSV |

## Example Requests

```bash
# Health check
curl http://localhost:8000/api/v1/

# Upload a CSV
curl -X POST http://localhost:8000/api/v1/load \
  -F "file=@data.csv"

# Ask a question
curl -X POST http://localhost:8000/api/v1/ask \
  -H "Content-Type: application/json" \
  -d '{"collection_id": "<id-from-load>", "question": "What are the top entries?"}'
```
