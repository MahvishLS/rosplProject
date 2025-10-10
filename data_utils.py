import pandas as pd
import numpy as np
import re
from sklearn.feature_extraction.text import TfidfVectorizer
import streamlit as st
from text_utils import normalize_whitespace, normalize_text_for_matching


# ---------------------------------
# Try reading CSV with fallback encodings to handle weird Excel exports
# ---------------------------------
def safe_read_csv(path):
    for enc in ['utf-8', 'latin1', 'cp1252']:
        try:
            return pd.read_csv(path, encoding=enc)
        except:
            continue
    raise Exception("Could not read CSV")  # none worked


# ---------------------------------
# Extract numeric value from annual fee strings (e.g. "₹499", "1000 INR", etc.)
# ---------------------------------
def extract_annual_fee(fee_text):
    if not isinstance(fee_text, str):
        return None
    fee_text = fee_text.replace(',', '')  # remove commas like "1,499"
    m = re.search(r'(\d+)', fee_text)     # extract first numeric group
    if m:
        return int(m.group(1))
    return None


# ---------------------------------
# Load, normalize, and vectorize credit card data
# Cached for efficiency so Streamlit doesn’t recompute on every rerun
# ---------------------------------
@st.cache_data
def load_data():
    # Load CSV and verify structure
    df = safe_read_csv('CreditCardsData.csv')
    expected_cols = ['Bank Name', 'Eligibility', 'Annual Fee', 'Joining Fee', 'Card Type', 'Card Benefits']
    missing = [c for c in expected_cols if c not in df.columns]
    if missing:
        raise ValueError(f"Missing columns: {missing}")

    # --- TEXT CLEANING ---
    df['Eligibility'] = df['Eligibility'].apply(normalize_whitespace)
    df['Card Benefits'] = df['Card Benefits'].apply(normalize_whitespace)

    # Merge relevant text fields into one composite document per card
    df['combined_text'] = (
        df['Eligibility'].fillna('') + ' ' + df['Card Benefits'].fillna('')
    ).str.lower()

    # Normalized version (stripped, lowercased, punctuation-cleaned)
    df['combined_text_norm'] = df['combined_text'].apply(normalize_text_for_matching)

    # Extract annual fee as numeric column for filtering/scoring
    df['annual_fee_numeric'] = df['Annual Fee'].apply(extract_annual_fee)

    # --- FEATURE ENGINEERING ---
    # TF-IDF vectorizer setup for matching user queries to card text
    vectorizer = TfidfVectorizer(
        stop_words='english',
        ngram_range=(1, 2),  # include bigrams to catch benefit phrases like "cash back"
        max_df=0.88          # ignore overly common words
    )
    tfidf_matrix = vectorizer.fit_transform(df['combined_text'])

    # Return all three objects for reuse in the recommender
    return df, vectorizer, tfidf_matrix
