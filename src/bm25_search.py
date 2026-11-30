from pathlib import Path

import pandas as pd
from rank_bm25 import BM25Okapi
from preprocess import tokenize


# Load the real FAQ collection, relative to the project directory.
data_path = Path(__file__).resolve().parents[1] / "data" / "faqs.csv"
df = pd.read_csv(data_path)

# Combine each FAQ question and answer into one searchable document.
documents = []
for _, row in df.iterrows():
    document = f"{row['question']} {row['answer']}"
    documents.append(document)

# Use the same preprocessing as the TF-IDF implementation.
tokenized_documents = [tokenize(document) for document in documents]
bm25 = BM25Okapi(tokenized_documents)


def search(query, top_k=5):
    tokenized_query = tokenize(query)
    scores = bm25.get_scores(tokenized_query)

    results = df.copy()
    results["score"] = scores

    # Do not return unrelated zero-score results.
    results = results[results["score"] > 0]
    results = results.sort_values(
        by="score", ascending=False, kind="stable"
    ).head(top_k)

    return results


if __name__ == "__main__":
    while True:
        query = input("\nEnter a campus question (or type 'quit'): ").strip()

        if query.lower() == "quit":
            break

        results = search(query)

        if results.empty:
            print("\nNo matching FAQs found.")
            continue

        print("\nTop Results:\n")

        for rank, (_, row) in enumerate(results.iterrows(), start=1):
            print(f"{rank}. {row['question']}")
            print(f"Category: {row['category']}")
            print(f"Answer: {row['answer']}")
            print(f"Source: {row['source']}")
            print(f"BM25 Score: {row['score']:.4f}")
            print()
