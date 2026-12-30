from read_vault import read_vault, VAULT
import re

def chunk_notes(notes, chunk_size=500):
    chunks = []
    for note in notes:
        for piece in re.split(r"\n\s*\n", note["text"]):
            piece = piece.strip()
            if piece:
                chunks.append({
                    "name": note["name"],
                    "text": piece,
                    "date": note["date"],
                    })
    return chunks

if __name__ == "__main__":
    for chunk in chunk_notes(read_vault(VAULT)):
       print(chunk["name"], "->", chunk["text"][:40])


    