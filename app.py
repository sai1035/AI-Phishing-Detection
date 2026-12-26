import streamlit as st
import joblib
from datetime import datetime
import pandas as pd

# Load trained model
model = joblib.load("models/phishing_model.pkl")

# Page configuration
st.set_page_config(
    page_title="AI Phishing Detector",
    page_icon="🛡️",
    layout="wide"
)

# Initialize session state
if "history" not in st.session_state:
    st.session_state.history = []

if "latest_result" not in st.session_state:
    st.session_state.latest_result = None

# Dashboard styling
st.markdown("""
<style>
.stApp {
    background-color: #101827;
    color: white;
}
h1, h2, h3 {
    color: #38bdf8;
}
div[data-testid="stMetric"] {
    background-color: #1e293b;
    padding: 18px;
    border-radius: 12px;
}
.stButton button {
    background-color: #0284c7;
    color: white;
    border-radius: 8px;
    width: 100%;
}
</style>
""", unsafe_allow_html=True)

# Header
st.title("🛡️ AI-Powered Phishing Email Detection")
st.caption("Machine Learning | Cybersecurity | Threat Analysis")
st.divider()

# Sidebar
with st.sidebar:
    st.header("System Information")
    st.success("Model Status: Loaded")
    st.write("Algorithm: Logistic Regression")
    st.write("Feature Extraction: TF-IDF")
    st.write("Dataset: 38 sample emails")
    st.write("Environment: Kali Linux")
    st.divider()
    st.caption("Experimental security research project.")

# Email input
st.subheader("📧 Email Analysis")

email = st.text_area(
    "Paste email content:",
    height=200,
    placeholder="Paste suspicious or normal email content here..."
)

if st.button("🔍 Analyze Email", width="stretch"):
    if not email.strip():
        st.warning("Please enter email content.")
    else:
        prediction = model.predict([email])[0].upper()
        probabilities = model.predict_proba([email])[0]
        confidence = max(probabilities) * 100

        if confidence >= 80:
            threat_level = "High"
        elif confidence >= 60:
            threat_level = "Medium"
        else:
            threat_level = "Low"

        result = {
            "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "prediction": prediction,
            "confidence": round(confidence, 2),
            "threat": threat_level
        }

        st.session_state.history.insert(0, result)
        st.session_state.latest_result = result

# Counters - calculated after analysis
st.divider()
st.subheader("📊 Detection Overview")

total = len(st.session_state.history)

phishing_count = sum(
    item["prediction"] == "PHISHING"
    for item in st.session_state.history
)

legitimate_count = sum(
    item["prediction"] == "LEGITIMATE"
    for item in st.session_state.history
)

col1, col2, col3 = st.columns(3)

col1.metric("Total Analyses", total)
col2.metric("Phishing Detected", phishing_count)
col3.metric("Legitimate Emails", legitimate_count)

# Latest analysis result
if st.session_state.latest_result:
    result = st.session_state.latest_result

    st.divider()
    st.subheader("🔎 Analysis Results")

    col1, col2, col3 = st.columns(3)

    col1.metric("Prediction", result["prediction"])
    col2.metric("Model Confidence", f'{result["confidence"]:.2f}%')
    col3.metric("Threat Indicator", result["threat"])

    if result["prediction"] == "PHISHING":
        st.error("🚨 Potential phishing email detected. Treat this message as suspicious.")
    else:
        st.success("✅ Classified as legitimate by the experimental model.")

    st.warning(
        "Model confidence is not a verified probability of safety. "
        "Do not rely on this experimental classifier alone."
    )

# Analysis history
st.divider()
st.subheader("📜 Analysis History")

if st.session_state.history:
    st.dataframe(
        st.session_state.history,
        width="stretch",
        hide_index=True
    )
else:
    st.info("No email analyses performed in this session yet.")

# CSV Report Export
st.divider()
st.subheader("📥 Export Analysis Report")

if st.session_state.history:
    report_df = pd.DataFrame(st.session_state.history)
    csv_data = report_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download CSV Report",
        data=csv_data,
        file_name="phishing_analysis_report.csv",
        mime="text/csv"
    )
else:
    st.info("Analyze an email before downloading a report.")# Footer
st.divider()
st.caption(
    "AI-Powered Phishing Email Detection | "
    "Cybersecurity Portfolio Project | Experimental Model"
)
