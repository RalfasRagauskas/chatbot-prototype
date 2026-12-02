import os
import re
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document

# Read crawled MedCom documentation
with open("medcom_fhir_ig.txt", "r", encoding="utf-8") as file:
    text = file.read()

# Initialize embedding model
embeddings = OllamaEmbeddings(model="mxbai-embed-large")

db_location = "./chrome_langchain_db"
add_documents = not os.path.exists(db_location)

vector_store = Chroma(
    collection_name="medcom_fhir_ig",
    persist_directory=db_location,
    embedding_function=embeddings,
)

if add_documents:
    documents = []
    ids = []

    # Split documentation whenever a new URL begins
    chunks = re.split(r"(?m)(?=^URL:\s*)", text)

    for i, chunk in enumerate(chunks):
        if not chunk.strip():
            continue

        # Extract URL
        url_match = re.search(r"(?m)^URL:\s*(.+)$", chunk)
        url = url_match.group(1).strip() if url_match else ""

        # Extract title
        title_match = re.search(r"(?m)^Titel:\s*(.+)$", chunk)
        title = title_match.group(1).strip() if title_match else "Unknown title"

        # Remove URL and title from the actual content
        content = re.sub(r"(?m)^URL:.*\n?", "", chunk)
        content = re.sub(r"(?m)^Titel:.*\n?", "", content)
        content = content.strip()

        if not content:
            continue

        document = Document(
            page_content=content,
            metadata={
                "url": url,
                "title": title
            }
        )

        documents.append(document)
        ids.append(str(i))

    vector_store.add_documents(
        documents=documents,
        ids=ids
    )

retriever = vector_store.as_retriever(
    search_kwargs={"k": 5}
)
