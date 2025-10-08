**CredAdvisor** is a professional **Credit Card Recommendation System** that suggests the best credit cards for users based on their age, income, desired benefits, and maximum annual fee. The system uses **natural language processing** and **cosine similarity** to match user requirements with card features.


## Features

- Recommends **top 2 credit cards** from a dataset based on user profile.
- Allows filtering based on:
  - Age eligibility
  - Monthly income
  - Maximum annual fee
  - Desired card benefits (cashback, lounge access, etc.)
- Uses **TF-IDF vectorization** and **cosine similarity** to match requirements.
- Computes **coverage scores** to ensure user requirements are well-met.

## Installation

1. Clone the repository:

```bash
git clone https://github.com/<your-username>/rosplProject.git
cd rosplProject

python -m venv venv
source venv/bin/activate      # Linux/macOS
venv\Scripts\activate         # Windows

pip install -r requirements.txt

Usage

Make sure CreditCardsData.csv is in the same directory as the Python files.

Run the Streamlit app:
streamlit run app.py

Enter user details:
Age
Monthly income
Maximum annual fee
Desired benefits 

Click "Show Recommendations" to get the top recommended credit cards.

## Screenshots

<img width="1076" height="798" alt="image" src="https://github.com/user-attachments/assets/c23df968-c2df-4d85-a924-1e4609699245" />


