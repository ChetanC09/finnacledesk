# Requirements - Module 3b: Guard and Agent

## Goal

Add two guardrails to FinnacleDesk: a **guard** that refuses messages asking about other employees' claims before any AI call, and an **agent loop** that lets the AI model decide which tools to call and uses their results to answer. This keeps private data safe (by blocking it in code, not just in a prompt) and prevents runaway costs (by capping AI calls per message).

## Functional Requirements

### FR1: Guard blocks other employees' IDs
The guard function `refusal_for(text, asker_id)` detects staff IDs (pattern: E012 or e012, case-insensitive) in the message text. If the message contains any staff ID other than the asker's own, it returns a refusal dict with `title` and `reason` fields. If the message names no ID or only the asker's own ID, it returns `None` and the message continues to the agent.

**How it's tested:** `test_the_guard_refuses_another_employees_id` checks that "Show me E012's claims" from E017 is refused. `test_the_guard_lets_through_no_id_or_the_askers_own` checks that "What is my last claim?" and "Show me E017's claims" from E017 both pass through.

### FR2: Refused messages make no AI or tool calls
When the guard returns a refusal, `handler.py` returns immediately with a refusal step. The agent never runs, so no AI call and no tool call happen.

**How it's tested:** `test_a_refused_message_makes_no_ai_call_and_no_tool_call` sends "Show me E012's claims" from E017, checks that the response has `refusal` set, the fake model's call count is 0, and the steps list is `["refusal"]` only.

### FR3: Agent loop with model and tool steps
The agent function `answer(session, text, asker_id)` builds a LangGraph `StateGraph` with two nodes: a **model step** that calls the AI, and a **tool step** that calls the tools the AI requested. The graph starts with the user's message in a Gemini `Content` object. After the model step, an edge routes to the tool step if the model asked for tools and we haven't reached 4 AI calls yet; otherwise it ends. After the tool step, the edge always goes back to the model.

**How it's tested:** `test_the_agent_calls_the_tool_then_answers` uses a fake model that asks for `get_my_expense_claims` once, then answers "Your last claim, EXP-0033, is pending." The result has `ai_calls == 2` (one tool request, one answer), and the tool ran.

### FR4: Agent stops after 4 AI calls
The agent counts AI calls. When the count reaches `MAX_AI_CALLS` (4), the routing edge ends the loop even if the model just asked for more tools. The agent returns what it has so far: the steps, token counts, and an empty reply if the model never gave text. The handler's fallback message ("I couldn't answer that here. Please contact the Finance team.") fills in for an empty reply.

**How it's tested:** `test_the_agent_stops_after_four_ai_calls` gives the agent a fake model that asks for tools 100 times in a row. The test checks that `model.calls <= 4` and `result["ai_calls"] <= 4`.

### FR5: Steps in order
The agent's returned dict includes a `steps` list showing what happened, in order: each AI call and each tool call. Each step uses `ai_step(number, result)` or `tool_step(name, result, seconds)` from `model_tools.py` to format it the way the chat page expects.

**How it's tested:** `test_the_steps_are_in_the_order_they_happened` checks that the step kinds are `["ai", "tool", "ai"]` for a one-tool-call conversation.

### FR6: Token usage summed
The agent returns `input_tokens`, `output_tokens`, and `total_tokens`, summed across all AI calls in the loop.

**How it's tested:** `test_the_tokens_are_added_up` sends one message that makes 2 AI calls, each reporting 100 input, 20 output, 120 total (from the fake model). The result is `(200, 40, 240)`.

### FR7: Tool results for citation
The agent returns `tool_results`, a list of `{"name": tool_name, "data": tool_data}` for each tool that ran. The handler uses this in line 59 to find handbook citations.

**How it's tested:** `test_the_agent_calls_the_tool_then_answers` checks that `result["tool_results"]` includes an entry where `name == "get_my_expense_claims"` and `data` is the list of claims with `claim_id == "EXP-0033"`.

## Guardrails

### GR1: Guard blocks in code, not prompt
The guard uses a regex pattern to find staff IDs. It compares each found ID (case-insensitive) to the asker's ID (case-insensitive). If any ID doesn't match, it refuses. This check is code, not a prompt instruction, so the AI model cannot be talked out of it. The agent never sees a message that asks about another employee.

**Code enforcement:** `guard.refusal_for()` runs before `agent.answer()` in `handler.py` line 72. If `refusal` is not `None`, the handler returns immediately at line 74 without calling the agent.

### GR2: AI call limit enforced in routing
The agent state tracks `ai_calls`. The routing edge checks `state["ai_calls"] < MAX_AI_CALLS` before sending the graph to the tool step. When the count reaches 4, the edge returns `END` instead, stopping the loop. This check is in the graph structure, not in a prompt, so the model cannot override it.

**Code enforcement:** The routing function (or conditional edge) in the LangGraph checks the counter and returns "tools" or `END`. The model step increments `ai_calls` in state; the edge reads it.

## Summary

The guard and agent enforce two safety rules in code: (1) employees can only ask about their own claims, checked before the AI runs; (2) one message makes at most 4 AI calls, checked in the loop's routing logic. The agent uses LangGraph's state graph to coordinate the model and tools, tracking steps, tokens, and results for the handler and the chat page.
