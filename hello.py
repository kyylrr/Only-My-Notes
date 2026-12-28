import math
import ollama


def similarity(a,b):
    dot = sum(x * y for x, y in zip(a, b))
    length_a = math.sqrt(sum(aval**2 for aval in a))
    length_b = math.sqrt(sum(bval**2 for bval in b))
    return (dot/(length_a *length_b))

print("should be 0.6:", similarity([4, 3], [0, 5]))

texts = [
    "How much should we charge customers?",
    "Notes on our pricing strategy",
    "My favorite pasta recipe",
]
vectors = ollama.embed(model="nomic-embed-text", input=texts).embeddings

print("numbers per text:", len(vectors[0]))
print("charge vs pricing:", similarity(vectors[0], vectors[1]))
print("charge vs pasta:  ", similarity(vectors[0], vectors[2]))