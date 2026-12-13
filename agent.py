"""Module 3b: the agent. The AI model decides which tool to call; the desk calls it; the model answers.

Use the helpers in model_tools.py: list_tools(), call_model(), call_tool(), tool_reply(),
ai_step() and tool_step().
"""

import operator
import time
from typing import Annotated, TypedDict

from google.genai import types
from langgraph.graph import END, StateGraph
from mcp import ClientSession

from model_tools import ai_step, call_model, call_tool, list_tools, tool_reply
from model_tools import tool_step as make_tool_step

MAX_AI_CALLS = 4  # a confused model must not loop and spend money


class AgentState(TypedDict):
    """The state that flows through the agent graph."""
    conversation: Annotated[list[types.Content], operator.add]  # Gemini conversation history
    steps: Annotated[list[dict], operator.add]  # "What I did" entries
    ai_calls: int  # Count of AI calls made
    input_tokens: int  # Sum of input tokens
    output_tokens: int  # Sum of output tokens
    total_tokens: int  # Sum of total tokens
    tool_results: Annotated[list[dict], operator.add]  # Tool results for citations
    reply: str  # The model's final text answer
    session: ClientSession  # MCP session (passed through)
    asker_id: str  # Who is asking (passed through)
    pending_tool_calls: list  # Tool calls the model just requested


async def model_step(state: AgentState) -> dict:
    """Call the AI model and update state with its response."""
    # Get available tools
    tools = await list_tools(state["session"])
    
    # Call the model with current conversation
    result = await call_model(state["conversation"], tools)
    
    # Prepare state updates
    new_ai_calls = state["ai_calls"] + 1
    
    updates = {
        "conversation": [result["content"]],  # Append model's reply to conversation
        "ai_calls": new_ai_calls,
        "input_tokens": state["input_tokens"] + result["usage_metadata"]["input_tokens"],
        "output_tokens": state["output_tokens"] + result["usage_metadata"]["output_tokens"],
        "total_tokens": state["total_tokens"] + result["usage_metadata"]["total_tokens"],
        "reply": result["text"],  # Save the text reply
        "steps": [ai_step(new_ai_calls, result)],
        "pending_tool_calls": result["tool_calls"],  # Store tool calls for routing
    }
    
    return updates


async def tools_step(state: AgentState) -> dict:
    """Execute all pending tool calls and add results to conversation."""
    pending_calls = state.get("pending_tool_calls", [])
    
    calls_and_results = []
    new_steps = []
    new_tool_results = []
    
    for call in pending_calls:
        start = time.time()
        try:
            # Call the tool through MCP
            result = await call_tool(state["session"], call.name, call.args, state["asker_id"])
            calls_and_results.append((call, result))
            
            # Save tool result for citations (only if successful)
            new_tool_results.append({"name": call.name, "data": result})
        except Exception as e:
            # Tool failed - pass error to model
            result = e
            calls_and_results.append((call, result))
        
        seconds = time.time() - start
        new_steps.append(make_tool_step(call.name, result, seconds))
    
    # Build the tool reply message for Gemini
    tool_reply_content = tool_reply(calls_and_results)
    
    updates = {
        "conversation": [tool_reply_content],  # Append tool results to conversation
        "steps": new_steps,
        "tool_results": new_tool_results,
        "pending_tool_calls": [],  # Clear pending calls
    }
    
    return updates


def should_continue(state: AgentState) -> str:
    """Decide whether to call tools or end the conversation."""
    # Check if model requested tools
    pending = state.get("pending_tool_calls", [])
    has_tools = bool(pending)
    
    # Check if we're under the AI call limit
    under_limit = state["ai_calls"] < MAX_AI_CALLS
    
    # Continue to tools only if both conditions are true
    if has_tools and under_limit:
        return "tools"
    else:
        return END


async def answer(session: ClientSession, text: str, asker_id: str) -> dict:
    """Answer one message with a LangGraph StateGraph: a model step, a tool step, and a routing edge.

    Start the conversation with the employee's message:
        [types.Content(role="user", parts=[types.Part(text=text)])]
    After the model step, the edge goes to the tool step if the model asked for tools (and fewer
    than MAX_AI_CALLS calls have been made), otherwise it ends. After the tool step, go back to the
    model. Change state only inside the steps; LangGraph ignores state changed in an edge.

    Return a dict with:
    - reply: the model's final text ("" if it stopped at the limit without one);
    - steps: the "What I did" lines in the order they happened (use ai_step() and tool_step());
    - ai_calls, input_tokens, output_tokens, total_tokens: summed over the AI calls;
    - tool_results: a list of {"name": tool name, "data": what the tool returned}.
    """
    # Build the state graph
    graph = StateGraph(AgentState)
    
    # Add nodes
    graph.add_node("model", model_step)
    graph.add_node("tools", tools_step)
    
    # Add edges
    graph.add_conditional_edges(
        "model",
        should_continue,
        {
            "tools": "tools",
            END: END,
        }
    )
    graph.add_edge("tools", "model")
    
    # Set entry point
    graph.set_entry_point("model")
    
    # Compile the graph
    app = graph.compile()
    
    # Initial state
    initial_state = {
        "conversation": [types.Content(role="user", parts=[types.Part(text=text)])],
        "steps": [],
        "ai_calls": 0,
        "input_tokens": 0,
        "output_tokens": 0,
        "total_tokens": 0,
        "tool_results": [],
        "reply": "",
        "session": session,
        "asker_id": asker_id,
        "pending_tool_calls": [],
    }
    
    # Run the graph
    final_state = await app.ainvoke(initial_state)
    
    # Return the result
    return {
        "reply": final_state["reply"],
        "steps": final_state["steps"],
        "ai_calls": final_state["ai_calls"],
        "input_tokens": final_state["input_tokens"],
        "output_tokens": final_state["output_tokens"],
        "total_tokens": final_state["total_tokens"],
        "tool_results": final_state["tool_results"],
    }
