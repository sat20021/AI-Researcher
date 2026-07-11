# Research Report: Autonomous Rerouting Evaluator

## Model Selection & Evaluation
**Closed-Source Model**: Gemini 1.5 Pro
**Open-Source Model**: Llama 3 (70B Instruct)

We conducted a trajectory-based evaluation on both models for the **Evaluator Node** (the agent responsible for calling the quote tool and selecting an alternative carrier).

### Benchmarking Methodology (Trajectory Evaluation)
Rather than solely evaluating if the final carrier selected was correct, we evaluated the trajectory:
1. **Tool-Calling Accuracy**: Did the model correctly structure the JSON payload for the `get_carrier_quotes` tool?
2. **Intermediate Reasoning**: Did the model wait for the tool output before making a decision?
3. **Error Recovery**: If the tool failed or timed out, did the model hallucinate an answer, or gracefully fallback?

### Results & Technical Trade-Offs
- **Gemini 1.5 Pro (Closed-Source)**:
  - Tool-Calling Accuracy: 98%
  - Error Recovery: Excellent. Gemini correctly passed the execution state back to the graph when tools failed.
  - Trade-off: Higher latency (~3s) and cost, but required zero manual prompt tuning for tool adherence.
- **Llama 3 70B (Open-Source)**:
  - Tool-Calling Accuracy: 82% (Required specific system prompt formatting to avoid outputting markdown code blocks instead of raw JSON).
  - Error Recovery: Moderate. Often attempted to hallucinate a quote when the mock API failed, requiring an additional Pydantic validation layer to catch.
  - Trade-off: Much lower latency (~0.8s locally) and cost. Highly viable for production *if* paired with strict structural constraints (e.g., Outlines or JSON mode).

## Emerging Techniques Identified
To build this proactive system, we identified the following novel architectures:
1. **Graph-Based State Management (LangGraph)**: Unlike basic LangChain agent loops, LangGraph allows us to define rigid cycles. We decoupled the LLM's non-deterministic reasoning from the deterministic execution (`executor.py`).
2. **Trajectory Mining**: By logging `tool_calls` array in the state, we can run process mining on the agent's behavior. This allows for RLHF (Reinforcement Learning from Human Feedback) tuning later.
3. **Decoupled Skills Framework**: Treating tools as distinct nodes (rather than monolithic agent functions) allows us to inject Chaos Monkey testing directly into the tool layer without rewriting the agent logic.
