'''
Assignment (21/03/2026)
Assignment Name : Build a Text Cleaner
Description : Write code to remove punctuation, lowercase text, remove stopwords and test it.
'''


import nltk
from nltk.corpus import stopwords
import string

# nltk.download('stopwords')

def clean_text(text):
    text = text.lower()
    text = text.translate(str.maketrans('', '', string.punctuation))
    
    words = text.split()
    stop_words = set(stopwords.words('english'))
    
    cleaned_words = [word for word in words if word not in stop_words]
    
    return " ".join(cleaned_words)


# 🔍 User Input
text = input("Enter text: ")
cleaned = clean_text(text)

print("Cleaned text:", cleaned)