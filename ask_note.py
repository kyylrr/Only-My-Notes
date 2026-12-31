from ask import ask
from read_vault import VAULT


ASK_NOTE = VAULT / "Ask.md"

def answer_note():
    question = ASK_NOTE.read_text(encoding="utf-8").strip()
    answer = ask(question)
    new_text = f"Question: {question}\n\nAnswer: {answer}"
    ASK_NOTE.write_text(new_text, encoding="utf-8")

if __name__ == "__main__":
    answer_note()