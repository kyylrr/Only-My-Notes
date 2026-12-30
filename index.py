from read_vault import read_vault, VAULT
from chunk import chunk_notes
from search import embed, collection


if __name__ == "__main__":
    chunks = chunk_notes(read_vault(VAULT))
    for i, chunk in enumerate(chunks): 
        day = int(chunk["date"].replace("-", "") or 0)
        collection.upsert(
            ids=[chunk["name"] + f"_{i}"],
            embeddings= [embed(chunk["text"])],
            documents=[chunk["text"]],
            metadatas=[{"name": chunk["name"], "date": chunk["date"], "day": day}]
        )
    print(collection.get()["metadatas"])