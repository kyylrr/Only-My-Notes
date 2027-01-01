# Only My Notes

Ask a question and get an answer that comes only from your own notes, with a link to the note it used.

Most AI tools answer from everything they know, which is often beyond what your class has covered. This one keeps you accountable for your own notes: if you didn't write it down, it says "Your notes don't cover this." It runs entirely on your own laptop.

```
Question: Why do leaves look green?

Answer: Leaves look green because chlorophyll absorbs red and blue light and reflects green [[photosynthesis]]

Sources: photosynthesis
```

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
| ----------- | ----- | ------------ | ------------ |
| qwen3:4b    | 20/20 | 6 min 13 s   | about 19 s   |
| llama3.2:3b | 8/20  | 28 s         | about 1 s    |

The smaller model was about 13 times faster, but refused 4 questions the notes do answer, left the citation off 7 answers, and once answered from outside the notes. I kept qwen3:4b because trusting the answers matters more than speed.

## How to run it

You need [Python 3.12](https://www.python.org/downloads/) and [Ollama](https://ollama.com/download). Commands are for Windows PowerShell.

```powershell
git clone https://github.com/kyylrr/Only-My-Notes.git
cd Only-My-Notes
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
ollama pull qwen3:4b
ollama pull nomic-embed-text
python index.py
python ask.py
```

The notes in `demo-vault` are made-up class notes, so you can try it right away. Swap in your own `.md` files, each with a `date` at the top, and run `python index.py` again.

To use it in Obsidian, open `demo-vault` as a vault, create a note called `Ask`, run `python ask_note.py`, and type a question ending in `?`.

## Limitations

- Only tested with six short notes.
- After editing a note, you have to run `python index.py` again by hand.
- Only understands "this month", "last month" and "in" plus a month name.
- Answers take about 20 seconds on my laptop (RTX 4050, 6 GB).
- The quiz checks which note was cited, not every fact in the answer.
