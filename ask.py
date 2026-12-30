import ollama
from search import search


def ask(question):
    results = search(question)
    context = ""
    for score, note in results:
        context += f"[{note['name']}] \n {note['text']}\n\n"

    prompt = f"""Answer using only these notes. Cite the note name in [brackets]. 
    If the notes do not cover the question at all, reply only: "Your notes don't cover this."
    If the notes only partly answer it, say what they do cover and what is missing.
    {context}
    Question: {question}"""
    reply = ollama.chat(
        model="qwen3:4b",
        messages=[{"role": "user", "content": prompt}],
        think = True,
    )
    return reply.message.content

if __name__ == "__main__":
    print("Ask your notes a question. Type 'quit' to stop.")
    while True:
        question = input("\n> ").strip()
        if question.lower() == "quit":
            break
        if not question:
            continue
        print(ask(question))