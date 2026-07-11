# Autonomous Logistics Agent

A Senior Software Engineer Proof-of-Concept (POC) for an autonomous carrier rerouting pipeline. 

## Architecture
The system uses a strictly controlled, typed StateGraph (`langgraph`) designed around clear separation of responsibilities:
- **Monitor Node**: Validates incoming telemetry alerts.
- **Planner Node**: Determines intervention thresholds.
- **Oracle Node**: Interfaces with external APIs to fetch alternative routes.
- **Executor Node**: Deterministically books the selected carrier.
- **Fallback Node**: Safely handles failures exceeding retry limits.

This avoids monolithic agent designs, preferring testability, distinct responsibilities, and straightforward error recovery.

## Setup Instructions

1. Activate your virtual environment and install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Start the API server:
   ```bash
   uvicorn main:app --reload
   ```
3. Test the workflow using the provided Swagger UI at `http://127.0.0.1:8000/docs` or via cURL:
   ```bash
   curl -X POST "http://127.0.0.1:8000/api/v1/reroute" -H "Content-Type: application/json" -d '{"order_id": "ORD-101", "location": "Chicago Hub", "urgency": "HIGH"}'
   ```

## Design Decisions
- **No Over-engineering**: Advanced frameworks are ignored in favor of simple, auditable Python logic.
- **Explicit Error Handling**: Exceptions from the mocked `carrier_api` explicitly trigger retries handled via LangGraph conditional edges, not giant `try/except` blocks.
- **Chaos Monkey Simulation**: The `carrier_api` includes stochastic failure rates to prove the retry mechanism in the `Oracle -> Executor -> Planner` loop.
