from pathlib import Path
import frontmatter

VAULT = Path("demo-vault")

def read_vault(folder):
    notes = []

    for path in folder.rglob("*.md"): 
        if path.name == "Ask.md":
            continue
        post = frontmatter.loads(path.read_text(encoding="utf-8"))
        notes.append({
            "name": path.stem,
            "text": post.content,
            "date": str(post.get("date", ""))
        })
        
    return notes

if __name__ == "__main__":
    for note in read_vault(VAULT):
        print(note["date"], note["name"], "->", note["text"][:40])

        