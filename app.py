import streamlit as st
import os

from utils.loader import load_documents
from utils.splitter import split_documents
from utils.embeddings import get_embeddings
from utils.vector_store import create_or_load_db
from utils.query import ask_question

st.set_page_config(page_title="AI Second Brain", layout="wide")

st.title("🧠 AI Personal Knowledge Manager")

# Upload files
uploaded_files = st.file_uploader(
    "Upload PDFs or TXT files",
    type=["pdf", "txt"],
    accept_multiple_files=True
)

if uploaded_files:
    file_paths = []

    for file in uploaded_files:
        file_path = os.path.join("data", file.name)

        with open(file_path, "wb") as f:
            f.write(file.getbuffer())

        file_paths.append(file_path)

    st.success("Files uploaded successfully!")

    # Process documents
    documents = load_documents(file_paths)
    chunks = split_documents(documents)
    embeddings = get_embeddings()
    db = create_or_load_db(chunks, embeddings)

    st.session_state.db = db

# Chat interface
if "db" in st.session_state:
    query = st.text_input("Ask a question:")

    if query:
        answer = ask_question(st.session_state.db, query)
        st.write("### Answer:")
        st.write(answer)