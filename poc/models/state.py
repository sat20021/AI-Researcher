"""
State Definition.

Defines the typed dictionary that serves as the state for the LangGraph workflow.
"""

from typing import TypedDict, List, Dict, Any, Annotated
import operator
from langgraph.graph.message import add_messages

def append_to_list(existing: List, new: List) -> List:
    if not existing:
        return new
    return existing + new

class WorkflowState(TypedDict):
    """
    Represents the internal state of the logistics routing pipeline.
    """
    # Core telemetry data
    order_id: str
    location: str
    urgency: str
    
    # Decisions and attempts
    selected_carrier: str
    planner_attempts: int
    executor_attempts: int
    
    # Flow control and outcome
    intervention_needed: bool
    execution_status: str
    
    # LLM and Observability
    llm_messages: Annotated[list, add_messages]
    tool_calls: Annotated[List[Dict[str, Any]], append_to_list]
    logs: Annotated[List[str], append_to_list]
