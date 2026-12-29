import chromadb
from read_vault import read_vault, VAULT
from chunk import chunk_notes
from search import embed

client = chromadb.PersistentClient(path="chroma_db")
collection = client.get_or_create_collection("notes", metadata={"hnsw:space": "cosine"})

if __name__ == "__main__":
    chunks = chunk_notes(read_vault(VAULT))
    for i, chunk in enumerate(chunks): 
        collection.upsert(
            ids=[chunk["name"] + f"_{i}"],
            embeddings= [embed(chunk["text"])],
            documents=[chunk["text"]],
            metadatas=[{"name": chunk["name"]}],
        )
    print(collection.count(), "chunks saved")