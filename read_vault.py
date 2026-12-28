from pathlib import Path

VAULT = Path("demo-vault")

def read_vault(folder):
    notes = []

    for path in folder.rglob("*.md"): 
        note = {
            "name": path.stem, # make a substring of the path name without the .md extension

            "text": path.read_text(encoding="utf-8")
        }
        notes.append(note)
    return notes

if __name__ == "__main__":
    for note in read_vault(VAULT):
        print(note["name"], "->", note["text"][:40])

        