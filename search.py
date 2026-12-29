import math
import ollama
from read_vault import read_vault, VAULT
from chunk import chunk_notes

def similarity(a,b):
    dot = sum(x * y for x, y in zip(a, b))
    length_a = math.sqrt(sum(aval**2 for aval in a))
    length_b = math.sqrt(sum(bval**2 for bval in b))
    return (dot/(length_a *length_b))

def embed(text):
    return ollama.embed(model="nomic-embed-text", input=text).embeddings[0]

def search(question, notes): 
    question_vector = embed(question)
    results = []
    for note in notes:
        score = similarity(question_vector, embed(note["text"]))
        results.append((score, note))
    results.sort(key=lambda x: x[0], reverse=True)
    return results

if __name__ == "__main__":
    notes = chunk_notes(read_vault(VAULT))
    for score, name in search("Why do AI models make things up?", notes):
        print(round(score, 3), name["name"], "->", name["text"][:40])

