import joblib
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "models" / "final_model.pkl"

model = joblib.load(MODEL_PATH)


def predict_conversion(data: dict):

    df = pd.DataFrame([data])
    df = df[model.feature_names_in_]

    prediction = int(model.predict(df)[0])
    probability = float(model.predict_proba(df)[0][1])

    return {
        "prediction": prediction,
        "conversion_probability": round(probability, 4),
        "conversion_percentage": round(probability * 100, 2),
        "result": "Likely to Convert" if prediction == 1
                  else "Unlikely to Convert"
    }

def predict_batch(records: list[dict]):

    df = pd.DataFrame(records)

    df = df[model.feature_names_in_]

    predictions = model.predict(df)

    probabilities = model.predict_proba(df)[:, 1]

    results = []

    for prediction, probability in zip(
        predictions, probabilities
    ):

        results.append({
            "prediction": int(prediction),
            "conversion_probability": round(
                float(probability), 4
            ),
            "conversion_percentage": round(
                float(probability) * 100, 2
            ),
            "result": (
                "Likely to Convert"
                if prediction == 1
                else "Unlikely to Convert"
            )
        })

    return results