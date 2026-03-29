import streamlit as st
import requests

st.title("AI Content Authenticity Checker")

uploaded_file = st.file_uploader("Upload Image/Video/Text")

if uploaded_file:
    st.write("Processing...")

    files = {"file": uploaded_file.getvalue()}
    response = requests.post("http://localhost:5000/analyze", files=files)

    data = response.json()

    st.metric("Final Score", data["final_score"])
    st.write("Verdict:", data["verdict"])
    st.write("Explanation:")
    for item in data["explanation"]:
        st.write("-", item)
