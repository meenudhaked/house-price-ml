import streamlit as st
import pickle
import numpy as np

with open('model.pkl', 'rb') as file:
    model = pickle.load(file)

st.title("🏡 House Price Prediction App")
st.write("Ghar ka area aur bedrooms daalein aur anumanit keemat jaanein.")

area = st.number_input("Area (in sq. ft.)", min_value=500, max_value=10000, value=1500, step=100)
bedrooms = st.slider("Number of Bedrooms", min_value=1, max_value=6, value=3)

if st.button("Predict Price"):
    features = np.array([[area, bedrooms]])
    prediction = model.predict(features)
    st.success(f"Anumanit Keemat: ₹ {prediction[0]:.2f} Lakhs")
