import re
import string
import nltk
import emoji
from bs4 import BeautifulSoup
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer, WordNetLemmatizer
import pandas as pd


nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')
nltk.download('wordnet')

# natural language processing
def lower_text(text):
    text = text.lower()
    return text

def remove_whitespace(text):
    text = re.sub(r"\s+", " ", text).strip()
    return text

def html_tag_remove(text):
    soup = BeautifulSoup(text, "html.parser")
    text = soup.get_text(separator=" ")
    return text

#url normalization

def normalize_url(text):
    text = re.sub(r'https?://\S+|www\.S', 'URL', text)
    return text

#Contraction expansion-->Abbreviated form expansion
def contraction_expansion(text):
    contractions = {"i'm":"i am", "don't":"do not", "it's":"it is"}
    for word, expanded in contractions.items():
        text = text.replace(word, expanded)
    return text

#punctuation removal
def punc_remove(text):
    text = text.translate(str.maketrans('','', string.punctuation))
    return text

#numbers removal
def remove_number(text):
    text = re.sub(r'\d+', '', text)
    return text

def tokenize(text):
    tokens = word_tokenize(text)
    return tokens

def remove_stopword(tokens):
    stop_words = set(stopwords.words("english"))
    filtered_tokens = [word for word in tokens if word not in stop_words]
    return filtered_tokens

#stemming--> extracting the root form of a word(fast but not always meaningful)
def stemming(filtered_tokens):
    stemmer = PorterStemmer()
    stemmed_words = [stemmer.stem(word) for word in filtered_tokens]
    return stemmed_words


#Lemmatizer --> extracting right root word grammertically - most effective
def lemmatize(filtered_tokens):
    lemmatizer = WordNetLemmatizer()
    #'v' means lemmatize as verb
    lemmatized_words = [lemmatizer.lemmatize(word, pos='v') for word in filtered_tokens]
    return lemmatized_words
    

def controlled_normalize(text):
    if pd.isna(text):
        return text
    text = html_tag_remove(text)
    text = lower_text(text)
    text = remove_whitespace(text)
    text = normalize_url(text)

    return text

def without_parser(text):
    if pd.isna(text):
        return text
    
    text = lower_text(text)
    text = remove_whitespace(text)
    text = normalize_url(text)
    return text

