import streamlit as st

st.set_page_config(page_title="Excel Insights", page_icon="📊", layout="wide")

st.navigation([
    st.Page("analysis_page.py", title="Analysis", icon="📊"),
    st.Page("chat_page.py", title="Chat", icon="💬"),
]).run()
