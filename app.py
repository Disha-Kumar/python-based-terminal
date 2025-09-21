import streamlit as st
import os
from commands import execute_command

# Session state to persist across interactions
if "cwd" not in st.session_state:
    st.session_state.cwd = os.getcwd()
if "history" not in st.session_state:
    st.session_state.history = []

st.title("💻 Python Mini Terminal (Streamlit)")

# Input box for command
command = st.text_input("Enter command", "")

if st.button("Run") and command.strip():
    cwd, output = execute_command(command, st.session_state.cwd)
    st.session_state.cwd = cwd
    st.session_state.history.append(f"$ {command}\n{output if output else ''}")

# Show command history like terminal output
st.markdown("### Terminal Output")
if st.session_state.history:
    st.text("\n".join(st.session_state.history))
else:
    st.text("(No commands run yet)")
