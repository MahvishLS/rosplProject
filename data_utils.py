import pandas as pd
import numpy as np
import re
from sklearn.feature_extraction.text import TfidfVectorizer
import streamlit as st
from text_utils import normalize_whitespace, normalize_text_for_matching

def safe_read_csv(path):
    for enc in ['utf-8', 'latin1', 'cp1252']:
        try:
            return pd.read_csv(path, encoding=enc)
        except:
            continue
    raise Exception("Could not read CSV")

def extract_annual_fee(fee_text):
    if not isinstance(fee_text, str):
        return None
    fee_text = fee_text.replace(',', '')
    m = re.search(r'(\d+)', fee_text)
    if m:
        return int(m.group(1))
    return None

@st.cache_data
def load_data():
    df = safe_read_csv('CreditCardsData.csv')  
    expected_cols = ['Bank Name', 'Eligibility', 'Annual Fee', 'Joining Fee', 'Card Type', 'Card Benefits']
    missing = [c for c in expected_cols if c not in df.columns]
    if missing:
        raise ValueError(f"Missing columns: {missing}")

    df['Eligibility'] = df['Eligibility'].apply(normalize_whitespace)
    df['Card Benefits'] = df['Card Benefits'].apply(normalize_whitespace)
    df['combined_text'] = (df['Eligibility'].fillna('') + ' ' + df['Card Benefits'].fillna('')).str.lower()
    df['combined_text_norm'] = df['combined_text'].apply(normalize_text_for_matching)
    df['annual_fee_numeric'] = df['Annual Fee'].apply(extract_annual_fee)

    vectorizer = TfidfVectorizer(stop_words='english', ngram_range=(1,2), max_df=0.88)
    tfidf_matrix = vectorizer.fit_transform(df['combined_text'])
    return df, vectorizer, tfidf_matrix


