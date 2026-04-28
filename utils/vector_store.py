from langchain_community.vectorstores import FAISS
import os

DB_PATH = "db/faiss_index"

def create_or_load_db(chunks, embeddings):
    if os.path.exists(DB_PATH):
        db = FAISS.load_local(DB_PATH, embeddings, allow_dangerous_deserialization=True)
    else:
        db = FAISS.from_documents(chunks, embeddings)
        db.save_local(DB_PATH)
    return db