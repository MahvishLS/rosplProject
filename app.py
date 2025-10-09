import streamlit as st
from recommender import get_recommendations

st.set_page_config(page_title="Credit Card Dashboard", page_icon="💳")

st.title("💳 Credit Card Recommendation System")

age = st.number_input('Enter your age:', min_value=0, max_value=120, value=25)
salary = st.number_input('Enter monthly income:', min_value=0, value=25000)
max_annual_fee = st.number_input('Enter max annual fee:', min_value=0, value=1000)
benefits = st.text_input('Enter benefit requirements (comma separated):', 'cashback, lounge')

if st.button('Show Recommendations'):
    results = get_recommendations(age, salary, max_annual_fee, benefits)
    st.dataframe(results)
