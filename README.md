# AI-Programs-NLP

A collection of small Python scripts exploring cosine similarity, sentence embeddings, and semantic search.

## Setup

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

**Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Scripts

### Cosine similarity

| Script | Description |
| --- | --- |
| `cos_similarity01.py` | Cosine similarity |
| `cos_similarity02.py` | Cosine similarity function |
| `cos_similarity03.py` | Cosine similarity function with numpy distance |
| `cos_similarity04.py` | Use all-MiniLM-L6-v2 model for sentences with "Apple" |
| `cos_similarity05.py` | Use all-MiniLM-L6-v2 model for sentences about "age" |
| `cos_similarity06.py` | Use all-MiniLM-L6-v2 model for sentences about "where are you" |
| `cos_similarity07.py` | Use BAAI/bge-m3 model for sentences about "age" |
| `cos_similarity08.py` | Use BAAI/bge-m3 model for sentences about "age" in Chinese |
| `cos_similarity09.py` | Use BAAI/bge-m3 model for a sequence of sentences |
| `cos_similarity10.py` | Use BAAI/bge-m3 model for Q&A from a sequence of sentences |
| `cos_similarity11.py` | Use BAAI/bge-m3 model for Q&A from sentences.txt |
| `cos_similarity12.py` | Use BAAI/bge-m3 model for Q&A from sentences.txt with Gradio interface |

### Data files

`sentences.txt` provides the sample sentences used by `cos_similarity10.py`, `cos_similarity11.py`, and `cos_similarity12.py`.

## License

[MIT](LICENSE)
