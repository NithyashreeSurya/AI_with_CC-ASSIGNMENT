'''
Assignment (03/04/2026)  
Assignment Name: NLP Mini App  
Description: Build a chatbot, fake news detector, or keyword extractor.
'''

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
    sentences = re.split(r"(?<=[.!?])\s+|\n+", text.strip())
    return [sentence.strip() for sentence in sentences if sentence.strip()]


def preprocess_text(text):
    text = text.lower()
    text = text.translate(str.maketrans("", "", string.punctuation))
    words = [word for word in text.split() if word not in STOP_WORDS and len(word) > 2]
    return " ".join(words)


def extract_keywords(text, num_keywords=5):
    sentences = split_sentences(text)
    cleaned_sentences = [preprocess_text(sentence) for sentence in sentences]
    cleaned_sentences = [sentence for sentence in cleaned_sentences if sentence]

    if not cleaned_sentences:
        return [], Counter(), ""

    if len(cleaned_sentences) == 1:
        words = cleaned_sentences[0].split()
        frequencies = Counter(words)
        keywords = [word for word, _ in frequencies.most_common(num_keywords)]
        return keywords, frequencies, cleaned_sentences[0]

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
        if term not in keywords:
            keywords.append(term)
        if len(keywords) == num_keywords:
            break

    all_words = " ".join(cleaned_sentences).split()
    frequencies = Counter(all_words)
    cleaned_preview = " | ".join(cleaned_sentences[:3])
    return keywords, frequencies, cleaned_preview


st.set_page_config(page_title="NLP Mini App", page_icon="🧠", layout="centered")

st.title("🧠 NLP Mini App: Smart Keyword Extractor")
st.write(
    "Paste any paragraph, article, or note to identify the most important keywords."
)

sample_text = (
    "Artificial intelligence is transforming healthcare by helping doctors analyze "
    "medical images, predict diseases, and personalize treatments for patients."
)

user_input = st.text_area(
    "Enter text",
    value=sample_text,
    height=220,
    help="Longer text gives better keyword extraction results.",
)

num_keywords = st.slider("Number of keywords", min_value=3, max_value=10, value=5)

if st.button("Extract Keywords", type="primary"):
    if not user_input.strip():
        st.warning("Please enter some text before extracting keywords.")
    else:
        keywords, frequencies, cleaned_preview = extract_keywords(user_input, num_keywords)

        if not keywords:
            st.error("No meaningful keywords were found. Try using a longer text sample.")
        else:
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
            top_words = frequencies.most_common(5)
            for word, count in top_words:
                st.write(f"- {word}: {count}")
                
                
                
                
'''
The output comes from the text you type in the input box. In this app, the sample text already filled in the text area is:

`Artificial intelligence is transforming healthcare by helping doctors analyze medical images, predict diseases, and personalize treatments for patients.`

When you click `Extract Keywords`, the app does this:

1. It converts the text to lowercase.
2. It removes punctuation like commas and periods.
3. It removes common stop words like `is`, `by`, `for`, `and`.
4. It keeps useful words such as `artificial`, `intelligence`, `healthcare`, `doctors`, `medical`, `images`, `predict`, `diseases`, `personalize`, `treatments`, `patients`.
5. It ranks important words and shows them as output.

So the output is based on the meaningful words left after cleaning.

For the sample input, the output will usually be keywords similar to:
- artificial
- intelligence
- healthcare
- medical
- treatments

The “comment line” text I gave in the input is just example text for testing. You can write in your assignment explanation something like:

The output shows the most important keywords extracted from the given input text after removing punctuation and common stop words.

Or a slightly longer version:

When the user enters text and clicks Extract Keywords, the program cleans the text, removes unnecessary words, and displays the top important keywords from the sentence or paragraph.
'''


'''
for example 
🧠 NLP Mini App: Smart Keyword Extractor
Paste any paragraph, article, or note to identify the most important keywords.

Enter text

Artificial intelligence is transforming healthcare by helping doctors analyze medical images, predict diseases, and personalize treatments for patients.
Number of keywords

3
10

Top Keywords
artificial
intelligence
transforming
healthcare
helping
Quick Analysis
Original words

18
Useful words after cleaning

14
Cleaned Text Preview
artificial intelligence transforming healthcare helping doctors analyze medical images predict diseases personalize treatments patients

Most Frequent Useful Words
artificial: 1
intelligence: 1
transforming: 1
healthcare: 1
helping: 1

'''