import ollama
from chunk import chunk_notes
from read_vault import read_vault, VAULT
from search import search


def ask(question):
    results = search(question, chunk_notes(read_vault(VAULT)))
    top = results[:3]
    context = ""
    for score, note in top:
        context += f"[{note['name']}] \n {note['text']}\n\n"

    prompt = f"""Answer using only these notes. Cite the note name in [brackets]. 
    If the answer isn't in the notes, say you don't know. 
    If the notes do not cover the question at all, reply only: "Your notes don't cover this."
    If the notes only partly answer it, say what they do cover and what is missing.
    {context}
    Question: {question}"""
    print("prompt:", prompt)
    reply = ollama.chat(
        model="qwen3:4b",
        messages=[{"role": "user", "content": prompt}],
        think = False,
    )
    return reply.message.content

print(ask("What is the capital of France?"))