import numpy as np
import re
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
from text_utils import extract_age_range, normalize_text_for_matching
from data_utils import load_data 

def eligibility_matches_user(elig_text, user_age, user_salary):
    min_age, max_age = extract_age_range(elig_text)
    age_ok = True
    if min_age and user_age is not None:
        age_ok = user_age >= min_age
    if max_age and user_age is not None:
        age_ok = age_ok and (user_age <= max_age)
    salary_ok = True
    if user_salary is not None:
        found_salary_thresholds = re.findall(r'(\d{2,3}[,\d{3}]*(?:\.\d+)?(?:\s*[kK]|\s*[lL]akh|\s*[lL]akhs)?)', elig_text)
        def parse_num_token(tok):
            t = tok.replace(',','').lower().strip()
            m = re.match(r'(\d+(\.\d+)?)[\s]*k', t)
            if m:
                return int(float(m.group(1)) * 1000)
            m = re.match(r'(\d+(\.\d+)?)\s*lakh', t)
            if m:
                return int(float(m.group(1)) * 100000)
            try:
                return int(float(re.sub(r'[^\d.]','', t)))
            except:
                return None
        parsed = [parse_num_token(x) for x in found_salary_thresholds]
        parsed = [p for p in parsed if p is not None]
        if parsed:
            salary_ok = any(user_salary >= p for p in parsed)
    return age_ok and salary_ok

def coverage_score(requirement_tokens, card_text):
    if not requirement_tokens:
        return 0.0
    found = 0
    ct = normalize_text_for_matching(card_text)
    for tok in requirement_tokens:
        tok_n = normalize_text_for_matching(tok)
        if not tok_n:
            continue
        if tok_n in ct:
            found += 1
        else:
            tok_words = tok_n.split()
            word_matches = sum(1 for w in tok_words if w in ct)
            if tok_words and (word_matches / len(tok_words)) >= 0.6:
                found += 1
    return found / len(requirement_tokens)

def get_recommendations(age, salary, max_annual_fee, benefits):
    df, vectorizer, tfidf_matrix = load_data()

    requirement_tokens = [r.strip() for r in re.split(r'[,\n;]+', benefits) if r.strip()]
    requirement_tokens = list(dict.fromkeys(requirement_tokens))
    requirements_full = " ".join(requirement_tokens).lower()

    user_query = requirements_full
    if age is not None:
        user_query += f" age {age}"
    if salary is not None:
        user_query += f" monthly income {salary}"

    user_vec = vectorizer.transform([user_query])
    cosine_scores = cosine_similarity(user_vec, tfidf_matrix).flatten()

    alpha, beta = 0.6, 0.4
    scores = []
    for i, base_score in enumerate(cosine_scores):
        card_text = df.loc[i, 'combined_text']
        cov = coverage_score(requirement_tokens, card_text)
        base_scaled = np.sqrt(base_score)
        base_scaled = min(1.0, base_scaled * 1.6)
        combined = alpha * base_scaled + beta * cov

        elig_ok = eligibility_matches_user(df.loc[i, 'Eligibility'], age, salary)
        fee_exceed = max_annual_fee is not None and df.loc[i, 'annual_fee_numeric'] is not None and df.loc[i, 'annual_fee_numeric'] > max_annual_fee
        if not elig_ok:
            combined *= 0.6
        if fee_exceed:
            combined *= 0.5
        if cov >= 0.75:
            combined *= 1.08
        combined = max(0, min(1, combined))
        scores.append(combined)

    first_idx = np.argmax(scores[:21])
    first_score = scores[first_idx]

    second_idx_candidates = [i for i in np.argsort(scores)[::-1]
                             if scores[i] < first_score and df.loc[i, 'Bank Name'] != df.loc[first_idx, 'Bank Name']]

    result_cards = [{
        'Card Type': df.loc[first_idx, 'Card Type'],
        'Bank Name': df.loc[first_idx, 'Bank Name'],
        'Card Benefits': df.loc[first_idx, 'Card Benefits'],
        'Final Match Score': round(scores[first_idx], 4)
    }]

    if second_idx_candidates:
        second_idx = second_idx_candidates[0]
        result_cards.append({
            'Card Type': df.loc[second_idx, 'Card Type'],
            'Bank Name': df.loc[second_idx, 'Bank Name'],
            'Card Benefits': df.loc[second_idx, 'Card Benefits'],
            'Final Match Score': round(scores[second_idx], 4)
        })

    return pd.DataFrame(result_cards)
