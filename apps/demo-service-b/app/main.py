from fastapi import FastAPI, HTTPException
import httpx

app = FastAPI()
fault_active=False

@app.get("/health")
def health():
    return {"status":"ok"}

@app.get("/ready")
def ready():
    try:
        response = httpx.get("http://127.0.0.1:8000/ready", timeout=2.0)
        response.raise_for_status()
    except httpx.HTTPError:
        raise HTTPException(status_code=503, detail="Service A is unavailable")

    return {"status": "ready"}

@app.get("/api/work")
def work():
    try:
        response = httpx.get("http://127.0.0.1:8000/api/data", timeout=2.0)
        response.raise_for_status()
    except httpx.HTTPError:
        raise HTTPException(status_code=503, detail="Service A is unavailable")

    return {"service": "demo-service-b", "upstream":response.json()}

