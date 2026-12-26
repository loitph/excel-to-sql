import streamlit as st

from backend.chatbot import ask


def show(message):
    with st.chat_message(message["role"]):
        st.markdown(message["content"].replace("$", "\\$"))


st.title("Chat with your data")
st.caption("Try: Which region missed its target in 2026? · What are the top 3 products of 2025?")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    show(message)

question = st.chat_input("Ask about revenue, profit or targets")
if question:
    st.session_state.messages.append({"role": "user", "content": question})
    show(st.session_state.messages[-1])

    with st.spinner("Thinking..."):
        answer = ask(st.session_state.messages)

    st.session_state.messages.append({"role": "assistant", "content": answer})
    show(st.session_state.messages[-1])
