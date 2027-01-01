from ask import ask
from questions import QUESTIONS

def is_correct(answer, source):
    if source is None:
        return answer.startswith("Your notes don")   # it should refuse
    return f"[{source}]" in answer


if __name__ == "__main__":
    score = 0
    for q in QUESTIONS:
        answer = ask(q["question"])
        if is_correct(answer, q["source"]):
            score += 1
            print("PASS", q["question"])
        else:
            print("FAIL", q["question"])
            print("   got:", answer)
    print(score, "out of", len(QUESTIONS))