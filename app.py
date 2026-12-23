
import streamlit as st
import pickle
import pandas as pd
from database import create_table, save_prediction, get_predictions

# Page configuration
st.set_page_config(
    page_title="AI Student Performance Predictor",
    page_icon="🎓",
    layout="wide"
)

# Load trained model
with open("model/student_model.pkl", "rb") as file:
    model = pickle.load(file)

# Initialize database table
create_table()

# Custom theme
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #10152b, #20204a, #30205c);
    color: white;
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 1rem;
    max-width: 1050px;
}

h1 {
    color: #ffffff;
    text-align: center;
    font-size: 36px !important;
}

.subtitle {
    text-align: center;
    color: #c6c8e8;
    font-size: 15px;
    margin-bottom: 20px;
}

.section {
    background: rgba(255,255,255,0.08);
    padding: 15px 22px;
    border: 1px solid rgba(255,255,255,0.15);
    border-radius: 15px;
    margin-bottom: 12px;
}

.stNumberInput label {
    color: #e2e4ff !important;
}

.stNumberInput input {
    background-color: #292c50 !important;
    color: white !important;
    border-radius: 8px;
}

.stButton button {
    background: linear-gradient(90deg, #8065ff, #b05cff);
    color: white;
    border: none;
    border-radius: 10px;
    height: 45px;
    font-weight: bold;
    width: 100%;
}

.result {
    background: linear-gradient(120deg, #34246b, #493080);
    border: 1px solid #987cff;
    border-radius: 15px;
    padding: 18px;
    text-align: center;
    margin-top: 15px;
}

.result h2 {
    color: #d8caff;
    font-size: 17px;
}

.score {
    color: #ffffff;
    font-size: 38px;
    font-weight: bold;
}

.footer {
    color: #aeb2d3;
    text-align: center;
    font-size: 12px;
    margin-top: 15px;
}
/* Download button styling */
.stDownloadButton button {
    background: linear-gradient(90deg, #8065ff, #b05cff) !important;
    color: #ffffff !important;
    border: 1px solid #a58aff !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
}

.stDownloadButton button p {
    color: #ffffff !important;
}

.stDownloadButton button:hover {
    background: #6848d8 !important;
    color: #ffffff !important;
    border: 1px solid #ffffff !important;
}
</style>
""", unsafe_allow_html=True)

# Heading
st.markdown("<h1>🎓 AI Student Performance Predictor</h1>",
            unsafe_allow_html=True)

st.markdown(
    '<div class="subtitle">Smart Academic Performance Analysis Using Machine Learning</div>',
    unsafe_allow_html=True
)

# Input section
st.markdown('<div class="section">', unsafe_allow_html=True)
st.subheader("📋 Student Information")

col1, col2 = st.columns(2)

with col1:
    hours = st.number_input(
        "📚 Study Hours per Week",
        min_value=0,
        max_value=100,
        value=20
    )

    attendance = st.number_input(
        "📅 Attendance (%)",
        min_value=0,
        max_value=100,
        value=85
    )

with col2:
    previous = st.number_input(
        "📝 Previous Examination Score",
        min_value=0,
        max_value=100,
        value=75
    )

    sleep = st.number_input(
        "🌙 Daily Sleep Hours",
        min_value=0,
        max_value=24,
        value=7
    )

st.markdown('</div>', unsafe_allow_html=True)


if st.button("✨ Predict Student Performance"):

    input_data = pd.DataFrame({
        "Hours_Studied": [hours],
        "Attendance": [attendance],
        "Previous_Scores": [previous],
        "Sleep_Hours": [sleep]
    })

    # Generate prediction
    prediction = model.predict(input_data)[0]

    # Determine performance category
    if prediction >= 80:
        category = "Excellent 🌟"
        message = "Outstanding predicted performance!"

    elif prediction >= 60:
        category = "Good 👍"
        message = "Good predicted academic performance!"

    else:
        category = "Needs Improvement 📚"
        message = "More academic support may be helpful."

    # Save prediction to database
    save_prediction(
        hours,
        attendance,
        previous,
        sleep,
        float(prediction),
        category
    )

    # Display result
    st.markdown(f"""
    <div class="result">
        <h2>🎯 Predicted Examination Score</h2>
        <div class="score">{prediction:.2f} / 100</div>
        <h2>Performance: {category}</h2>
        <p>{message}</p>
    </div>
    """, unsafe_allow_html=True)

# Footer
st.markdown("""
<div class="footer">
    AI Student Performance Predictor | Powered by Python, Scikit-learn & Streamlit
</div>
""", unsafe_allow_html=True)


# Prediction History
with st.expander("📊 View Prediction History"):

    history = get_predictions()

    if history:
        columns = [
            "ID",
            "Study Hours",
            "Attendance",
            "Previous Score",
            "Sleep Hours",
            "Predicted Score",
            "Performance",
            "Date"
        ]

        history_df = pd.DataFrame(history, columns=columns)

        st.dataframe(
            history_df,
            use_container_width=True,
            hide_index=True
        )

        csv = history_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="⬇️ Download Prediction History",
            data=csv,
            file_name="student_prediction_history.csv",
            mime="text/csv"
        )

    else:
        st.info("No prediction history available yet.")
