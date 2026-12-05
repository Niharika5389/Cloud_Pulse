from fastapi import FastAPI, HTTPException

app = FastAPI()
fault_active=False

@app.get("/health")
def health():
    return {"status":"ok"}

@app.get("/ready")
def ready():
        if (fault_active):
              raise HTTPException(status_code=503,detail="Simulated outage")
        return {"status":"ready"}

@app.get("/api/data")
def data():
      if fault_active:
        raise HTTPException(status_code=503, detail="Simulated outage")
      return {"service": "demo-service-a", "value": 42}

@app.post("/admin/fault")
def enable_fault():
    global fault_active
    fault_active = True
    return {"fault_active": fault_active}

@app.post("/admin/clear")
def clear_fault():
    global fault_active
    fault_active = False
    return {"fault_active": fault_active}