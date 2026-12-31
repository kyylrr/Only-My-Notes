from ask import ask
from read_vault import VAULT
import time

ASK_NOTE = VAULT / "Ask.md"

def answer_note():
    question = ASK_NOTE.read_text(encoding="utf-8").strip()
    answer = add_links(ask(question))
    new_text = f"Question: {question}\n\nAnswer: {answer}"
    ASK_NOTE.write_text(new_text, encoding="utf-8")

def needs_answer(text):
    return text.endswith("?") and "Answer:" not in text

def add_links(answer):
    for path in VAULT.rglob("*.md"):
        name = path.stem
        answer = answer.replace(f"[{name}]", f"[[{name}]]")
    return answer
if __name__ == "__main__":
    print("Watching Ask.md. Press Ctrl+C to stop.")
    while True:
        text = ASK_NOTE.read_text(encoding="utf-8").strip()
        if needs_answer(text):
            print("Answering...")
            answer_note()
        time.sleep(1)