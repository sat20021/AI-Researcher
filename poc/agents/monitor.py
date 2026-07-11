"""
Monitor Node.

Validates the incoming state to ensure required telemetry fields are present.
Returns the updated state with initial tracking metrics.
"""

from typing import Dict, Any
from poc.models.state import WorkflowState
from poc.utils.logger import format_log

def monitor_telemetry(state: WorkflowState) -> Dict[str, Any]:
    """
    Validates initial state parameters.
    """
    logs = [format_log("Monitor", f"Received telemetry for order {state.get('order_id')}")]
    
    order_id = state.get("order_id")
    location = state.get("location")
    
    if not order_id or not location:
        logs.append(format_log("Monitor", "Missing critical telemetry data. Escalating."))
        return {
            "intervention_needed": True,
            "logs": logs
        }
        
    return {
        "intervention_needed": False,
        "logs": logs
    }
