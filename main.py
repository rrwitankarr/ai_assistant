from langchain_core.messages import HumanMessage
from langchain_groq import ChatGroq
from langchain.tools import tool
from langgraph.prebuilt import create_react_agent
from dotenv import load_dotenv
from gmail_tools import get_recent_emails

load_dotenv() 

def main():
    model = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0
    )
    tools=[get_recent_emails]
    agent_executor=create_react_agent(model,tools)

    print("\nWelcome my Rwitankar ! How can I help you ? ")
    print("You can type 'quit' to exit")

    while True:
        user_input=input("\nYou: ").strip()
        if(user_input=="quit"):
            break
        print("\nURAQT: ", end="")
        for chunk in agent_executor.stream(
            {"messages": [HumanMessage(content=user_input)]}

        ):
            if "agent" in chunk and "messages" in chunk["agent"]:
                for message in chunk["agent"]["messages"]:
                    print(message.content, end="")
        print()

if __name__ == "__main__":
    main()
