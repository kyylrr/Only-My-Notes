import chromadb
import ollama

client = chromadb.PersistentClient(path="chroma_db")
collection = client.get_or_create_collection("notes", metadata={"hnsw:space": "cosine"})



def embed(text):
    return ollama.embed(model="nomic-embed-text", input=text).embeddings[0]

def search(question, k=3, start=None, end=None):
    where = None
    if start and end:
        where = {"$and": [
            {"day" : {"$gte": start}},
            {"day" : {"$lte": end}}]}
    found = collection.query(
        query_embeddings = [embed(question)],
        n_results = k,
        where = where
    )
    results = []
    for text, meta, distance in zip(
        found["documents"][0],
        found["metadatas"][0],
        found["distances"][0],
    ):
        score = 1-distance
        results.append((score, {"name": meta["name"], "text": text, "date": meta["date"]}))
    return results

if __name__ == "__main__":
    for score, chunk in search("pricing", start=20261201, end=20261231):
        print(round(score, 3), chunk["name"])