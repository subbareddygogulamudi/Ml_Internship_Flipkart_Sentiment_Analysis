
import streamlit as st
import pickle
import numpy as np
st.set_page_config(page_title="Flipkart Review Sentiment Analysis",layout="centered")

st.title("Flipkart Review Sentiment Analysis")
st.subheader("Predict whether a customer review is Positive or Negative")

@st.cache_resource
def load_model():
    with open("Sentiment_analysis_model.pkl", "rb") as f:
        model = pickle.load(f)
    return model

model = load_model()
review = st.text_area("Enter Flipkart Product Review",height=150,
    placeholder="Type or paste the review text here...")

if st.button("Predict Sentiment"):
    if review.strip() == "":
        st.warning("Please enter a review text.")
    else:
        prediction = model.predict([review])[0]

        if prediction == 1:
            st.success("✅ Positive Review")
        else:
            st.error("❌ Negative Review")
            
