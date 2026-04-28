from langchain_community.document_loaders import PyPDFLoader, TextLoader

def load_documents(file_paths):
    documents = []

    for file_path in file_paths:
        if file_path.endswith(".pdf"):
            loader = PyPDFLoader(file_path)
        elif file_path.endswith(".txt"):
            loader = TextLoader(file_path)
        else:
            continue

        documents.extend(loader.load())

    return documents