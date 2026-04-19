import streamlit as st

st.title("🌾 Smart Farming AI")

rainfall = st.slider("Rainfall", 50, 300, 120)
temperature = st.slider("Temperature", 15, 40, 25)
humidity = st.slider("Humidity", 30, 90, 60)

N = st.slider("Nitrogen", 20, 150, 80)
P = st.slider("Phosphorus", 10, 100, 40)

if st.button("Predict"):
    yield_pred = rainfall*0.02 + temperature*0.5 + N*0.03
    st.write("🌾 Yield:", round(yield_pred,2))
