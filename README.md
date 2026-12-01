# Campus FAQ Search Engine
CS 410 Final Project

## Team Members
- Manolo Hernandez-Ponce
- Aryan Bataan
- Amado Perez

## Project Goal
Build a search engine that helps students find relevant campus FAQ answers using information retrieval methods.

## Retrieval Methods
- BM25
- TF-IDF

## Project Structure

data/
- faqs.csv

src/
- bm25_search.py
- tfidf_search.py
- preprocess.py
- evaluate.py

app/
- app.py

evaluation/
- queries.csv
- relevance.csv

## Run the Streamlit app

From the project root, with Python 3.11 or newer:

```sh
python -m pip install -r requirements.txt
python -m streamlit run app/app.py
```

Enter a campus question, select BM25 or TF-IDF, and select **Search**. Both methods search `data/faqs.csv` and show up to five ranked matches with their answers and source links.
