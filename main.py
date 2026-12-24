
import asyncio

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage

from config import GOOGLE_API_KEY, MODEL_NAME
from client import load_mcp_tools
from agent import create_agent


async def main():

    llm = ChatGoogleGenerativeAI(
        model=MODEL_NAME,
        google_api_key=GOOGLE_API_KEY,
        temperature=0
    )

    client, tools = await load_mcp_tools()

    print("StudyMate AI is ready!")
    print("Available tools:", [tool.name for tool in tools])
    print("Type 'exit' to quit.\n")

    graph = create_agent(llm, tools)

    config = {
        "configurable": {
            "thread_id": "studymate-user-1"
        }
    }

    while True:

        question = input("You: ").strip()

        if question.lower() in ["exit", "quit"]:
            print("StudyMate AI: Goodbye!")
            break

        if not question:
            print("StudyMate AI: Please enter a question.")
            continue

        try:
            response = await graph.ainvoke(
                {
                    "messages": [
                        HumanMessage(content=question)
                    ]
                },
                config=config
            )

            answer = response["messages"][-1].content
            print("\nStudyMate AI:", answer, "\n")

        except Exception:
            print(
                "\nStudyMate AI: Sorry, something went wrong. "
                "Please try again.\n"
            )


if __name__ == "__main__":
    asyncio.run(main())
