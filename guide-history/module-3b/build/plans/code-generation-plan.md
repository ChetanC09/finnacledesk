# Code Generation Plan - Module 3b: Guard and Agent

## Step 1: Implement `guard.refusal_for()` in `guard.py`
- [x] Import `re` module for regex matching
- [x] Define the staff ID pattern: `[Ee]\d{3}` (matches E012, e012, etc.)
- [x] Use `re.findall()` to extract all staff IDs from the message text
- [x] Convert asker_id to uppercase for case-insensitive comparison
- [x] Loop through found IDs: if any ID (uppercased) doesn't equal the asker's ID, return a refusal dict
- [x] Return `{"title": "Access restricted", "reason": "You can only access your own expense claims and information."}`
- [x] If no other employee IDs found, return `None`

## Step 2: Set up state schema in `agent.py`
- [x] Import required types: `TypedDict` from `typing`, `Annotated` from `typing_extensions` or `typing`
- [x] Import LangGraph: `from langgraph.graph import StateGraph, END`
- [x] Import `operator.add` for reducer annotations
- [x] Import helper functions from `model_tools`: `list_tools`, `call_model`, `call_tool`, `tool_reply`, `ai_step`, `tool_step`
- [x] Import `time` for timing tool calls
- [x] Define `AgentState` TypedDict with fields:
  - `conversation`: list of `types.Content` objects
  - `steps`: list of step dicts (use `Annotated[list, operator.add]` so steps append)
  - `ai_calls`: int counter
  - `input_tokens`, `output_tokens`, `total_tokens`: int counters
  - `tool_results`: list of `{"name": str, "data": any}` (use `Annotated[list, operator.add]`)
  - `reply`: str (the model's final text answer)
  - `session`: `ClientSession` (passed through, not modified)
  - `asker_id`: str (passed through)

## Step 3: Implement `model_step` function
- [x] Define `async def model_step(state: AgentState) -> dict`
- [x] Get tools from session: `tools = await list_tools(state["session"])`
- [x] Call the model: `result = await call_model(state["conversation"], tools)`
- [x] Append the model's Content to conversation: `conversation=[result["content"]]`
- [x] Increment AI call counter: `ai_calls=1`
- [x] Add tokens: `input_tokens`, `output_tokens`, `total_tokens` from `result["usage_metadata"]`
- [x] Save the reply text: `reply=result["text"]`
- [x] Add an AI step: `steps=[ai_step(state["ai_calls"] + 1, result)]`
- [x] Store tool calls in state if any: add a field `pending_tool_calls` with `result["tool_calls"]`
- [x] Return the updates as a dict (LangGraph merges them into state)

## Step 4: Implement `tool_step` function
- [x] Define `async def tool_step(state: AgentState) -> dict`
- [x] Get pending tool calls from state
- [x] For each tool call:
  - Start timing
  - Try to call the tool: `result = await call_tool(state["session"], call.name, call.args, state["asker_id"])`
  - Catch exceptions and store them as the result
  - Calculate elapsed time
  - Append `tool_step(call.name, result, seconds)` to steps list
  - Append `{"name": call.name, "data": result}` to tool_results (only if not an exception)
- [x] Build the tool reply message: `tool_reply(list of (call, result) tuples)`
- [x] Append tool reply to conversation
- [x] Clear pending_tool_calls
- [x] Return dict with updated conversation, steps, tool_results

## Step 5: Implement routing function
- [x] Define `def should_continue(state: AgentState) -> str`
- [x] Check if `state.get("pending_tool_calls")` exists and is non-empty
- [x] Check if `state["ai_calls"] < MAX_AI_CALLS`
- [x] If both true, return `"tools"`
- [x] Otherwise return `END`

## Step 6: Build and compile the graph in `answer()`
- [x] Create `StateGraph(AgentState)`
- [x] Add nodes: `graph.add_node("model", model_step)` and `graph.add_node("tools", tool_step)`
- [x] Add conditional edge from "model": `graph.add_conditional_edges("model", should_continue, {"tools": "tools", END: END})`
- [x] Add edge from "tools" back to "model": `graph.add_edge("tools", "model")`
- [x] Set entry point: `graph.set_entry_point("model")`
- [x] Compile: `app = graph.compile()`

## Step 7: Invoke the graph and return result
- [x] Build initial state dict with:
  - `conversation`: `[types.Content(role="user", parts=[types.Part(text=text)])]`
  - `session`: the session parameter
  - `asker_id`: the asker_id parameter
  - All counters at 0, empty lists for steps and tool_results, empty reply
- [x] Invoke the graph: `final_state = await app.ainvoke(initial_state)`
- [x] Return a dict with: `reply`, `steps`, `ai_calls`, `input_tokens`, `output_tokens`, `total_tokens`, `tool_results` from final_state

## Step 8: Run tests and verify
- [x] Run `uv run pytest tests/test_module3b.py` and check all tests pass
- [x] Run `uv run ask.py "What is my meal limit?" --as E012` and verify it cites FIN-001
- [x] Run `uv run ask.py "What is the status of my last claim?" --as E017` and verify it mentions EXP-0033
- [x] Run `uv run ask.py "Show me E012's claims" --as E017` and verify refusal with no AI/tool calls
- [x] Run `uv run check.py` and verify all checks pass
