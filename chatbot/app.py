import streamlit as st
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Load environment variables
load_dotenv()

# Environment variables call
os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")
# Langsmith tracking (optional)
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")
os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_PROJECT"] = "CHATBOT"

#creating chatbot
prompt=ChatPromptTemplate.from_messages(
    [
        ("system","You are a helpful assistant. Please provide response to the user queries"),
        ("user","Question:{question}")
    ]
    )
#streamlit framework
st.title("AI Chatbot with Gemini")
input_text=st.text_input("Search the topic you want")

#Gemini AI LLM call
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")
output_parser=StrOutputParser()

#chain
chain=prompt|llm|output_parser

if input_text:
    st.write(chain.invoke({'question':input_text}))


