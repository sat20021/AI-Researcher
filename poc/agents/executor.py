"""
Executor Node.

Deterministically calls the tool to book the selected carrier.
"""

from typing import Dict, Any
from poc.models.state import WorkflowState
from poc.tools.carrier_api import book_carrier, CarrierAPIException
from poc.utils.logger import format_log

def execute_action(state: WorkflowState) -> Dict[str, Any]:
    """
    Attempts to book the carrier chosen by the Oracle.
    """
    attempts = state.get("executor_attempts", 0) + 1
    selected_carrier = state.get("selected_carrier")
    order_id = state.get("order_id")
    
    logs = [format_log("Executor", f"Execution attempt {attempts} for {selected_carrier}")]
    tool_calls = [{"tool": "book_carrier", "args": {"order_id": order_id, "carrier_id": selected_carrier}}]
    
    try:
        result = book_carrier(order_id, selected_carrier)
        logs.append(format_log("Executor", result))
        
        return {
            "executor_attempts": attempts,
            "execution_status": "SUCCESS",
            "tool_calls": tool_calls,
            "logs": logs
        }
    except CarrierAPIException as e:
        logs.append(format_log("Executor", f"Execution Failed: {str(e)}"))
        
        # Determine if we should escalate to fallback
        intervention = attempts >= 3
        
        return {
            "executor_attempts": attempts,
            "intervention_needed": intervention,
            "tool_calls": tool_calls,
            "logs": logs
        }
