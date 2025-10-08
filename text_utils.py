import re
import pandas as pd

def normalize_whitespace(s):
    if pd.isna(s):
        return ""
    return re.sub(r'\s+', ' ', str(s)).strip()

def normalize_text_for_matching(s):
    if not isinstance(s, str):
        return ""
    s = s.replace('–','-').replace('—','-')
    s = s.lower()
    s = re.sub(r'[^\w\s]', ' ', s)
    s = re.sub(r'\s+', ' ', s).strip()
    return s

def extract_age_range(elig_text):
    if not isinstance(elig_text, str):
        return (None, None)
    text = elig_text.replace('–','-').replace('—','-')
    m = re.search(r'(\d{2,3})\s*-\s*(\d{2,3})', text)
    if m:
        return (int(m.group(1)), int(m.group(2)))
    m = re.search(r'between\s+(\d{2,3})\s+and\s+(\d{2,3})', text, flags=re.I)
    if m:
        return (int(m.group(1)), int(m.group(2)))
    m = re.search(r'min(?:imum)?\s*(?:age)?\s*(?:is)?\s*(\d{2,3})', text, flags=re.I)
    if m:
        return (int(m.group(1)), None)
    m = re.search(r'max(?:imum)?\s*(?:age)?\s*(?:is)?\s*(\d{2,3})', text, flags=re.I)
    if m:
        return (None, int(m.group(1)))
    return (None, None)