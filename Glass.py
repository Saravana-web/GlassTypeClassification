import streamlit as st
import pickle
import numpy as np

# Load trained model
with open('glass_model.pkl', 'rb') as f:
    model = pickle.load(f)

st.title("Glass Type Classification App")
st.write("Predict the type of glass using chemical composition")

# Input fields
RI = st.number_input("Refractive Index (RI)")
Na = st.number_input("Sodium (Na)")
Mg = st.number_input("Magnesium (Mg)")
Al = st.number_input("Aluminum (Al)")
Si = st.number_input("Silicon (Si)")
K  = st.number_input("Potassium (K)")
Ca = st.number_input("Calcium (Ca)")
Ba = st.number_input("Barium (Ba)")
Fe = st.number_input("Iron (Fe)")

if st.button("Predict Glass Type"):
    input_data = np.array([[RI, Na, Mg, Al, Si, K, Ca, Ba, Fe]])
    prediction = model.predict(input_data)

    st.success(f"Predicted Glass Type: {prediction[0]}")
