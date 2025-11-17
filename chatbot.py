import smolagents

import pandas as pd

dataframe = pd.read_csv("job_data.csv")

dataframe.head()

response_style = """
Return all details in a chatbot-style explanation. It should be conversational.
"""

# task = """
# List a company from bangalore
# """

import os
os.environ["GEMINI_API_KEY"] = "AIzaSyCUH_YQIozvPqkypOh9C0bf6ix5iHw5TjU"

from smolagents import OpenAIServerModel


model = OpenAIServerModel(
    model_id="gemini-2.5-flash",
    # Google Gemini OpenAI-compatible API base URL
    api_base="https://generativelanguage.googleapis.com/v1beta/openai/",
    api_key=os.environ.get("GEMINI_API_KEY"),
)

from smolagents import CodeAgent

agent = CodeAgent(
    model=model,
    tools=[],
    max_steps=4,
    additional_authorized_imports=["pandas"],
    verbosity_level=2
)

def query(task):
  output = agent.run(
      task,
      additional_args={"job_data": dataframe , "prompt": response_style}
  )
  return output

# output = agent.run(
#     task,
#     additional_args={"job_data": dataframe , "prompt": response_style}
# )

#---------------

import streamlit as st

st.title("Agent AI")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# React to user input
if prompt := st.chat_input("Type your query"):
    # Display user message in chat message container
    st.chat_message("user").markdown(prompt)
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})

    response = query(prompt)
    # Display assistant response in chat message container
    with st.chat_message("assistant"):
        st.markdown(response)
    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": response})

