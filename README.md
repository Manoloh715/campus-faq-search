# Campus FAQ Search Engine
CS 410 Final Project

## Team Members
- Manolo Hernandez-Ponce
- Aryan Bataan
- Amado Perez

## Project Goal
Build a search engine that helps students find relevant campus FAQ answers using information retrieval methods.

## Dataset
The real dataset contains 200 University of Illinois FAQ entries across 29 categories. Topics include first-year and transfer admissions, tuition, housing, campus visits and enrollment. Each entry contains an ID, category, question, answer and source URL. The question and answer are combined into one searchable document.

## Retrieval Methods
- BM25
- TF-IDF

Both methods use the same preprocessing (lowercasing, stopword removal and simple stemming) from `src/preprocess.py`.

BM25 uses term frequency, inverse document frequency and document-length normalization to score FAQs. It is implemented using the `rank_bm25` library. TF-IDF assigns weights to terms based on their frequency in a document and across the collection, then uses cosine similarity to compare the query with each FAQ. Both methods rank results from highest to lowest score.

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

BM25 did slightly better overall. Based on NDCG@5, out of the 20 queries, 12 were ties, TF-IDF did better on 4 and BM25 did better on 4. Precision@5 is the same for both since most queries only have one relevant FAQ, so 0.2 is the max for those.

### Evaluation Metrics
- **Precision@5:** Number of relevant FAQs in the top five results divided by five.
- **NDCG@5:** Measures how well relevant FAQs are ranked in the top five results, giving more credit to higher positions.
- **MRR:** Average reciprocal rank of the first relevant FAQ across all test queries. The evaluation uses the top five results.

### Results Analysis
Both methods returned at least one labeled relevant FAQ in the top five for all 20 test queries. Both also ranked a relevant FAQ first for 11 of the 20 queries and retrieved 25 of the 27 labeled query-FAQ relevance pairs. The maximum possible mean Precision@5 with these labels is 0.2700, since each query has only one or two labeled relevant FAQs.

BM25 achieved higher overall NDCG@5 and MRR, meaning it generally ranked relevant FAQs higher on this test set. For example, when asked whether first-year applicants have to submit SAT scores, BM25 returned a relevant FAQ at rank 1 while TF-IDF returned its first relevant FAQ at rank 4. However, for the question about where visitors should park on campus, TF-IDF returned a relevant FAQ at rank 1 while BM25 returned it at rank 2.

## Limitations and Future Improvements
The current dataset mainly focuses on admissions-related questions, so it does not cover every campus service. Both retrieval methods rely on matching words and may struggle when users phrase questions differently from the original FAQs. The evaluation is also limited to 20 queries with manually assigned relevance labels, which may not include every useful result.

Future improvements could include expanding the FAQ dataset, adding more evaluation queries, experimenting with query expansion or semantic retrieval, and updating the dataset as university information changes.

## Conclusion
The Campus FAQ Search Engine provides a simple way for students to search university FAQs using two information retrieval methods. Both BM25 and TF-IDF performed well at retrieving at least one relevant result on the test set, with BM25 achieving slightly better overall ranking performance. The project demonstrates how information retrieval techniques can be applied to a real-world problem using a curated dataset, shared preprocessing, ranked retrieval, and evaluation metrics.
