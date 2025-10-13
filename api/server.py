"""FastAPI Server - REST API."""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict
import asyncio
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).parent.parent))

from core.swarm_director import SwarmDirector
from core.consent_gate import ConsentError
from scripts.audit_log import AuditLogger

app = FastAPI(
    title="Auxilium Intellectus API",
    description="Swarm AI Orchestration System",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class AuditRequest(BaseModel):
    task: str
    target: str = "localhost"
    mode: str = "dryrun"
    consent: bool = False


@app.get("/")
async def root():
    return {
        "service": "Auxilium Intellectus Swarm API",
        "status": "operational",
        "version": "1.0.0"
    }


@app.get("/health")
async def health_check():
    return {"status": "healthy"}


@app.post("/audit/run")
async def run_audit(request: AuditRequest):
    """Run swarm audit."""
    try:
        director = SwarmDirector(
            consent=request.consent,
            mode=request.mode
        )
        
        results = await director.run_full_audit(request.task, request.target)
        
        return {
            "status": "success",
            "audit_id": results["audit_id"],
            "results": results
        }
    
    except ConsentError as e:
        raise HTTPException(status_code=403, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/audit/stats")
async def get_audit_stats():
    """Get audit statistics."""
    audit_logger = AuditLogger()
    return audit_logger.get_stats()


if __name__ == "__main__":
    import uvicorn
    print("\n🚀 Starting API Server on http://localhost:8000")
    print("📚 API Docs: http://localhost:8000/docs\n")
    uvicorn.run(app, host="0.0.0.0", port=8000)
