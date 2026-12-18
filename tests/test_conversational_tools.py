from ai.prediction_tools import (
    predict_new_customer,
    simulate_customer_campaign
)

from ai.tools import load_dataset


print("\nTEST 1: Missing information")

result = predict_new_customer.invoke({
    "age": 35,
    "campaign_channel": "Email",
    "website_visits": 12
})

print(result)


print("\nTEST 2: Prediction using typical values")

result = predict_new_customer.invoke({
    "age": 35,
    "campaign_channel": "Email",
    "website_visits": 12,
    "use_typical_values": True
})

print(result)


print("\nTEST 3: Campaign simulation")

df = load_dataset()

customer_id = int(
    df["CustomerID"].iloc[0]
)

result = simulate_customer_campaign.invoke({
    "customer_id": customer_id,
    "ad_spend": 7000,
    "click_through_rate_pct": 20
})

print(result)


print("\nTEST 4: Invalid input")

result = predict_new_customer.invoke({
    "click_through_rate_pct": 150,
    "use_typical_values": True
})

print(result)