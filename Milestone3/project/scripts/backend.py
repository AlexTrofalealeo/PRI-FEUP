from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import requests
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware

from query_embedding import text_to_embedding, solr_knn_query

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins (for local development, restrict in production)
    allow_credentials=True,
    allow_methods=["*"],  # Allow all HTTP methods (GET, POST, etc.)
    allow_headers=["*"],  # Allow all headers
)

# Define the Pydantic model to accept the input text from the frontend
class QueryRequest(BaseModel):
    query_text: str

@app.post("/query")
async def query_solr(request: QueryRequest):
    query_text = request.query_text
    embedding = text_to_embedding(query_text)

    solr_endpoint = "http://localhost:8983/solr"
    collection = "movies"

    try:
        results = solr_knn_query(solr_endpoint, collection, embedding, query_text)
        docs = results.get("response", {}).get("docs", [])
        if not docs:
            raise HTTPException(status_code=404, detail="No results found.")
        return {"results": docs}
    except requests.HTTPError as e:
        raise HTTPException(status_code=e.response.status_code, detail=e.response.text)

