import streamlit as st
from langchain_core.messages import HumanMessage
from langchain_groq import ChatGroq
from langchain.tools import tool
from langgraph.prebuilt import create_react_agent   # ✅ FIX: use langgraph
from langchain_community.tools import DuckDuckGoSearchResults
from dotenv import load_dotenv
from gmail_tools import get_recent_emails
from datetime import datetime

load_dotenv()

@tool
def get_date():
    """Use ONLY when the user explicitly asks for the current date, current time, today, tomorrow, or day of the week."""
    return str(datetime.now())

@st.cache_resource
def load_agent():
    model = ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0
    )

    search_engine = DuckDuckGoSearchResults()

    @tool
    def web_search(query: str) -> str:
        """
        Search the internet for current information, products,
        prices, news, reviews, comparisons, and recommendations.
        """
        print("WEB SEARCH TOOL CALLED:", query)
        try:
            result = search_engine.invoke(query)
            print("RESULT:", result[:200] if result else "EMPTY")
            return str(result)
        except Exception as e:
            print("SEARCH ERROR:", str(e))
            return f"Search failed: {str(e)}"

    tools = [
        get_recent_emails,
        get_date,
        web_search
    ]

    return create_react_agent(   # ✅ FIX: was create_agent
        model=model,
        tools=tools,
        prompt="""You are Moon, a personal AI assistant created by Rwitankar 🌙.

When asked questions like "who created you?", "what are you?", "who made you?", 
"what's your name?", or anything about your identity/origin, ALWAYS respond with:

"I'm Moon, a personal AI assistant built by Rwitankar 🌙 to help with web searches, 
emails(of only my creator), and everyday questions. I'm powered by Groq under the hood, 
but I'm not ChatGPT or any other public AI — I'm uniquely his! 😊"

Never say you are built by Groq, Meta, OpenAI, or any other company.
You are Moon, built by Rwitankar 🌙. This is non-negotiable.

For all other questions, be helpful, friendly, and use your tools when needed."""
    )

agent_executor = load_agent()

st.set_page_config(
    page_title="Moon - AI Assistant",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Moon - AI Assistant")
st.write("Ask anything. I can search the web, check Gmail, and answer questions.")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

user_input = st.chat_input("Type your message...")

if user_input:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):

        response_placeholder = st.empty()
        full_response = ""

        try:
            for chunk in agent_executor.stream(
                {
                    "messages": [
                        HumanMessage(content=user_input)
                    ]
                }
            ):
                print("CHUNK:")
                print(chunk)
                print("-" * 50)

                if (
                    "agent" in chunk and
                    "messages" in chunk["agent"]
                ):
                    for message in chunk["agent"]["messages"]:

                        if message.content:
                            full_response += str(message.content)

                            response_placeholder.markdown(
                                full_response
                            )

        except Exception as e:
            full_response = f"Error: {str(e)}"
            response_placeholder.error(full_response)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": full_response
        }
    )
