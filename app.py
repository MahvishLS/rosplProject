import streamlit as st
from recommender import get_recommendations

# --- PAGE CONFIGURATION ---
st.set_page_config(page_title="Credit Card Dashboard", page_icon="💳")

# --- PAGE TITLE ---
st.title("💳 Credit Card Recommendation System")

# --- USER INPUT SECTION ---
# Get user's age
age = st.number_input('Enter your age:', min_value=0, max_value=120, value=25)

# Get user's monthly income
salary = st.number_input('Enter monthly income:', min_value=0, value=25000)

# Get user's preferred maximum annual fee limit
max_annual_fee = st.number_input('Enter max annual fee:', min_value=0, value=1000)

# Get user's preferred benefits as comma-separated values
benefits = st.text_input('Enter benefit requirements (comma separated):', 'cashback, lounge')

# --- RECOMMENDATION BUTTON ---
# When the user clicks the button, generate credit card recommendations
if st.button('Show Recommendations'):
    # Call the recommendation function from recommender.py
    results = get_recommendations(age, salary, max_annual_fee, benefits)
    
    # Display the recommended cards in a clean, scrollable table
    st.dataframe(results)
