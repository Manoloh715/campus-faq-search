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

Both methods use the same preprocessing (lowercasing, stopword removal and simple stemming) from `src/preprocess.py`.

## Project Structure

data/
- faqs.csv (real Illinois FAQ dataset)
- Illinois FAQ.xlsx (original spreadsheet)
- fake_faqs.csv (small test dataset used early on)

src/
- bm25_search.py
- tfidf_search.py
- preprocess.py
- evaluate_bm25.py
- evaluate_tfidf.py

app/
- app.py

evaluation/
- bm25_queries.csv (20 test queries with relevant FAQ ids)
- bm25_results.txt
- tfidf_results.txt

## Setup

From the project root, with Python 3.11 or newer:

```sh
python -m pip install -r requirements.txt
```

## Run the Streamlit app

```sh
python -m streamlit run app/app.py
```

Enter a campus question, select BM25 or TF-IDF, and select **Search**. Both methods search `data/faqs.csv` and show up to five ranked matches with their answers and source links.

## Run search from the terminal

```sh
python src/bm25_search.py
python src/tfidf_search.py
```

## Evaluation

Both methods were tested on the same 20 queries in `evaluation/bm25_queries.csv` using Precision@5, NDCG@5 and MRR.

```sh
python src/evaluate_bm25.py
python src/evaluate_tfidf.py
```

| Metric | BM25 | TF-IDF |
|---|---|---|
| Mean Precision@5 | 0.2500 | 0.2500 |
| Mean NDCG@5 | 0.7749 | 0.7448 |
| MRR | 0.7308 | 0.6892 |

BM25 did slightly better overall. Out of the 20 queries, 11 were ties, TF-IDF did better on 4 and BM25 did better on 4. Precision@5 is the same for both since most queries only have one relevant FAQ, so 0.2 is the max for those.