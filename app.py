import streamlit as st

st.title("AI Interview Coach")

question = st.text_input("Ask a question")

if question:
    st.write("You asked:")
    st.write(question)