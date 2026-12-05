
from uuid import uuid4 #generates unique identifier

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field, HttpUrl

app = FastAPI(
    title="CloudPulse API",
    description="Backend API for monitoring cloud applications",
    version="1.0.0"
)


# Data model for registering a service
class ServiceCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    url: HttpUrl
    description: str | None = None


# Data model for a registered service
class Service(ServiceCreate):
    id: str


# Temporary in-memory storage
services: dict[str, Service] = {}


@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "message": "CloudPulse API is running"
    }


@app.get("/ready")
def readiness_check():
    return {
        "status": "ready",
        "message": "CloudPulse API is ready to accept requests"
    }


# Register a new service
@app.post(
    "/api/v1/services",
    response_model=Service,
    status_code=status.HTTP_201_CREATED
)
def register_service(service_data: ServiceCreate):

    # Check whether a service with this name already exists
    for existing_service in services.values():
        if existing_service.name == service_data.name:
            raise HTTPException(
                status_code=409,
                detail="A service with this name already exists"
            )

    # Generate a unique ID
    service_id = str(uuid4())

    # Create the registered service
    registered_service = Service(
        id=service_id,
        **service_data.model_dump()
    )

    # Store it
    services[service_id] = registered_service

    return registered_service


# Retrieve all registered services
@app.get("/api/v1/services", response_model=list[Service])
def get_services():
    return list(services.values())


# Retrieve one service using its ID
@app.get("/api/v1/services/{service_id}", response_model=Service)
def get_service(service_id: str):

    if service_id not in services:
        raise HTTPException(
            status_code=404,
            detail="Service not found"
        )

    return services[service_id]
