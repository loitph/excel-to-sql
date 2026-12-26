import sys
from pathlib import Path

import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

st.set_page_config(page_title="Excel Insights", page_icon="📊", layout="wide")

st.html(Path(__file__).with_name("project_card.html"))

st.navigation([
    st.Page("analysis_page.py", title="Analysis", icon="📊"),
    st.Page("chat_page.py", title="Chat", icon="💬"),
]).run()
