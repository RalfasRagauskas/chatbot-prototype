import os
from dotenv import load_dotenv
from meilisearch import Client

load_dotenv()

MEILI_MASTER_KEY = os.getenv("MEILI_MASTER_KEY")

client = Client(
    "http://localhost:7700",
    MEILI_MASTER_KEY
)

index = client.index("medcom-fhir-documents")


def search_documents(query: str, limit: int = 5):
    response = index.search(query, {"limit": limit})
    return response["hits"]