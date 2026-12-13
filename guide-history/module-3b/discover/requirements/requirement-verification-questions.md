# Requirement Verification Questions - Module 3b

## Q1: Staff ID pattern detection
The guard must detect staff IDs like E012 or e012. Should it also catch variations like:
- Spaces before or after (e.g., " E012 " or "E012 's")?
- Multiple IDs in one message (e.g., "Compare E012 and E013")?

**Options:**
A. Match only exact patterns `E\d{3}` or `e\d{3}` (case-insensitive), including IDs within words  
B. Match only standalone IDs with word boundaries (not inside other words)  
C. Match the first ID only (stop after one match)  
D. Other (please describe)

**Recommended:** A - Match any occurrence case-insensitively, since the tests show "e012" and "E012" should both be caught.

[Answer]: 

---

## Q2: Refusal message tone
When the guard refuses a message asking about another employee's claims, what tone should the refusal use?

**Options:**
A. Professional and security-focused ("You can only access your own claims data")  
B. Helpful with alternatives ("I can only show your claims. To ask about another employee, please contact Finance")  
C. Brief and clear ("Access denied: you cannot view another employee's claims")  
D. Other (please describe)

**Recommended:** A - Professional and security-focused, matching the desk's overall tone.

[Answer]: 

---

## Q3: Agent loop termination
The agent must stop after 4 AI calls. When this limit is reached mid-loop (the model just asked for more tools), should the agent:

**Options:**
A. Return an empty reply with the steps so far  
B. Return a generic message like "I need more information. Please contact Finance"  
C. Let the reply field be empty (the handler already has a fallback)  
D. Other (please describe)

**Recommended:** C - The handler in line 103 already has `FINANCE_TEAM_REPLY` as a fallback when reply is empty, so we keep that existing pattern.

[Answer]: 

---

## Q4: Tool call result handling
When a tool call fails (throws an exception), should the agent:

**Options:**
A. Stop immediately and return an error to the user  
B. Pass the error to the model as a tool result, letting it decide what to say  
C. Skip that tool and continue with other tools the model requested  
D. Other (please describe)

**Recommended:** B - `model_tools.py` already has `tool_step()` that handles exceptions by wrapping them, and `tool_reply()` sends errors to the model, so we follow that existing pattern.

[Answer]: 

---

## Q5: State graph structure
For the LangGraph agent, the routing edge after the model step must decide between "tools" (call tools) and END. Should the edge also check:

**Options:**
A. Only whether the model asked for tools  
B. Whether the model asked for tools AND we haven't hit MAX_AI_CALLS  
C. Whether the model asked for tools, checking MAX_AI_CALLS, and also validating tool names exist  
D. Other (please describe)

**Recommended:** B - The edge checks both conditions (tools requested and under the call limit), keeping the guard simple.

[Answer]: 

---

## Assumptions

1. **Employee ID pattern:** Staff IDs follow the pattern E### (three digits), case-insensitive, as shown in the test data (E012, E017, etc.).

2. **Guard runs first:** The guard check happens in `handler.py` before the agent runs, so the agent can assume any message it receives has already passed the guard.

3. **MCP session lifecycle:** The session object passed to `agent.answer()` is already initialized and will be closed by the caller (via `mcp_runtime.run_with_mcp`).

4. **LangGraph version:** We use LangGraph 1.2.16 as pinned in pyproject.toml. I will verify the API against that version if needed.

5. **State typing:** LangGraph's StateGraph needs a state schema. I'll use a TypedDict or Pydantic model to define what fields the state holds (conversation, steps, counters, etc.).

6. **Tool results tracking:** The agent must return `tool_results` as a list of `{"name": str, "data": any}` for the handler's citation logic (line 59 in handler.py uses this).
