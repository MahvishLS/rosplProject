# CredAdvisor

**CredAdvisor** is a professional **Credit Card Recommendation System** designed to help users find the most suitable credit cards based on their **age, income, desired benefits, and annual fee preferences**. The system leverages **natural language processing** and **machine learning techniques** to intelligently match user requirements with card features from a dataset.

---

## Features

Top Card Recommendations: Displays the best 2 credit cards matched to user inputs.
Eligibility Verification: Automatically checks age and income eligibility before recommending cards.
Custom Benefit Filtering: Search for cards with benefits such as cashback, travel perks, or lounge access.
Annual Fee Filters: Excludes cards beyond the user’s specified annual fee.
Smart Recommendation Engine: Uses TF-IDF vectorization, cosine similarity, and coverage scoring to calculate card relevance.
Component-Based Structure:
app.py — Streamlit UI with sidebar navigation and home layout
recommender.py — Core recommendation engine
data_utils.py — Handles data loading, preprocessing, and cleaning
text_utils.py — Text normalization and NLP preprocessing functions
---

## Screenshots

<img width="1390" height="735" alt="image" src="https://github.com/user-attachments/assets/5ef194f9-5fc1-4954-9372-afd3fafd02a9" />

<img width="1399" height="684" alt="image" src="https://github.com/user-attachments/assets/208f0c92-7a42-4539-8555-a91615b207bf" />
<img width="1076" height="798" alt="image" src="https://github.com/user-attachments/assets/c031199d-f281-4246-9a45-2500f4bc2b57" />

---

## How It Works (Brief)

1. **Data Processing:** Loads and normalizes card eligibility and benefits from `CreditCardsData.csv`.
2. **Requirement Matching:** User requirements are converted into TF-IDF vectors and compared with card descriptions using cosine similarity.
3. **Coverage Scoring:** Measures how well each card meets the user’s benefit requirements.
4. **Score Adjustment:** Scores are adjusted based on eligibility, fees, and coverage.
5. **Top Recommendations:** Returns the **two best cards** while avoiding duplicates from the same bank.

---

## Technologies Used

Python 3.x — Core programming language
Streamlit — Interactive web app interface
scikit-learn — TF-IDF and similarity computation
Pandas / NumPy — Data management and processing
Regex & String Processing — Eligibility rule extraction
Custom CSS — Enhanced visuals and styling for Streamlit UI

---

## Run Locally
Clone the repository:
git clone https://github.com/your-username/CredAdvisor.git
cd CredAdvisor

Install dependencies:
pip install -r requirements.txt

Run the Streamlit app:
streamlit run app.py
