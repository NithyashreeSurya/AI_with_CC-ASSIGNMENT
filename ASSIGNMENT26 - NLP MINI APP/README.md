# NLP Mini Project - Smart Keyword Extractor

## Description

This project extracts important keywords from a given text using basic Natural
Language Processing techniques.

## Technologies Used

- Python
- Streamlit
- Scikit-learn

## Features

- Extracts top keywords from text
- Removes punctuation and common stop words
- Uses TF-IDF scoring for multi-sentence input
- Provides a simple interactive web interface

## How to Run

1. Install dependencies:

   ```powershell
   py -m pip install -r requirements.txt
   ```

2. Run the app:

   ```powershell
   py -m streamlit run app.py
   ```

## Method Used

- Convert text to lowercase
- Remove punctuation
- Remove stop words
- Rank keywords using word frequency or TF-IDF scores

## Output

The app displays the top keywords, basic word counts, a cleaned text preview,
and the most frequent useful words.
