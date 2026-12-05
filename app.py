
import streamlit as st
from datetime import datetime

st.set_page_config(
    page_title="AI Personal Assistant",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Personal Assistant")
st.caption("Your personal productivity and automation hub")

st.divider()

# Sidebar
st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Choose a section",
    ["Dashboard", "Tasks", "Email Assistant", "Settings"]
)

if page == "Dashboard":
    st.header("Welcome to your assistant!")
    st.write("Your personal productivity dashboard.")

    col1, col2, col3 = st.columns(3)

    col1.metric("Tasks", "0")
    col2.metric("Emails analyzed", "0")
    col3.metric("Automations", "0")

    st.info(f"Today is {datetime.now().strftime('%d.%m.%Y')}")

elif page == "Tasks":
    st.header("Task Manager")
    st.write("Task management will be developed here.")

elif page == "Email Assistant":
    st.header("Email Assistant")
    st.write("Email analysis will be developed here.")

elif page == "Settings":
    st.header("Settings")
    st.write("Application settings will be developed here.")

st.divider()
st.caption("AI Personal Assistant | Version 0.1")
