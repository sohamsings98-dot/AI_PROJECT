import streamlit as st
import joblib
import numpy as np

model = joblib.load("model.pkl")

st.title("House Price Prediction Website")

st.divider()

st.write("This website uses machine learning for predicting house price with given features of the house. For using this website you can enter the inputs from this UI and then use predict button.")

st.divider()

bedrooms = st.number_input("Number of Bedrooms" , min_value = 0,value= 0)
bathrooms = st.number_input("Number of bathrooms", min_value= 0, value= 0)
livingarea = st.number_input("Living Area", min_value=0, value= 2000)
numberoffloors = st.number_input("Number of floors", min_value= 0, value= 3)
areaofthehouse = st.number_input("Area of the house(excluding basement)", min_value= 0, value=2000)
numberoffschoolsnearby = st.number_input("Number of schools nearby", min_value= 0, value=0)

st.divider()

X = [[bedrooms,bedrooms,livingarea,numberoffloors,areaofthehouse,numberoffschoolsnearby]]

predictbutton = st.button("Predict")

if predictbutton:
    
    st.balloons()
    
    X_array = np.array(X)
    
    prediction = model.predict(X_array) [0]
    
    st.write(f"Price prediction is ₹{prediction:,.2f}")
    
else:
    st.write("Please use predict button after entering values")



 #['number of bedrooms', 'number of bathrooms', 'living area',
 #'number of floors', 'Area of the house(excluding basement)','Number of schools nearby']