import pandas as pd
import requests

df = pd.read_csv("data/digital_marketing_campaign_dataset.csv")

data = df.drop(columns=[
    "CustomerID",
    "AdvertisingPlatform",
    "AdvertisingTool",
    "Conversion"
]).iloc[0].to_dict()

response = requests.post(
    "http://127.0.0.1:8000/predict",
    json=data,
    timeout=10
)

print("Status Code:", response.status_code)
print("Response:", response.json())
print("Actual Conversion:", df["Conversion"].iloc[0])