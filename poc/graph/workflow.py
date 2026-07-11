"""
Workflow Graph.

Defines the LangGraph StateGraph, wiring the nodes together and setting conditional edges.
"""

from langgraph.graph import StateGraph, START, END
from poc.models.state import WorkflowState
from poc.agents.monitor import monitor_telemetry
from poc.agents.planner import create_plan
from poc.agents.oracle import query_oracle
from poc.agents.executor import execute_action
from poc.agents.fallback import handle_fallback

def build_workflow():
    """
    Constructs and compiles the StateGraph for logistics rerouting.
    """
    workflow = StateGraph(WorkflowState)
    
    # Add Nodes
    workflow.add_node("Monitor", monitor_telemetry)
    workflow.add_node("Planner", create_plan)
    workflow.add_node("Oracle", query_oracle)
    workflow.add_node("Executor", execute_action)
    workflow.add_node("Fallback", handle_fallback)
    
    # Edges
    workflow.add_edge(START, "Monitor")
    
    # Conditional logic after Monitor
    def route_from_monitor(state: WorkflowState):
        if state.get("intervention_needed"):
            return "Fallback"
        return "Planner"
        
    workflow.add_conditional_edges("Monitor", route_from_monitor, {"Planner": "Planner", "Fallback": "Fallback"})
    
    # Conditional logic after Planner
    def route_from_planner(state: WorkflowState):
        if state.get("intervention_needed"):
            return "Fallback"
        return "Oracle"
        
    workflow.add_conditional_edges("Planner", route_from_planner, {"Oracle": "Oracle", "Fallback": "Fallback"})
    
    # Conditional logic after Oracle
    def route_from_oracle(state: WorkflowState):
        if not state.get("selected_carrier"):
            # Oracle failed to find a carrier, bounce back to Planner to retry or escalate
            return "Planner"
        return "Executor"
        
    workflow.add_conditional_edges("Oracle", route_from_oracle, {"Planner": "Planner", "Executor": "Executor"})
    
    # Conditional logic after Executor
    def route_from_executor(state: WorkflowState):
        if state.get("execution_status") == "SUCCESS":
            return END
        if state.get("intervention_needed"):
            return "Fallback"
        # Otherwise, execution failed but we haven't hit max retries, go back to Oracle
        return "Oracle"
        
    workflow.add_conditional_edges("Executor", route_from_executor, {END: END, "Fallback": "Fallback", "Oracle": "Oracle"})
    
    workflow.add_edge("Fallback", END)
    
    return workflow.compile()
