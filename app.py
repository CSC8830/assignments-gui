import streamlit as st

st.title("My Assignments Hub")

tab1, tab2 = st.tabs(["Assignment 1", "Assignment 2"])

with tab1:
    st.header("Assignment 1")
    user_text = st.text_input("Enter text:")
    if st.button("Run Assignment 1"):
        st.write(f"Result: {user_text.upper()}")

with tab2:
    st.header("Assignment 2")
    a = st.number_input("First number", value=0)
    b = st.number_input("Second number", value=0)
    if st.button("Calculate"):
        st.write(f"Sum: {a + b}")
