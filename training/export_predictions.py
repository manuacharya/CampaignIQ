import joblib
import numpy as np
import pandas as pd

from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[1]


df = pd.read_csv(
    BASE_DIR / "data" /
    "digital_marketing_campaign_dataset.csv"
)


model = joblib.load(
    BASE_DIR / "models" /
    "final_model.pkl"
)


X = df[model.feature_names_in_]


probabilities = model.predict_proba(X)[:, 1]

predictions = model.predict(X)


output = df.copy()

output["PredictedConversion"] = predictions

output["PredictedProbability"] = probabilities

output["ProbabilityPercentage"] = (
    probabilities * 100
).round(2)


# Customer score bands

output["ScoreBand"] = np.select(

    [
        probabilities >= 0.80,
        probabilities >= 0.50
    ],

    [
        "High Probability",
        "Medium Probability"
    ],

    default="Low Probability"
)


# Rank customers by predicted probability

output["ConversionRank"] = (
    output["PredictedProbability"]
    .rank(
        method="first",
        ascending=False
    )
    .astype(int)
)


output = output.sort_values(
    "ConversionRank"
)


EXPORT_PATH = (
    BASE_DIR / "reports" /
    "campaigniq_powerbi_data.csv"
)


output.to_csv(
    EXPORT_PATH,
    index=False
)


print("Export completed.")

print("Records:", len(output))

print("Saved to:", EXPORT_PATH)


print("\nSCORE BAND DISTRIBUTION")

print(
    output["ScoreBand"].value_counts()
)


print("\nTOP 10 SCORED CUSTOMERS")

print(
    output[[
        "CustomerID",
        "PredictedProbability",
        "ScoreBand",
        "ConversionRank"
    ]].head(10)
)