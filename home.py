import streamlit as st
import pandas as pd
import numpy as np

# --- PAGE CONFIG ---
st.set_page_config(page_title="🏠 House Price Predictor", page_icon="🏠")

st.title("🏡 House Price Prediction")
st.write("Click GO button to go to Prediction Page")

# --- BUTTON TO NEXT PAGE ---
if st.button("GO ➡️"):
    st.switch_page("pages/website.py")  # Streamlit built-in navigation
