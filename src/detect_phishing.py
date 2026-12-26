
import joblib

# Load trained model
model = joblib.load("models/phishing_model.pkl")

print("=" * 50)
print(" AI-BASED PHISHING EMAIL DETECTOR")
print("=" * 50)

email = input("\nEnter email text to analyze:\n")

# Predict email classification
prediction = model.predict([email])[0]

# Get prediction probabilities
probabilities = model.predict_proba([email])[0]

classes = model.classes_
confidence = probabilities[list(classes).index(prediction)] * 100

print("\n" + "=" * 50)
print(" ANALYSIS RESULT")
print("=" * 50)

print("Prediction:", prediction.upper())
print(f"Model confidence: {confidence:.2f}%")

if prediction == "phishing":
    print("\nWARNING: Potential phishing email detected!")
else:
    print("\nNo phishing classification detected.")

print("\nNote: This is an experimental model.")
print("Do not use this result alone to decide whether an email is safe.")
