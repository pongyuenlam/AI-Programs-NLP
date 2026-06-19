# AI-Programs-NLP

A collection of small Python scripts exploring core NLP concepts: cosine similarity, sentence embeddings, semantic search, WordNet, and text/unicode handling.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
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

See [cos_similarity.md](cos_similarity.md) for the original write-up.

### Ranking & utilities

| Script | Description |
| --- | --- |
| `ranked_indices_01.py` | Ranks similarity scores by index using `np.argsort`. |
| `ranked_indices_02.py` | Same ranking, using `np.argsort` + `np.flip` instead. |
| `read_txt01.py` / `read_txt02.py` / `read_txt03.py` | Variations on reading and printing lines from a text file. |
| `unicode01.py` / `unicode02.py` | Prints characters alongside their Unicode code points. |
| `nltk01.py` | Looks up WordNet synsets, definitions, and examples for a word. |

### Data files

`sentences.txt`, `sentences-fruits.txt`, `sentences-questions.txt`, and `sentences-restaurant.txt` provide sample sentences used by the cosine similarity and ranking scripts.

## License

[MIT](LICENSE)
