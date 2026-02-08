from fastapi import FastAPI
import uvicorn

app = FastAPI(title="AgentHR API")

@app.get("/")
async def root():
    return {"message": "Welcome to AgentHR API"}

@app.get("/health")
async def health_check():
    return {"status": "ok", "message": "Service is healthy"}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
