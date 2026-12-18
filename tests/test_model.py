import joblib
import pandas as pd

model = joblib.load("final_model.pkl")
df = pd.read_csv("digital_marketing_campaign_dataset.csv")

# Select the features expected by the model
X = df[model.feature_names_in_].head(5)

# Generate predictions
predictions = model.predict(X)
probabilities = model.predict_proba(X)[:, 1]

results = pd.DataFrame({
    "Actual": df["Conversion"].head(5),
    "Predicted": predictions,
    "Probability": probabilities.round(4)
})

print(results)