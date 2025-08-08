import asyncio
import time
import httpx
from fastapi import FastAPI
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI()

@app.get("/simulated-io")
async def simulated_io_endpoint():

    start_time = time.time()
    logger.info("Starting simulated I/O operation...")
    
    # Simulate a 2-second I/O delay
    await asyncio.sleep(2)
    
    end_time = time.time()
    wait_time = end_time - start_time
    logger.info(f"Simulated I/O operation finished. Wait time: {wait_time:.2f} seconds")
    
    return {"message": "Simulated I/O complete", "wait_time": f"{wait_time:.2f} seconds"}

@app.get("/real-io")
async def real_io_endpoint():

    start_time = time.time()
    logger.info("Starting real I/O operation (calling external API)...")
    
    async with httpx.AsyncClient() as client:
        try:
      
            response = await client.get("https://jsonplaceholder.typicode.com/posts/1")
            response.raise_for_status()  
            data = response.json()
        except httpx.RequestError as exc:
            logger.error(f"An error occurred while requesting {exc.request.url!r}.")
            return {"error": "Failed to fetch data from external API"}

    end_time = time.time()
    wait_time = end_time - start_time
    logger.info(f"Real I/O operation finished. Wait time: {wait_time:.2f} seconds")
    
    return {
        "message": "Real I/O complete",
        "wait_time": f"{wait_time:.2f} seconds",
        "external_data": data
    }

@app.get("/")
def read_root():
    return {"message": "I/O-bound demo. Use /simulated-io or /real-io"}
