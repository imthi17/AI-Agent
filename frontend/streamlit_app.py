import streamlit as st
import requests
from components.dashboard import show_dashboard

st.set_page_config(page_title="AI Data Analyst", layout="wide")

st.title("📊 AI Powered Data Analyst Agent")

uploaded_file = st.file_uploader(
    "Upload CSV or Excel",
    type=["csv", "xlsx"]
)

if uploaded_file:

    files = {
        "file": (
            uploaded_file.name,
            uploaded_file.getvalue()
        )
    }

    if st.button("Upload Dataset"):

        response = requests.post(
            "http://127.0.0.1:8000/upload",
            files=files
        )

        if response.status_code == 200:
            st.success("Dataset Uploaded Successfully!")
            st.json(response.json())

st.divider()

if st.button("📊 Generate Dashboard"):

    response = requests.get(
        "http://127.0.0.1:8000/dashboard"
    )

    if response.status_code == 200:
        dashboard = response.json()

        if "error" in dashboard:
            st.error(dashboard["error"])
        else:
            show_dashboard(dashboard)

st.divider()

st.subheader("💬 Chat with your Data")

question = st.text_input("Ask a question")

if st.button("Ask AI"):

    response = requests.post(
        "http://127.0.0.1:8000/chat",
        json={"question": question}
    )

    if response.status_code == 200:
        st.success(response.json()["answer"])