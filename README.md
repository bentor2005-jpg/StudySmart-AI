# StudySmart AI

An intelligent study assistant by Benjamin Torres. It turns pasted English study notes into an extractive summary, ranked keywords, fill-in-the-blank multiple-choice quizzes and note-based answers.

## Problem and solution
Students spend time organizing notes and making practice material. StudySmart uses local natural language processing to automate part of this work without an API key.

## Features and architecture
- Summary: rank sentences by cosine similarity to the average TF-IDF vector.
- Key concepts: rank words by mean TF-IDF weight.
- Quiz: replace a ranked keyword with a blank and select three other keywords as distractors; check answers.
- Question answering: retrieve the closest sentence using cosine similarity; reject weak matches.

Workflow: Notes → sentence splitting → TF-IDF vectors → ranking/retrieval and rule-based quiz generation → Streamlit interface.

## Technologies
Python 3.10–3.12 recommended, Streamlit, scikit-learn, NumPy. No LLM or external API is used.

## Setup (macOS / Linux)
Extract the ZIP, open Terminal in the StudySmart_AI folder, then run:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

On Windows PowerShell, use `py -m venv .venv` and `.venv\Scripts\python.exe -m pip install -r requirements.txt`, then `.venv\Scripts\python.exe -m streamlit run app.py`.

Open http://localhost:8501 if the browser does not open automatically. Press Ctrl+C in Terminal to stop the server.

## Demo
Click Load sample biology notes. Open Summary and Key concepts, complete the Practice quiz, then ask “What are mitochondria?” in Ask a question. Try an unrelated question to see the fallback.

## Tests
Run `python -m unittest -v`. Six automated engine tests passed during preparation, covering summary, keywords, quiz, retrieval, unrelated questions and empty input. The Streamlit browser interface still needs local testing.

## Limitations and future work
Extractive summaries do not paraphrase. Keyword-based retrieval can miss synonyms, and rule-based quizzes may be awkward or ambiguous. Short notes may yield fewer than five questions. Review results before studying. Future improvements include semantic embeddings, PDF uploads and spaced repetition.

## Files
- app.py: Streamlit interface
- engine.py: NLP algorithms
- sample_notes.txt: demonstration input
- test_engine.py: automated tests
- requirements.txt: dependencies
