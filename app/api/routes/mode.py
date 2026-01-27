from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Dict, Any
from app.data.ingestion import DataIngestion
from app.security.key_manager import key_manager

router = APIRouter()
ingestion = DataIngestion()

class ModeRequest(BaseModel):
    mode: str  # offline, scraping, online

class ApiKeyRequest(BaseModel):
    service: str
    key: str

@router.post("/mode")
async def set_mode(request: ModeRequest):
    """Set the operating mode for data ingestion."""
    try:
        ingestion.set_mode(request.mode)
        return {"status": "success", "mode": request.mode}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/mode")
async def get_mode():
    """Get the current operating mode."""
    return {"mode": ingestion.get_mode()}

@router.get("/status")
async def get_status():
    """Get status of all data providers and scraping sources."""
    return {
        "providers": ingestion.get_provider_status(),
        "scraping": ingestion.get_scraping_status()
    }

@router.post("/keys")
async def add_api_key(request: ApiKeyRequest):
    """Add an API key for a service."""
    try:
        key_manager.store_key(request.service, "api_key", request.key)
        return {"status": "success", "message": f"API key added for {request.service}"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/keys")
async def list_api_keys():
    """List all stored API keys by service."""
    try:
        services = key_manager.list_services()
        keys = {}
        for service in services:
            key = key_manager.get_key(service, "api_key")
            if key:
                keys[service] = {"api_key": "***"}  # Mask the actual key
        return keys
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.delete("/keys/{service}/{key_name}")
async def delete_api_key(service: str, key_name: str):
    """Delete a specific API key."""
    try:
        key_manager.delete_key(service, key_name)
        return {"status": "success", "message": f"API key deleted for {service}"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))