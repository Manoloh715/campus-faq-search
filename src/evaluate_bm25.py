import math
from pathlib import Path

import pandas as pd


def precision_at_k(ranked_ids, relevant_ids, k):
    hits = sum(faq_id in relevant_ids for faq_id in ranked_ids[:k])
    return hits / k


def ndcg_at_k(ranked_ids, relevant_ids, k):
    # Binary relevance: 1 for relevant, 0 otherwise.
    dcg = sum(
        1 / math.log2(rank + 1)
        for rank, faq_id in enumerate(ranked_ids[:k], start=1)
        if faq_id in relevant_ids
    )
    ideal_dcg = sum(
        1 / math.log2(rank + 1)
        for rank in range(1, min(len(relevant_ids), k) + 1)
    )
    return dcg / ideal_dcg if ideal_dcg else 0.0


def reciprocal_rank(ranked_ids, relevant_ids):
    for rank, faq_id in enumerate(ranked_ids, start=1):
        if faq_id in relevant_ids:
            return 1 / rank
    return 0.0


def main():
    from bm25_search import df, search

    project = Path(__file__).resolve().parents[1]
    queries = pd.read_csv(project / "evaluation" / "bm25_queries.csv")
    corpus_ids = set(df["id"])
    k = 5
    precision_scores = []
    ndcg_scores = []
    rr_scores = []

    for row in queries.itertuples(index=False):
        relevant_ids = {int(value) for value in str(row.relevant_ids).split(";")}
        if not relevant_ids <= corpus_ids:
            raise ValueError(f"Unknown FAQ IDs for {row.query_id}: {relevant_ids - corpus_ids}")

        # Use the full returned ranking for MRR and its first five for P/NDCG.
        ranked_ids = search(row.query, top_k=len(df))["id"].tolist()
        precision = precision_at_k(ranked_ids, relevant_ids, k)
        ndcg = ndcg_at_k(ranked_ids, relevant_ids, k)
        rr = reciprocal_rank(ranked_ids, relevant_ids)
        precision_scores.append(precision)
        ndcg_scores.append(ndcg)
        rr_scores.append(rr)

        print(f"{row.query_id}: {row.query}")
        print(f"  Expected IDs: {sorted(relevant_ids)}")
        print(f"  Top {k} IDs: {ranked_ids[:k]}")
        print(f"  P@{k}: {precision:.4f}  NDCG@{k}: {ndcg:.4f}  RR: {rr:.4f}")

    n = len(queries)
    print("\nBM25 Evaluation Summary")
    print(f"Queries: {n}")
    print(f"Mean Precision@{k}: {sum(precision_scores) / n:.4f}")
    print(f"Mean NDCG@{k}: {sum(ndcg_scores) / n:.4f}")
    print(f"MRR: {sum(rr_scores) / n:.4f}")


if __name__ == "__main__":
    main()
