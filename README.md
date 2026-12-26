# AI-Powered Phishing Email Detection

An experimental machine learning cybersecurity project using NLP to classify email text as potentially phishing or legitimate.

## Features
- Phishing email classification
- Legitimate email classification
- TF-IDF text extraction
- Logistic Regression model
- Streamlit dashboard
- Detection history
- CSV report download

## Technologies Used
- Python
- Pandas
- Scikit-learn
- Streamlit
- Joblib
- Kali Linux

## Installation
Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install pandas scikit-learn joblib streamlit
```

## Train the Model
```bash
python src/train_model.py
```

## Run the Command-Line Detector
```bash
python src/detect_phishing.py
```

## Launch the Dashboard
```bash
streamlit run app.py
```

## Dataset
The experimental dataset contains 38 sample emails: 19 phishing and 19 legitimate.

## Limitations
- Small curated dataset.
- Results may not generalize to real-world emails.
- Model confidence is not a verified probability of safety.

## Disclaimer
For educational and cybersecurity research purposes only.

## Author
Sai Reddy
