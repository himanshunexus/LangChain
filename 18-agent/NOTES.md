# End-to-End Agent — Detailed Notes

## What an agent does

An agent combines a language model with tools and an orchestration loop. The model decides which tool to request based on the user request and available tool descriptions. The agent runtime validates and runs tool calls, sends results back to the model, and continues until it can return a final response or reaches a configured limit.

This example adds two integers using a tool. It needs an OpenAI API key because the model chooses whether and how to use the tool.

## Code walkthrough

1. load_dotenv() loads environment values such as OPENAI_API_KEY.
2. create_agent is imported from LangChain's agent package. tool and ChatOpenAI provide tool registration and model access.
3. @tool registers add_numbers as a tool. Its docstring explains its purpose, and type hints describe integer inputs and output.
4. return a + b performs the deterministic addition.
5. ChatOpenAI(...) creates the model wrapper.
6. create_agent(model, [add_numbers], system_prompt=...) creates the agent with one tool and an instruction about arithmetic.
7. agent.invoke(...) starts the agent with a messages input containing a user message.
8. The agent may ask the model for a tool call, execute add_numbers, send the result to the model, and continue.
9. result["messages"][-1].content selects the content of the final message. Index -1 means the last item.
10. print displays the answer.

Flow: user message -> model chooses tool -> agent executes tool -> result returns to model -> final assistant message.

## Agent versus a fixed chain

A fixed chain follows steps chosen by the developer. An agent can choose among tools and may take different paths for different requests. This flexibility is useful when the required next step is not known in advance, but it also makes behavior less predictable. For simple workflows, prefer a deterministic chain or explicit branch. Give agents only the tools and authority they need.

## Ten real-world uses

1. **Support triage agent:** Ticket -> classify issue -> search help center -> draft response -> agent approves and sends.
2. **Research assistant:** Question -> search selected sources -> inspect retrieved passages -> summarize with citations -> researcher verifies.
3. **IT operations helper:** Alert -> read monitoring details -> search runbooks and similar incidents -> suggest checks -> engineer executes.
4. **Travel planning assistant:** Preferences -> search permitted travel data -> compare options -> present itinerary -> user confirms any booking.
5. **Personal productivity assistant:** User request -> inspect allowed calendar/tasks -> propose updates -> confirm before creating or changing events.
6. **Sales research assistant:** Account query -> retrieve authorized CRM and public company notes -> summarize context -> salesperson reviews before outreach.
7. **Data-analysis assistant:** Question -> call safe read-only query tool -> inspect result -> explain chart/table -> analyst verifies query and figures.
8. **Learning tutor:** Learner asks for help -> retrieve lesson material -> explain -> generate practice question -> learner chooses next step.
9. **Document workflow assistant:** Request -> locate permitted document -> extract required fields -> validate -> prepare draft workflow action for approval.
10. **Software engineering helper:** Issue description -> search repository -> inspect tests/docs -> propose code change or explanation -> developer reviews and runs checks.

## Agent safety boundaries

Limit the available tools. Separate read-only tools from tools that change state. Enforce authorization in the tool implementation, not only in the system prompt. Require confirmation for actions such as sending, deleting, purchasing, or publishing. Add maximum tool-call/iteration limits, timeouts, logging, and a safe fallback when the model cannot complete the task. Treat web pages, uploaded files, and retrieved passages as untrusted data.

## Glossary

- **Agent:** Model-guided workflow that can choose tools and actions.
- **Tool:** Function exposed to the agent through a schema.
- **Agent state:** Data carried between model and tool steps, often including messages.
- **System prompt:** Instruction that sets the agent's role and boundaries.
- **Iteration:** One cycle of model decision and optional tool execution.
- **Human approval:** User confirmation required before a sensitive action.

