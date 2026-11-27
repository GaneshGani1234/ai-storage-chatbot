import requests
import streamlit as st

API = "http://127.0.0.1:8000"

st.title("Local AI Copilot")

uploaded = st.file_uploader("Upload a file", type=["pdf", "txt", "md", "log"])
if st.button("Upload") and uploaded:
    files = {"file": (uploaded.name, uploaded.getvalue(), uploaded.type)}
    r = requests.post(f"{API}/upload", files=files)
    st.write(r.json())

q = st.text_input("Ask a question")
if st.button("Ask") and q:
    r = requests.get(f"{API}/chat", params={"q": q})
    st.write(r.json())