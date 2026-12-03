
import streamlit as st

import pandas as pd
import joblib

st.set_page_config(
    page_title="ML Insight",
    page_icon="📊",
    layout="centered"
)

# Load the trained machine learning model
@st.cache_resource
def load_model():
    return joblib.load("student_model.pkl")

model = load_model()

st.title("📊 ML Insight")

st.subheader("Student Performance Prediction System")

st.write(
    "Enter a student's academic information "
    "to estimate their final grade using Machine Learning."
)

st.divider()

st.header("Student Information")

st.caption("Enter the student's academic details below.")

col1, col2 = st.columns(2)

with col1:
    g1 = st.number_input(
        "First Period Grade (G1)",
        min_value=0,
        max_value=20,
        value=10
    )

    studytime = st.slider(
    "Weekly Study Time",
    min_value=1,
    max_value=4,
    value=2,
    help="1: Less than 2 hours, 2: 2–5 hours, 3: 5–10 hours, 4: More than 10 hours per week."
)

with col2:
    g2 = st.number_input(
        "Second Period Grade (G2)",
        min_value=0,
        max_value=20,
        value=10
    )

    absences = st.number_input(
        "Number of Absences",
        min_value=0,
        max_value=93,
        value=0
    )

#Prediction button
if st.button("Predict Final Grade"):

    input_data = pd.DataFrame({
        'G1': [g1],
        'G2': [g2],
        'studytime': [studytime],
        'absences': [absences]
    })

    prediction = model.predict(input_data)[0]

    st.divider()

    st.subheader("Prediction Result")

    st.metric(
        label="Estimated Final Grade",
        value=f"{prediction:.2f} / 20"
    )

    st.info(
        "This is a machine learning estimate, not a guaranteed final grade."
    )

    if prediction >= 15:
        st.success("The model estimates a strong academic performance.")

    elif prediction >= 10:
        st.info("The model estimates a moderate academic performance.")

    else:
        st.warning("The model estimates a lower academic performance.")
