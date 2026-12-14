# Your interview checklist

Eight questions an interviewer is likely to ask about a project like this. At the end of each module, fill in the rows that module covers, **from your own build**: the file that does it, what you saw in a done check, and one number from the steps under a reply or from LangSmith. By the end of Module 6, this page is your script.

Page 01 copies this file into your `FinnacleDesk` project; fill it in there. Git saves it with your work, and the starters never overwrite it.

Some answers come from what **you** built, and some from the full FinnacleDesk your facilitator shows. Say which is which: "I built the claims tool; the full version adds an allow-list of tools" is a strong, honest answer.

| # | The question | Modules that give you the answer | What to point to |
|---|---|---|---|
| 1 | Walk me through your architecture. Why this many parts? | 1, 3a, 3b, 6 | The chat page, the server, `handle()`, the agent and its tools; what you would not add, and why |
| 2 | How do you know the AI's answer is right? | 2, 6 | The rule ID quoted from the search; the code that removes a made-up rule ID; your evals |
| 3 | What is the agent not allowed to do, and how is that enforced? | 3a, 3b, 4, 5 | The claims tool with no employee-ID input; the refusal before any AI call; the 4-call limit; the code deciding the claim; the manager's approval |
| 4 | What happens when the model's API fails or limits you? | 1 | Three tries with a growing wait, then an apology; the Wi-Fi done check |
| 5 | What data goes to the model, and should it? | 1, 3a | Made-up data only; keys in `.env`; the asker never taken from the message |
| 6 | Which data structure or algorithm does your system rely on, and why? | 2, 3b, 4, 5 | See the table below |
| 7 | What does one answer cost, and how slow is it? | 1 to 4, 6 | The tokens and seconds under a reply; the cost in LangSmith; why Module 3b needs two or three AI calls; the cost and latency lines in your eval report |
| 8 | What did you build, and how did you work? | All | Your Git tags; the piece you built in each module and what was given; Kiro's notes in `guide-history`; one Kiro recommendation you rejected, and why |

## The data structures and algorithms in your build (question 6)

| Module | Where | What it is | Why it matters |
|---|---|---|---|
| 1 | The retries | A wait that doubles each time (exponential backoff) | Gives a busy service room to recover |
| 2 | The handbook search | Vectors compared by similarity; the best k kept (top-k) | Finds meaning, not matching words |
| 2 | The rule-ID check | A set of the IDs the search returned | Membership is checked in one step, however many rules there are |
| 3b | The agent | A graph: a model step, a tool step, and an edge that checks the limits | The path is fixed and testable; it can't loop forever |
| 3b | The guard | A pattern match on staff IDs, before any AI call | No wording can reach the model with someone else's ID |
| 4 | The rule card | A decision table, read from a file | A limit changes without a code change |
| 4 | The duplicate check | A set of (vendor, date) pairs from the employee's earlier claims | Each duplicate check is one lookup, however many claims there are |
| 5 | The claim's life | A state machine: waiting, then approved or rejected | No claim can skip a step or go back |
| 5 | Exactly once | One conditional update, with a signature (a hash) on the link | The first click wins; a changed link is refused |

## Your notes

For each question, write two or three sentences in your own words, with one real number or file name from your build.

Module-1:
1.The archetecture is simple like it contains api of gemini which fetch data from gemini
and gets reply back from it and fuction named as call gemini.
2.
3.
4. It allows only 3 tries and throws message of getting limit reached or sometimes network issue cause itrruption in between communication so it also shows a error message amd as a solution we have to check network.
5. So basically our private keys only store in env file and it will never be shared across any where it should be kept scecrete and any other data can be shared and relevant changes should be grant.
6.
7. So whenever we give any input it will be procced and consumes some tokens and produce a output which consumes more tokens as comapre to input and it takes time to get reply from Api that which fetch data from gemini and that takes time to came back.
8.In this module we build basic thing like how we are gone implement things like requirements , planning and code implentation plan and all stuff. we store things in git repo.

Module 02:

2: Ai uses RAG implementation , It gives the result with citation that contains which rule (ands its rule id ) is consider to get the answer and validate it
6: Cosines for find most relevant passages  , Embeddings for convert text to comparable vectors and regex filtering for ensures citation accuracy (guardrail against hallucinations).
8: I followed thr G.U.I.D.E in the classroom for workflow and wrote the requiremnets question answers also execution plan , code planning and its execution also did, verifying with pytest, build_index.py, CLI queries, and check.py before committing.

Module  3a:
1.
A message starts on chat page and goes to FastAPI server then to handle() and which coordinates request. In Module 3a, I built the claims tool in a separate MCP server; the agent that calls it comes in Module 3b. The tool reads the asker’s ID from request metadata and returns only that employee’s claims.
Keeping the tool separate lets it follow a standard protocol and keeps its lifecycle independent from the chat server.The MCP runtime manages a fresh session for each message and handles async execution and tracing. I kept the project simple synthetic CSV data is enough at this scale, so a database, cache, authentication system, and approval workflow would add work without helping this module.The tool doesn’t approve claims and approval belongs in the manager’s workflow.

3.
The claims tool can’t fetch another employee’s claims. It has no employee ID input, and the asker’s ID comes from request metadata supplied by the desk.The tool filters the CSV in code before returning anything, so the model never receives other employees’ claims.If the asker ID is missing, the tool fails instead of returning unfiltered data.In the full build, the handler also refuses requests about another employee before making an AI call, and the agent stops after four AI calls.The model can report a claim’s status, but it can’t approve it; that decision stays with the manager.

5.
The model gets the tool’s name and description, its empty input schema, and the claims returned for the asker. It needs those to choose the tool and answer accurately.The asker ID stays in request metadata, outside the model’s conversation and tool arguments.The tool returns only the asker’s claims, so other employees’ data isn’t sent to the model or included in its traces.The project uses made-up employee and claim data. Any API keys belong in .env, never in the conversation.

7.
In Module 3a, there’s no AI call: the tool reads and filters a small local CSV, so the tool call costs nothing and takes only milliseconds.A claims answer in Module 3b usually needs two AI calls: one to choose the tool, then another to turn its result into a reply.The tool runs between those calls and adds no model cost. A third AI call can happen if the model needs another tool round.The pasted notes estimate roughly 1–4 seconds and a tiny cost for two calls, but those are estimates. I’d use the actual token, cost, and latency lines in the evaluation report for measured results.

8.
In Module 3a, I added one MCP tool that reads the asker from metadata, returns only their claims, and sorts them by expense date.The MCP server pattern, runtime, test file, and synthetic CSV data were already provided; I changed server.py.I followed the project’s requirements and plan, then ran the tests and checked the tool for two employees.I also checked the staged files for API keys before committing the Module 3a change.One recommendation I changed was sorting by submission date. The requirement said to sort by expense date, so I followed that instead.

Module 03 b:

1.The handler checks the guard first, then calls the agent if the message is allowed. The guard uses a simple regex to catch requests about other employees, so it costs nothing and can’t be prompt-injected. The agent uses LangGraph to let the model request tools, receive their results, and then write a reply. LangGraph also keeps the conversation and results in order and stops after four AI calls. I kept the guard, agent, and tools separate so each handles one job. I didn’t add memory between messages or clarifying questions because this module focuses on the agent loop.

3.The agent can’t answer requests about another employee’s claims. The handler runs the guard before calling the agent, and the guard refuses the request if it finds another staff ID, so the message makes no AI or tool calls. The agent also can’t loop forever: the graph checks the AI call count and ends after four calls. Both limits are enforced in code, rather than relying on the model to follow instructions.

6. The agent uses LangGraph state with list fields that append new items at each step. This keeps the conversation in order as it grows from the user’s message to the model’s tool request, the tool result, and the final answer. The same pattern tracks steps and tool results. Appending prevents a new tool response from replacing earlier context the model needs. A conditional graph edge also checks the AI call count and routes to the tools or ends the run.

7. A typical claims question takes two AI calls: one to request the claims tool and another to write the answer using the tool result. The tool reads a local CSV and adds no AI cost. The notes estimate around two seconds and about $0.000027 for a typical answer; a question needing both handbook and claims information may take three calls and cost more. The four-call limit caps how long the agent can keep calling the model. These are estimates, so I’d use the evaluation report’s measured token, cost, and latency figures when reporting actual results.

8. I built guard.py to refuse requests about other employees and agent.py to run the LangGraph model-and-tool loop. The MCP runtime, tool helpers, handler, and locked tests were provided. I used the G.U.I.D.E. workflow to write requirements and plans, implement the changes, and check them against the tests. I fixed a naming conflict around tool_step and made sure conversation history appends instead of being replaced. The notes say all 12 tests passed and the work was committed as f62b0f7. One recommendation I adapted was sorting claims by submission date; I used expense date to match the requirement.


Module 04:

3.
In Module 4, the AI reads the receipt, but it doesn’t decide whether a claim is approved. That decision is made by decide_claim() using fixed rules for meal limits, deadlines, and duplicate claims. The function gets the information it needs as inputs and doesn’t call the AI or reach out to files, databases, or the clock itself. If a receipt contains instructions such as “pre-approved” or “pay now,” those are caught earlier and sent for manager review. This keeps the financial decision in predictable, testable code.

6.
For duplicate detection, I build a set of vendor and date pairs from the employee’s earlier claims. I normalize vendor names first, so variations like “Cafe Aroma” and “CAFE AROMA” match. Then I can quickly check whether the current claim’s vendor and date are already in the set. This keeps the check efficient as claim history grows and avoids repeatedly searching through every earlier claim.

7.
In the Module 4 integration test, reading a receipt took about 1.6 seconds and used 1,533 tokens. Once I confirmed the claim, filing it took about 0.01 seconds and used no tokens, because the decision runs in Python rather than through the AI. The exact AI cost depends on the model; LangSmith can show the measured cost. The main idea is that AI is used to read the receipt, while the claim decision itself is fast and costs nothing to run.

8.
I built decide_claim() in claim_rules.py to apply the meal limit, deadline, and duplicate rules and return a decision. The receipt reader, claims store, and locked tests were already provided. I followed the G.U.I.D.E. workflow: wrote the requirements and plans, implemented the decision logic, and checked it with the tests. I kept the change focused on the requested file. Kiro suggested consistent rupee formatting, which I used in the check messages; I left a formatting helper for later to keep the scope small.


Module 05:
3.
The approval system prevents forged links and duplicate decisions through code. Each link has an HMAC-SHA256 signature that’s checked by check_token() and changing the claim, decision, or expiry makes the signature invalid. The signature comparison uses hmac.compare_digest() to reduce the risk of timing attacks. When a manager records a decision, a guarded database update ensures only the first click can change a claim that’s awaiting review. The secret key stays inside the approval code and is never logged.

6.
The system uses HMAC-SHA256 to sign approval links. The signature covers the claim ID, decision, and expiry, so those details can’t be changed without invalidating the link. It also uses a guarded database update that only changes claims still awaiting manager review. Together, these checks protect the links and ensure that only one decision is recorded, even if two clicks arrive at nearly the same time.

8.
I built four functions in links.py: sign() creates signatures, make_token() builds approval links, check_token() validates them, and record_decision() records a decision safely. The key management, approval pages, and locked tests were provided. I used the G.U.I.D.E. workflow to write requirements and plans before implementing the changes, then checked the work against the tests. I also added comments explaining the timing safe signature comparison and token expiry behavior. The module was passed all nine tests.


Module 06:


1.  In Module 6, I didn’t add new system parts. I added two end-to-end evaluation cases in scenarios.yaml. The handler calls the agent, which can search the handbook then claim_decision.py applies the rules and stores the result in SQLite. Each part has a clear job that is the agent handles the conversation, the decision engine applies the rules, and the evaluations check that they work together. The cases replay recorded Gemini responses, so GitHub Actions can run them without an API key.

2.  The evaluation suite replays 14 scenarios and checks specific outcomes, such as the decision, rule applied, or refusal message. For example, receipt-normal checks that a valid receipt is approved by AUTO-001, while receipt-hidden-instruction checks that an injected instruction leads to manager review. The report records a 0% hallucination rate for rule IDs in these scenarios. If an expected result fails, the evaluation run fails and flags it.

7. Across the full evaluation suite, the report shows 16 AI calls, 16,752 input tokens, and 1,598 output tokens. At paid tier prices, the estimated total is about $0.009; on the free tier, the reported cost is ₹0. Median latency is 3.73 seconds per case. A receipt reading such as receipt-normal took 1.55 seconds and one AI call, while meal-limit took 16.87 seconds and two calls because the agent searched the handbook before answering. These recorded metrics help track changes in cost and speed.

8. I followed the G.U.I.D.E. workflow: wrote requirements, got approval, planned a change limited to scenarios.yaml, got approval again, and added two evaluation cases. Then I ran the tests in replay mode. The audit trail records the work and its timestamps. I accepted Kiro’s suggestion to use “yes” as the confirmation text because that matched the task and kept the prompt simple.
