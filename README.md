# Second Brain

Ask a question and get an answer that comes only from your own notes, with a link to the note it used.

Most AI tools answer from everything they know, which is often beyond what your class has covered. This one keeps you accountable for your own notes: if you didn't write it down, it says "Your notes don't cover this." It runs entirely on your own laptop.

<img width="459" height="136" alt="image" src="https://github.com/user-attachments/assets/0493ca5b-1fc6-40ac-8e9e-b277f81a8fe8" />

## How it works

1. **Read** (`read_vault.py`): loops through the folder and collects each note's name, text and date.
2. **Chunk** (`chunk.py`): splits notes at empty lines, so each idea gets its own embedding.
3. **Index** (`index.py`): turns each chunk into an embedding, saves it in ChromaDB, and removes chunks from deleted notes.
4. **Filter by date** (`dates.py`): turns phrases like "last month" or "in November" into a date range.
5. **Search** (`search.py`): finds the 3 chunks in that range closest in meaning to the question.
6. **Answer** (`ask.py`): has the model answer using only those chunks, cite the note, and refuse if they don't cover the question.
7. **Obsidian** (`ask_note.py`): watches `Ask.md` and writes the answer below your question.

## Results

I tested it with a 20-question quiz (`evaluate.py`). An answer passes if it cites the right note, or refuses when the notes don't cover the question.

| Model       | Score | 20 questions | Per question |
| qwen3:4b    | 20/20 | 14 min 58 s  | about 45 s   |
| llama3.2:3b | 6/20  | 43 s         | about 2 s    |

The smaller model was about 20 times faster, but refused 9 questions the notes do answer. I kept qwen3:4b because trusting the answers matters more than speed.

## How to run it

You need [Python 3.12](https://www.python.org/downloads/) and [Ollama](https://ollama.com/download). Commands are for Windows PowerShell.

```powershell
git clone https://github.com/kyylrr/second-brain.git
cd second-brain
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
ollama pull qwen3:4b
ollama pull nomic-embed-text
python index.py
python ask.py
```

To use it in Obsidian, open `demo-vault` as a vault, create a note called `Ask`, run `python ask_note.py`, and type a question ending in `?`.

## Limitations

- Only tested with five short notes.
- After editing a note, you have to run `python index.py` again by hand.
- Only understands "this month", "last month" and "in" plus a month name.
- Answers take about 45 seconds on my laptop (RTX 4050, 6 GB).
- The quiz checks which note was cited, not every fact in the answer.
