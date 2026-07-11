"""
Main Application Entry Point.

Exposes a FastAPI endpoint to trigger the autonomous rerouting workflow.
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict, Any
import time

from poc.graph.workflow import build_workflow

app = FastAPI(title="Autonomous Rerouting API", description="Senior Software Engineer POC")
workflow = build_workflow()

class TelemetryPayload(BaseModel):
    order_id: str
    location: str
    urgency: str

@app.post("/api/v1/reroute")
async def trigger_reroute(payload: TelemetryPayload) -> Dict[str, Any]:
    """
    Ingests structured telemetry and triggers the routing graph.
    """
    start_time = time.time()
    
    state = {
        "order_id": payload.order_id,
        "location": payload.location,
        "urgency": payload.urgency,
        "planner_attempts": 0,
        "executor_attempts": 0,
        "intervention_needed": False,
        "tool_calls": [],
        "logs": []
    }
    
    try:
        final_state = workflow.invoke(state)
        latency = time.time() - start_time
        
        return {
            "status": "success",
            "latency_sec": round(latency, 2),
            "final_state": {
                "order_id": final_state.get("order_id"),
                "selected_carrier": final_state.get("selected_carrier"),
                "execution_status": final_state.get("execution_status"),
                "intervention_needed": final_state.get("intervention_needed"),
                "logs": final_state.get("logs", [])
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
