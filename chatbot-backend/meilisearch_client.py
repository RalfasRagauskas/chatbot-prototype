from meilisearch import Client

client = Client(
    "http://localhost:7700"
)

index = client.index("medcom-fhir-documents")


def search_documents(query: str, limit: int = 5):
    response = index.search(
        query,
        {
            "limit": limit
        }
    )

    return response["hits"]