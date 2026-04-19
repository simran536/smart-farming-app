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
    if st.button("Predict"):
    yield_pred = rainfall*0.02 + temperature*0.5 + N*0.03 - pH*2

    if N < 50:
        fert = "High N"
    elif P < 30:
        fert = "High P"
    else:
        fert = "Balanced"

    price = 2000 + yield_pred*10 - arrival_volume*0.5 + diesel_price*5

    st.write("🌾 Yield:", round(yield_pred,2))
    st.write("🧪 Fertilizer:", fert)
    st.write("💰 Price:", round(price,2))
    st.title("🌾 Smart Farming AI")
st.subheader("AI Based Yield, Fertilizer & Price Prediction")
