import hashlib
import numpy as np
from infra.redis_client import redis_client

CACHE_TTL = 60 * 60 * 24  # 24 hours

async def embed_text(text: str) -> list[float]:
    cache_key = f"embed:{hashlib.md5(text.encode()).hexdigest()}"

    cached = redis_client.get(cache_key)
    if cached:
        return [float(x) for x in cached.split(",")]

    # Mock embedding (as before)
    h = hashlib.sha256(text.encode()).digest()
    vec = np.frombuffer(h, dtype=np.uint8).astype("float32")
    vec = vec / np.linalg.norm(vec)
    embedding = vec.tolist()

    redis_client.setex(
        cache_key,
        CACHE_TTL,
        ",".join(map(str, embedding))
    )

    return embedding
