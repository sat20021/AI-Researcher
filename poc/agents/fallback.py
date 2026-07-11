"""
Fallback Node.

Handles errors that cannot be resolved automatically, alerting human operators.
"""

from typing import Dict, Any
from poc.models.state import WorkflowState
from poc.utils.logger import format_log

def handle_fallback(state: WorkflowState) -> Dict[str, Any]:
    """
    Logs the critical failure and marks the execution as failed requiring human intervention.
    """
    logs = [format_log("Fallback", "Pipeline exhausted all retries. Escalating to human dispatcher.")]
    
    return {
        "execution_status": "FAILED_REQUIRES_HUMAN",
        "logs": logs
    }
