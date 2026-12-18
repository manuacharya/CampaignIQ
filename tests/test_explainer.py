import pandas as pd

from backend.explainer import explain_customer


df = pd.read_csv(
    "data/digital_marketing_campaign_dataset.csv"
)

customer_id = int(
    df["CustomerID"].iloc[0]
)

result = explain_customer(customer_id)

print("Customer:", result["customer_id"])

print(
    "Conversion Probability:",
    result["conversion_probability"]
)

print("\nTOP FEATURE CONTRIBUTIONS")

contributions = pd.DataFrame(
    result["contributions"]
)

print(
    contributions.head(10).to_string(index=False)
)