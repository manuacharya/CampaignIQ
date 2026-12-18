import json
import joblib
import numpy as np
import pandas as pd

from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.ensemble import GradientBoostingClassifier

from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    average_precision_score,
    confusion_matrix
)


BASE_DIR = Path(__file__).resolve().parents[1]

df = pd.read_csv(
    BASE_DIR / "data" /
    "digital_marketing_campaign_dataset.csv"
)

X = df.drop(columns=[
    "CustomerID",
    "AdvertisingPlatform",
    "AdvertisingTool",
    "Conversion"
])

y = df["Conversion"]


# Create train, validation and test sets

X_rest, X_test, y_rest, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=123,
    stratify=y
)

X_train, X_val, y_train, y_val = train_test_split(
    X_rest,
    y_rest,
    test_size=0.25,
    random_state=123,
    stratify=y_rest
)


print("Training:", X_train.shape)
print("Validation:", X_val.shape)
print("Testing:", X_test.shape)


# Model creation function

def create_pipeline(features):

    categorical = [
        col for col in [
            "Gender",
            "CampaignChannel",
            "CampaignType"
        ]
        if col in features
    ]

    numerical = [
        col for col in features
        if col not in categorical
    ]

    preprocessor = ColumnTransformer([
        ("num", StandardScaler(), numerical),
        (
            "cat",
            OneHotEncoder(handle_unknown="ignore"),
            categorical
        )
    ])

    return Pipeline([
        ("preprocessor", preprocessor),
        (
            "model",
            GradientBoostingClassifier(
                random_state=42
            )
        )
    ])


# Threshold optimization on validation data

def find_threshold(y_true, probabilities):

    results = []

    for threshold in np.arange(0.10, 0.96, 0.05):

        predictions = (
            probabilities >= threshold
        ).astype(int)

        score = balanced_accuracy_score(
            y_true,
            predictions
        )

        results.append({
            "threshold": round(float(threshold), 2),
            "balanced_accuracy": float(score)
        })

    results.sort(
        key=lambda row: (
            -row["balanced_accuracy"],
            abs(row["threshold"] - 0.5)
        )
    )

    return results[0]["threshold"]


# Evaluation function

def evaluate(name, probabilities, threshold):

    predictions = (
        probabilities >= threshold
    ).astype(int)

    tn, fp, fn, tp = confusion_matrix(
        y_test,
        predictions,
        labels=[0, 1]
    ).ravel()

    return {
        "Model": name,

        "Threshold": threshold,

        "Accuracy": accuracy_score(
            y_test, predictions
        ),

        "BalancedAccuracy": balanced_accuracy_score(
            y_test, predictions
        ),

        "Precision": precision_score(
            y_test, predictions, zero_division=0
        ),

        "ConversionRecall": recall_score(
            y_test, predictions, zero_division=0
        ),

        "NonConversionRecall": recall_score(
            y_test,
            predictions,
            pos_label=0,
            zero_division=0
        ),

        "F1": f1_score(
            y_test, predictions, zero_division=0
        ),

        "MacroF1": f1_score(
            y_test,
            predictions,
            average="macro",
            zero_division=0
        ),

        "AveragePrecision": average_precision_score(
            y_test, probabilities
        ),

        "TN": int(tn),
        "FP": int(fp),
        "FN": int(fn),
        "TP": int(tp)
    }


results = []


# Majority-class baseline

results.append(
    evaluate(
        "Majority Baseline",
        np.ones(len(y_test)),
        0.50
    )
)


# Train both model variants

configurations = {

    "Full Feature Model": list(X.columns),

    "Without ConversionRate": [
        col for col in X.columns
        if col != "ConversionRate"
    ]

}


for name, features in configurations.items():

    print(f"\nTraining: {name}")

    model = create_pipeline(features)

    model.fit(
        X_train[features],
        y_train
    )

    validation_probabilities = model.predict_proba(
        X_val[features]
    )[:, 1]

    threshold = find_threshold(
        y_val,
        validation_probabilities
    )

    test_probabilities = model.predict_proba(
        X_test[features]
    )[:, 1]

    results.append(
        evaluate(
            f"{name} - Default",
            test_probabilities,
            0.50
        )
    )

    results.append(
        evaluate(
            f"{name} - Tuned",
            test_probabilities,
            threshold
        )
    )

    print("Selected threshold:", threshold)

    # Save experimental model without overwriting
    # the current production model.

    if name == "Without ConversionRate":

        joblib.dump(
            model,
            BASE_DIR / "models" /
            "candidate_model.pkl"
        )

        metadata = {
            "threshold": threshold,
            "features": features,
            "random_state": 123,
            "status": "experimental"
        }

        with open(
            BASE_DIR / "models" /
            "candidate_metadata.json",
            "w"
        ) as file:

            json.dump(
                metadata,
                file,
                indent=4
            )


# Save evaluation results

report = pd.DataFrame(results)

report.to_csv(
    BASE_DIR / "reports" /
    "model_evaluation.csv",
    index=False
)

print("\nMODEL EVALUATION")

print(
    report.round(4).to_string(index=False)
)

print("\nEvaluation complete.")

print(
    "Original final_model.pkl has not been modified."
)