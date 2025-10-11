import streamlit as st

st.set_page_config(page_title="CredAdvisor", page_icon="💳", layout="wide")

st.markdown("""
    <style>
    /* Hide Streamlit default menu and footer */
    #MainMenu, footer {visibility: hidden;}

    /* Center main container and add padding */
    .main {
        padding: 2rem 4rem;
        background-color: #f8fafc;
    }

    /* Headings */
    h1 {
        text-align: center;
        color: #0A2647;
        font-weight: 800;
        font-size: 3rem;         /* Increased from 2.5rem */
        margin-bottom: 1rem;
    }

    h2, .stHeader {
        color: #144272;
        font-size: 2.2rem;       /* Increased from 1.7rem */
        margin-top: 1.8rem;
        margin-bottom: 1rem;
        font-weight: 700;
    }

    /* Paragraph text */
    p, .stMarkdown, .stWrite {
        color: #334155;
        font-size: 1.25rem;      /* Increased from 1.05rem */
        line-height: 1.9;        /* More spacious */
        text-align: justify;
    }

    /* Benefit card hover effect */
    .benefit-card:hover {
        transform: translateY(-4px);
        box-shadow: 0px 6px 14px rgba(0, 0, 0, 0.15);
    }

    /* Benefit card image */
    .benefit-card img {
        border-radius: 12px;
        width: 100%;
        height: 200px;
        object-fit: cover;
        margin-bottom: 15px;
    }

    /* Benefit card titles */
    .benefit-card h3 {
        color: #0A2647;
        font-size: 1.6rem;       /* Increased from 1.2rem */
        margin-bottom: 10px;
        font-weight: 700;
        text-align: center;
    }

    /* Benefit card paragraph */
    .benefit-card p {
        font-size: 1.1rem;       /* Increased from 0.95rem */
        color: #475569;
        line-height: 1.6;
    }

    /* Button styling */
    .stButton>button {
        background-color: #0A2647;
        color: white;
        font-weight: 600;
        border-radius: 12px;
        padding: 0.8rem 1.6rem;   /* Slightly larger button */
        font-size: 1.2rem;        /* Larger text */
        transition: 0.3s;
    }

    .stButton>button:hover {
        background-color: #205295;
        transform: scale(1.05);
    }

        div.stButton > button:first-child {
        background-color: #e4f5f7;
        color: #ffffff !important; 
        font-size: 18px;
        border-radius: 10px;
        padding: 10px 20px;
        font-weight: bold;
    }
    div.stButton > button:first-child:hover {
        background-color: #aad6ec;
        color: white !important;
    }
    .benefit-card img:hover {
    transform: scale(1.03);
    transition: 0.3s ease;
    }
     section {
        padding: 2rem;
        border-radius: 12px;
        margin-bottom: 2rem;
    }
    .section-alt {
        background-color: #f1f5f9;
    }
    .section-primary {
        background-color: #e2e8f0;
    }

""", unsafe_allow_html=True)

# --- Main content ---
st.title("💳 CredAdvisor")
<div class="section-alt">
st.header("Your smart partner for finding the perfect card.")
</div>

st.write("""
The **Credit Card Companion App** helps users discover the best credit cards suited to their needs.  
Whether you're seeking cashback, travel rewards, lounge access, or premium privileges — this platform 
simplifies your decision with intelligent recommendations.

No more scrolling through endless websites or comparing dozens of options manually — our system 
analyzes your income, spending style, and benefit preferences to recommend cards that truly fit **you**.
""")

st.markdown("---")

# --- Section 1: Why Credit Cards Matter ---
st.header("Why Credit Cards Matter")
st.write("""
Credit cards today are more than just a payment method — they’re a lifestyle tool.  
A right credit card can **save money**, **offer luxury experiences**, and **enhance your financial score**.

From shopping discounts to airport lounge comfort, and from fuel savings to international travel rewards,  
credit cards empower users with convenience, safety, and exclusive privileges.

Our app ensures that you **maximize benefits** and **minimize costs** by finding cards tailored to your preferences.
""")

st.markdown("---")

# app features
st.header("Key Features of CredAdvisor")
st.write("""
- 🧠 **AI-Powered Recommendations**: Personalized credit card suggestions based on spending habits.  
- 💰 **Smart Comparison Tool**: Compare rewards, benefits, and annual fees side by side.  
- 📊 **Credit Utilization Insights**: Track how your card usage impacts your score.  
- 🔔 **Offers & Alerts**: Get notified about exclusive discounts and limited-time offers.  
- 🛡️ **Data Security**: End-to-end encrypted user data and anonymous analysis.
""")


# how it works section
st.header("How It Works")
st.write("""
1. **Sign Up** – Create your profile and share basic income/spending details.  
2. **Get Recommendations** – Our model analyzes your preferences to suggest top cards.  
3. **Compare & Apply** – Review shortlisted options and apply directly.  
4. **Track & Optimize** – Monitor your card usage and maximize benefits.
""")


# --- Section 2: Benefits Grid ---
st.header("Explore Benefits")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown('<div class="benefit-card">', unsafe_allow_html=True)
    st.image("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRW01qfBartH4SjOoyactteDtf12pv7PFfIyQ&s")  # add your image here
    st.markdown("<h3>Cashback & Savings</h3>", unsafe_allow_html=True)
    st.markdown("""
    <p>Get rewarded for every purchase!  
    Save on groceries, dining, and online shopping through instant cashback and reward points.</p>
    """, unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

with col2:
    st.markdown('<div class="benefit-card">', unsafe_allow_html=True)
    st.image("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRf_RiMlmVcW-bM6hHWWkU2VsgJgtGSZ6T5IJChSKKJzN0IpAN43wXM57SgBZJiPvFP5o0&usqp=CAU")  # add your image here
    st.markdown("<h3>Travel & Lounge Access</h3>", unsafe_allow_html=True)
    st.markdown("""
    <p>Fly in style with complimentary lounge access and travel insurance.  
    Earn miles and discounts on flight bookings worldwide.</p>
    """, unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

with col3:
    st.markdown('<div class="benefit-card">', unsafe_allow_html=True)
    st.image("https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcT4_QFDNZ3S9NWwkUcoKZ9fM-XEIJTjHOtzvQ&s")  # add your image here
    st.markdown("<h3>Premium Privileges</h3>", unsafe_allow_html=True)
    st.markdown("""
    <p>Experience luxury dining, concierge services, and fuel benefits  
    with high-end cards designed for elite lifestyles.</p>
    """, unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

st.markdown("""
<p>Earn up to <b>5% cashback</b> on groceries and dining, plus exclusive reward points for online purchases.</p>
""", unsafe_allow_html=True)


# --- Button to go to main app ---
st.markdown("<div style='text-align:center;'>", unsafe_allow_html=True)
if st.button("Recommendation Dashboard"):
    st.switch_page("app.py")
st.markdown("</div>", unsafe_allow_html=True)

# ----user feedback section------
st.header("What Our Users Say")
st.write("""
> "I found a card that doubled my travel rewards within minutes!" – <i>Riya M.</i>  
> "The recommendations were spot-on. Saved a lot on fuel & dining." – <i>Arjun K.</i>  
> "Clean, simple, and effective. Love the UI!" – <i>Sneha D.</i>
""")
# footer
st.markdown("""
---
<div style="text-align:center; color: #475569;">
    <p>© 2025 CredAdvisor | Built with ❤️ using Streamlit</p>
    <p><a href="https://github.com/credadvisor" target="_blank">GitHub</a> | 
    <a href="mailto:support@credadvisor.com">Contact Us</a></p>
</div>
""", unsafe_allow_html=True)


