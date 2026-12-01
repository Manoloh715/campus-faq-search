from pathlib import Path
import sys

import streamlit as st

# The existing search modules also run directly as scripts from src/.
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from bm25_search import search as bm25_search
from tfidf_search import search as tfidf_search


SEARCH_METHODS = {
    "BM25": bm25_search,
    "TF-IDF": tfidf_search,
}


def main():
    st.set_page_config(page_title="Campus FAQ Search")
    st.title("Campus FAQ Search")

    with st.form("faq_search"):
        question = st.text_input(
            "Campus question",
            placeholder="How do I apply for financial aid?",
        )
        method = st.radio("Search method", list(SEARCH_METHODS), horizontal=True)
        submitted = st.form_submit_button("Search", type="primary")

    if not submitted:
        return

    question = question.strip()
    if not question:
        st.warning("Enter a campus question to search.")
        return

    results = SEARCH_METHODS[method](question)
    if results.empty:
        st.info("No matching FAQs found.")
        return

    st.header(f"{method} results")
    for _, row in results.iterrows():
        st.subheader(row["question"])
        st.caption(f"{row['category']} · Score {row['score']:.4f}")
        st.write(row["answer"])
        source = row.get("source")
        if isinstance(source, str) and source.startswith(("https://", "http://")):
            st.link_button("View source", source)


if __name__ == "__main__":
    main()
