import shap
import numpy as np
import pandas as pd

from pathlib import Path
from functools import lru_cache

from backend.predictor import model


BASE_DIR = Path(__file__).resolve().parents[1]


@lru_cache(maxsize=1)
def load_data():

    return pd.read_csv(
        BASE_DIR / "data" /
        "digital_marketing_campaign_dataset.csv"
    )


@lru_cache(maxsize=1)
def get_explainer():

    classifier = model.named_steps["model"]

    return shap.TreeExplainer(
        classifier,
        model_output="raw",
        feature_perturbation="tree_path_dependent"
    )


def explain_customer(customer_id: int):

    df = load_data()

    customer = df[
        df["CustomerID"] == customer_id
    ]

    if customer.empty:
        return None

    # Prepare original model features

    features = customer[
        model.feature_names_in_
    ].iloc[:1]

    # Separate preprocessing and classifier

    preprocessor = model.named_steps[
        "preprocessor"
    ]

    transformed = preprocessor.transform(features)

    if hasattr(transformed, "toarray"):

        transformed = transformed.toarray()

    feature_names = (
        preprocessor.get_feature_names_out()
    )

    # Generate SHAP explanation

    explainer = get_explainer()

    explanation = explainer(transformed)

    shap_values = np.asarray(
        explanation.values
    )[0]

    base_value = float(
        np.asarray(
            explanation.base_values
        ).reshape(-1)[0]
    )

    raw_prediction = float(
        model.decision_function(features)[0]
    )

    # Verify SHAP additivity

    reconstructed = (
        base_value + float(shap_values.sum())
    )

    if not np.isclose(
        raw_prediction,
        reconstructed,
        atol=0.0001
    ):

        raise RuntimeError(
            "SHAP explanation verification failed."
        )

    # Get conversion probability

    probability = float(
        model.predict_proba(features)[0][1]
    )

    contributions = pd.DataFrame({
        "Feature": feature_names,
        "SHAP": shap_values
    })

    contributions["Magnitude"] = (
        contributions["SHAP"].abs()
    )

    contributions = contributions.sort_values(
        "Magnitude",
        ascending=False
    )

    return {
        "customer_id": customer_id,

        "conversion_probability": round(
            probability, 4
        ),

        "base_value": base_value,

        "raw_prediction": raw_prediction,

        "contributions": (
            contributions.drop(
                columns=["Magnitude"]
            ).to_dict(orient="records")
        )
    }