from fastapi import FastAPI
from fastapi.responses import JSONResponse
from app.proxy import get_cached_response
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

@app.get("/proxy")
async def proxy(url: str):
    data, from_cache = await get_cached_response(url)
    return JSONResponse(
        content=data,
        headers={"X-Cache": "HIT" if from_cache else "MISS"}
    )
    
@app.delete("/cache")
async def clear_cache(url: str):
    from app.proxy import redis_client
    deleted = redis_client.delete(url)
    if deleted:
        return {"message": "Cache cleared"}
    return {"message": "No cache found for this URL"}