"""
py -m streamlit run app.py

Assignment Name: NLP Mini App
Description: Build a chatbot, fake news detector, or keyword extractor.

This Streamlit app extracts important keywords from user-provided text.
"""

import re
import string
from collections import Counter

import streamlit as st
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS, TfidfVectorizer


CUSTOM_STOP_WORDS = {
    "would",
    "could",
    "also",
    "still",
    "much",
    "many",
    "like",
    "get",
    "got",
    "one",
    "two",
    "really",
}
STOP_WORDS = ENGLISH_STOP_WORDS.union(CUSTOM_STOP_WORDS)


def split_sentences(text):
    """Split text into sentences or line-based chunks."""
    sentences = re.split(r"(?<=[.!?])\s+|\n+", text.strip())
    return [sentence.strip() for sentence in sentences if sentence.strip()]


def preprocess_text(text):
    """Lowercase text, remove punctuation, and discard stop words."""
    text = text.lower()
    text = text.translate(str.maketrans("", "", string.punctuation))
    words = [
        word
        for word in text.split()
        if word not in STOP_WORDS and len(word) > 2
    ]
    return " ".join(words)


def extract_keywords(text, num_keywords=5):
    """Return top keywords, useful-word frequencies, and a cleaned preview."""
    sentences = split_sentences(text)
    cleaned_sentences = [preprocess_text(sentence) for sentence in sentences]
    cleaned_sentences = [sentence for sentence in cleaned_sentences if sentence]

    if not cleaned_sentences:
        return [], Counter(), ""

    all_words = " ".join(cleaned_sentences).split()
    frequencies = Counter(all_words)
    cleaned_preview = " | ".join(cleaned_sentences[:3])

    if len(cleaned_sentences) == 1:
        keywords = [word for word, _ in frequencies.most_common(num_keywords)]
        return keywords, frequencies, cleaned_preview

    vectorizer = TfidfVectorizer(ngram_range=(1, 2))
    matrix = vectorizer.fit_transform(cleaned_sentences)
    scores = matrix.sum(axis=0).A1
    feature_names = vectorizer.get_feature_names_out()

    ranked_items = sorted(
        zip(feature_names, scores),
        key=lambda item: item[1],
        reverse=True,
    )

    keywords = []
    for term, _ in ranked_items:
        keywords.append(term)
        if len(keywords) == num_keywords:
            break

    return keywords, frequencies, cleaned_preview


def main():
    st.set_page_config(
        page_title="NLP Mini App",
        page_icon=":brain:",
        layout="centered",
    )

    st.title("NLP Mini App: Smart Keyword Extractor")
    st.write(
        "Paste any paragraph, article, or note to identify the most important "
        "keywords."
    )

    sample_text = (
        "Artificial intelligence is transforming healthcare by helping doctors "
        "analyze medical images, predict diseases, and personalize treatments "
        "for patients."
    )

    user_input = st.text_area(
        "Enter text",
        value=sample_text,
        height=220,
        help="Longer text gives better keyword extraction results.",
    )

    num_keywords = st.slider(
        "Number of keywords",
        min_value=3,
        max_value=10,
        value=5,
    )

    if st.button("Extract Keywords", type="primary"):
        if not user_input.strip():
            st.warning("Please enter some text before extracting keywords.")
            return

        keywords, frequencies, cleaned_preview = extract_keywords(
            user_input,
            num_keywords,
        )

        if not keywords:
            st.error("No meaningful keywords were found. Try using a longer text sample.")
            return

        st.subheader("Top Keywords")
        for index, keyword in enumerate(keywords, start=1):
            st.write(f"{index}. {keyword}")

        st.subheader("Quick Analysis")
        col1, col2 = st.columns(2)
        col1.metric("Original words", len(user_input.split()))
        col2.metric("Useful words after cleaning", sum(frequencies.values()))

        st.subheader("Cleaned Text Preview")
        st.caption(cleaned_preview)

        st.subheader("Most Frequent Useful Words")
        for word, count in frequencies.most_common(5):
            st.write(f"- {word}: {count}")


if __name__ == "__main__":
    main()
