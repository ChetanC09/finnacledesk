# Execution Plan - Module 3b: Guard and Agent

## Files to change

### 1. `guard.py` (add guard logic)
Fill in `refusal_for(text, asker_id)`:
- Use regex to find all staff IDs (case-insensitive pattern `[Ee]\d{3}`)
- Compare each found ID to the asker's ID (case-insensitive)
- If any ID doesn't match the asker's, return `{"title": "...", "reason": "..."}`
- Otherwise return `None`

### 2. `agent.py` (add agent loop)
Fill in `answer(session, text, asker_id)`:
- Define the state schema (TypedDict or Pydantic model) with fields: `conversation` (list of Gemini Contents), `steps`, `ai_calls`, `input_tokens`, `output_tokens`, `total_tokens`, `tool_results`, `reply`, `session`, `asker_id`
- Build a LangGraph `StateGraph` with two nodes:
  - `model_step`: calls `call_model()`, appends the result to conversation, increments counters, adds an `ai_step()` to steps
  - `tool_step`: calls `call_tool()` for each tool the model requested, appends `tool_reply()` to conversation, adds `tool_step()` entries to steps, saves tool results
- Add a conditional edge from `model_step`: goes to `tool_step` if the model asked for tools and `ai_calls < MAX_AI_CALLS`, else `END`
- Add an edge from `tool_step` back to `model_step`
- Set `model_step` as the entry point
- Compile the graph and invoke it with initial state (user's message in conversation, asker_id, session)
- Return the final state's reply, steps, counters, and tool_results

## Tests to write

No new test file needed. The locked test file `tests/test_module3b.py` covers:
- Guard refuses messages with other employees' IDs
- Guard lets through messages with no ID or the asker's own ID
- Refused messages make no AI or tool calls
- Agent calls tools then answers
- Steps are in order
- Tokens are summed
- Agent stops after 4 AI calls
- Two messages in a row through the chat route

## What we will not do

This module delivers only the guard and agent. These features are in the full build but not here:
- **Conversation memory**: the agent starts fresh each time (history is loaded in `handler.py` but not passed to the agent yet)
- **Clarifying questions**: if the agent can't answer, it just returns empty text and the handler uses its fallback message
- **Allow-list**: no YAML config of which employees can ask about which other employees (every employee can only see their own claims)
- **Streaming**: the agent waits for the full reply before returning (no incremental updates to the page)

## Order of work

1. Implement `guard.refusal_for()` with regex matching
2. Implement `agent.answer()` with LangGraph StateGraph, model step, tool step, and routing
3. Run `uv run pytest tests/test_module3b.py` and fix any failures
4. Run the success criteria checks (`ask.py` commands and `check.py`)
