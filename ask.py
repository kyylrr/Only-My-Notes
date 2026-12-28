import ollama
from read_vault import read_vault, VAULT
from search import search

def ask(question):
    results = search(question, read_vault(VAULT))
    top = results[:2]
    context = ""
    for score, note in top:
        context += f"[{note['name']}] \n {note['text']}\n\n"

    prompt = f"""Answer using only these notes. Cite the note name in [brackets]. If the answer isn't in the notes, say you don't know.

    {context}
    Question: {question}"""
    print("prompt:", prompt)
    reply = ollama.chat(
        model="qwen3:4b",
        messages=[{"role": "user", "content": prompt}],
        think = False,
    )
    return reply.message.content

print(ask("What is my favorite food?"))