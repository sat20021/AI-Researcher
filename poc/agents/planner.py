"""
Planner Node.

Determines if a reroute is strictly necessary and sets the strategy.
"""

from typing import Dict, Any
from poc.models.state import WorkflowState
from poc.utils.logger import format_log

def create_plan(state: WorkflowState) -> Dict[str, Any]:
    """
    Evaluates the urgency and current attempts to formulate a plan.
    """
    attempts = state.get("planner_attempts", 0) + 1
    
    logs = [format_log("Planner", f"Attempt {attempts} to formulate strategy.")]
    
    # If we've tried planning too many times, escalate to fallback
    if attempts > 3:
        logs.append(format_log("Planner", "Max planner attempts reached."))
        return {
            "intervention_needed": True,
            "planner_attempts": attempts,
            "logs": logs
        }
        
    return {
        "planner_attempts": attempts,
        "logs": logs
    }
