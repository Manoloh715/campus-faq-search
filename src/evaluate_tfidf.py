from pathlib import Path

import pandas as pd

from tfidf_search import df, search
from evaluate_bm25 import precision_at_k, ndcg_at_k, reciprocal_rank


# same queries and metrics as the BM25 eval so we can compare them
project = Path(__file__).resolve().parents[1]
queries = pd.read_csv(project / "evaluation" / "bm25_queries.csv")

k = 5
precision_scores = []
ndcg_scores = []
rr_scores = []

for i in range(len(queries)):
    query_id = queries["query_id"][i]
    query = queries["query"][i]

    relevant_ids = set()
    for value in str(queries["relevant_ids"][i]).split(";"):
        relevant_ids.add(int(value))

    ranked_ids = search(query, top_k=len(df))["id"].tolist()

    precision = precision_at_k(ranked_ids, relevant_ids, k)
    ndcg = ndcg_at_k(ranked_ids, relevant_ids, k)
    rr = reciprocal_rank(ranked_ids, relevant_ids)

    precision_scores.append(precision)
    ndcg_scores.append(ndcg)
    rr_scores.append(rr)

    print(f"{query_id}: {query}")
    print(f"  Expected IDs: {sorted(relevant_ids)}")
    print(f"  Top {k} IDs: {ranked_ids[:k]}")
    print(f"  P@{k}: {precision:.4f}  NDCG@{k}: {ndcg:.4f}  RR: {rr:.4f}")

n = len(queries)

print("\nTF-IDF Evaluation Summary")
print(f"Queries: {n}")
print(f"Mean Precision@{k}: {sum(precision_scores) / n:.4f}")
print(f"Mean NDCG@{k}: {sum(ndcg_scores) / n:.4f}")
print(f"MRR: {sum(rr_scores) / n:.4f}")