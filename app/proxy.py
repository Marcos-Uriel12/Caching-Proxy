import httpx
import redis
import json
import os

redis_client = redis.from_url(os.getenv("REDIS_URL", "redis://localhost:6379"))

async def get_cached_response(url: str):
    cached = redis_client.get(url)
    if cached:
        return json.loads(cached), True
    
    async with httpx.AsyncClient() as client:
        response = await client.get(url)
        data = response.json()
    
    redis_client.setex(url, 300, json.dumps(data))
    return data, False