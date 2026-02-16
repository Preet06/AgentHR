from fastapi import FastAPI
from config import settings
import uvicorn

app = FastAPI(title=settings.APP_NAME)

@app.get("/")
async def root():
    return {"message": f"Welcome to {settings.APP_NAME}"}

@app.get("/health")
async def health_check():
    return {
        "status": "ok", 
        "message": "Service is healthy",
        "debug_mode": settings.DEBUG
    }

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=settings.DEBUG)
