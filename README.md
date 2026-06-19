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
| `cos_similarity01.py` | Cosine similarity between two simple vectors, computed by hand. |
| `cos_similarity02.py` | Same idea, refactored into a reusable function. |
| `cos_similarity03.py` | Same idea, computed with NumPy instead of manual math. |
| `cos_similarity04.py` | Cosine similarity between two short phrases (text embeddings). |
| `cos_similarity05.py` | Shows two differently-worded questions with the same meaning score as similar. |
| `cos_similarity06.py` | Shows similar-sounding but different questions score as dissimilar. |
| `cos_similarity07.py` | Repeats the same-meaning test with a stronger embedding model. |
| `cos_similarity08.py` | Tests the stronger model on Chinese-language questions. |
| `cos_similarity09.py` | Previews how raw text is converted into embedding vectors. |
| `cos_similarity10.py` | Finds which sentence best answers a given question. |
| `cos_similarity11.py` | Same as above, loading candidate sentences from a file. |
| `cos_similarity12.py` | Gradio web UI for semantic sentence search over `sentences.txt`. |

### Data files

`sentences.txt` provides the sample sentences used by `cos_similarity10.py`, `cos_similarity11.py`, and `cos_similarity12.py`.

## License

[MIT](LICENSE)
