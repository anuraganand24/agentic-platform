from core.config import *   # 🔥 MUST BE FIRST (env, config, paths)

from fastapi import FastAPI
from models.schemas import AgentRequest

from kb.ingest import ingest_document
from kb.search import search_knowledge

from agent_grpc.agent_client import execute_agent_via_grpc


app = FastAPI()


@app.post("/execute-agent")
async def execute_agent(request: AgentRequest):
    """
    API Gateway:
    - Receives HTTP request
    - Delegates execution to gRPC agent service
    """
    result = await execute_agent_via_grpc(request.tasks)
    return {"result": result}


@app.post("/ingest-doc")
async def ingest(doc: dict):
    """
    Knowledge ingestion endpoint
    """
    await ingest_document(doc["text"])
    return {"status": "ingested"}


@app.get("/query-kb")
async def query_kb(q: str):
    """
    Direct KB query (debug / inspection)
    """
    results = await search_knowledge(q)
    return {"results": results}
