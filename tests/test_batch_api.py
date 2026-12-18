import pandas as pd
import requests
import json

df = pd.read_csv(
    "data/digital_marketing_campaign_dataset.csv"
)

features = df.drop(columns=[
    "CustomerID",
    "AdvertisingPlatform",
    "AdvertisingTool",
    "Conversion"
])

sample = features.head(5)

records = json.loads(
    sample.to_json(orient="records")
)

response = requests.post(
    "http://127.0.0.1:8000/predict-batch",
    json={"records": records},
    timeout=30
)

print("Status Code:", response.status_code)

response.raise_for_status()

result = response.json()

print("Total Predictions:", result["count"])

results = pd.DataFrame(result["predictions"])

print(results)