import streamlit as st
import pickle
import pandas as pd


model = pickle.load(open("insucarnc.pkl", "rb"))


st.set_page_config(
    page_title="Insurance Predictor",
    page_icon="🏥",
    layout="centered"
)


st.markdown("""
    <style>
    .main {
        background-color: #f5f7ff;
    }
    h1 {
        color: #2c3e50;
        text-align: center;
    }
    </style>
""", unsafe_allow_html=True)

st.title("🏥 Insurance Charges Prediction App")

st.write("Fill the form below and get your estimated insurance cost.")


with st.form("insurance_form"):

    age = st.slider("Age", 18, 100, 25)

    sex = st.selectbox("Gender", ["male", "female"])

    bmi = st.number_input("BMI", 10.0, 60.0, 25.0)

    children = st.slider("Number of Children", 0, 10, 0)

    smoker = st.selectbox("Smoker", ["yes", "no"])

    region = st.selectbox(
        "Region",
        ["northeast", "northwest", "southeast", "southwest"]
    )

    submitted = st.form_submit_button("💰 Predict Charges")


if submitted:

    input_data = pd.DataFrame({
        "age": [age],
        "sex": [sex],
        "bmi": [bmi],
        "children": [children],
        "smoker": [smoker],
        "region": [region]
    })

    prediction = model.predict(input_data)[0]

    st.success(f"💰 Estimated Insurance Charges: ${prediction:,.2f}")

    st.balloons()