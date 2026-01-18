import hashlib
from kb.embed import embed_text
from kb.store import vector_store
from infra.redis_client import redis_client

CACHE_TTL = 60 * 10  # 10 minutes

async def search_knowledge(query: str):
    cache_key = f"search:{hashlib.md5(query.encode()).hexdigest()}"

    cached = redis_client.get(cache_key)
    if cached:
        return cached.split("|||")

    embedding = await embed_text(query)
    results = vector_store.search(embedding)

    redis_client.setex(
        cache_key,
        CACHE_TTL,
        "|||".join(results)
    )

    return results
