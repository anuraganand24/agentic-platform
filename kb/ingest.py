from kb.embed import embed_text
from kb.store import VectorStore

vector_store = VectorStore()

def chunk_text(text: str, chunk_size: int = 500):
    return [text[i:i+chunk_size] for i in range(0, len(text), chunk_size)]

async def ingest_document(text: str):
    chunks = chunk_text(text)
    for chunk in chunks:
        embedding = await embed_text(chunk)
        vector_store.add(embedding, chunk)
