from meilisearch_client import search_documents

results = search_documents("HomeCareObservation", limit=5)

print(f"Antal resultater: {len(results)}")

for result in results:
    print("\n---")
    print("Titel:", result.get("title"))
    print("IG:", result.get("ig"))
    print("Version:", result.get("version"))
    print("URL:", result.get("url"))
    print("Body:", result.get("body", "")[:200])