import streamlit as st

option = st.selectbox(
    "What is your grade?",
    ("A", "B", "C", "D", "F"),
)

st.write("Your selected grade:", option)