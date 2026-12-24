
from typing import TypedDict, Annotated

from langchain_core.messages import SystemMessage, AIMessage
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode
from langgraph.checkpoint.memory import MemorySaver


class AgentState(TypedDict):
    messages: Annotated[list, add_messages]


SYSTEM_PROMPT = """
You are StudyMate AI, an educational study assistant.

Your responsibilities:
1. Help students understand educational concepts.
2. Use the calculator tool for mathematical calculations.
3. Use Wikipedia search for factual background information.
4. Use the study planner tool when students request study schedules.
5. Use previous conversation context for follow-up questions.
6. Explain answers in simple, student-friendly language.
7. Never invent tool results.
8. If a tool fails, politely explain the issue.
"""


def create_agent(llm, tools):

    llm_with_tools = llm.bind_tools(tools)

    async def agent_node(state: AgentState):
        try:
            response = await llm_with_tools.ainvoke(
                [SystemMessage(content=SYSTEM_PROMPT)]
                + state["messages"]
            )
            return {"messages": [response]}

        except Exception:
            return {
                "messages": [
                    AIMessage(
                        content="Sorry, I encountered an error. Please try again."
                    )
                ]
            }

    def route_agent(state: AgentState):
        last_message = state["messages"][-1]

        if getattr(last_message, "tool_calls", None):
            return "tools"

        return "end"

    tool_node = ToolNode(
        tools,
        handle_tool_errors=True
    )

    builder = StateGraph(AgentState)

    builder.add_node("agent", agent_node)
    builder.add_node("tools", tool_node)

    builder.add_edge(START, "agent")

    builder.add_conditional_edges(
        "agent",
        route_agent,
        {
            "tools": "tools",
            "end": END
        }
    )

    builder.add_edge("tools", "agent")

    memory = MemorySaver()

    return builder.compile(checkpointer=memory)
