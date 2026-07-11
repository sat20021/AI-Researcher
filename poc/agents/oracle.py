"""
Oracle Node.

Interfaces with external tools to gather carrier alternatives and select the optimal route.
"""

from typing import Dict, Any
from poc.models.state import WorkflowState
from poc.tools.carrier_api import fetch_alternative_carriers, CarrierAPIException
from poc.utils.logger import format_log

def query_oracle(state: WorkflowState) -> Dict[str, Any]:
    """
    Fetches alternative quotes and selects the cheapest option that meets criteria.
    """
    location = state.get("location", "UNKNOWN")
    urgency = state.get("urgency", "LOW")
    
    logs = [format_log("Oracle", f"Querying tools for {location} with urgency {urgency}")]
    tool_calls = [{"tool": "fetch_alternative_carriers", "args": {"location": location, "urgency": urgency}}]
    
    try:
        quotes = fetch_alternative_carriers(location, urgency)
        
        # Simple selection logic: cheapest quote
        best_quote = min(quotes, key=lambda x: x["cost"])
        selected_carrier = best_quote["carrier_id"]
        
        logs.append(format_log("Oracle", f"Selected {selected_carrier} for {best_quote['cost']} USD."))
        
        return {
            "selected_carrier": selected_carrier,
            "tool_calls": tool_calls,
            "logs": logs
        }
    except CarrierAPIException as e:
        # Retry logic will be handled by the graph routing back to Planner
        logs.append(format_log("Oracle", f"Tool Error: {str(e)}"))
        return {
            "tool_calls": tool_calls,
            "logs": logs
        }
