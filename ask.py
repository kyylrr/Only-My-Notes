import ollama
from search import search
from datetime import date
from dates import last_month


def ask(question):
    start, end = None, None
    if "last month" in question.lower():
        start, end = last_month(date.today())
    results = search(question, start=start, end=end)
    if not results:
        return "Your notes don't cover this."



    context = ""
    for score, note in results:
        context += f"[{note['name']}] (written {note['date']})\n{note['text']}\n\n"

    prompt = f"""Answer using only these notes. Cite the note name in [brackets]. 
    If the notes do not cover the question at all, reply only: "Your notes don't cover this."
    If the notes only partly answer it, say what they do cover and what is missing.
    Today is {date.today()}.
    {context}
    Question: {question}"""
    reply = ollama.chat(
        model="qwen3:4b",
        messages=[{"role": "user", "content": prompt}],
        think = True,
    )
    answer = reply.message.content
    names = {note["name"] for score, note in results}
    cited = [name for name in names if f"[{name}]" in answer]
    if cited: 
        answer += "\n\nSources: " + ",".join(sorted(cited))
    return answer
if __name__ == "__main__":
    print("Ask your notes a question. Type 'quit' to stop.")
    while True:
        question = input("\n> ").strip()
        if question.lower() == "quit":
            break
        if not question:
            continue
        print(ask(question))