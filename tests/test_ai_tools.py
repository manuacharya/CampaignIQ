from ai.tools import (
    load_dataset,
    get_dataset_overview,
    get_campaign_performance,
    predict_customer_conversion
)


print("\nDATASET OVERVIEW")

print(
    get_dataset_overview.invoke({})
)


print("\nCAMPAIGN PERFORMANCE")

print(
    get_campaign_performance.invoke({
        "group_by": "CampaignChannel"
    })
)


df = load_dataset()

customer_id = int(df["CustomerID"].iloc[0])


print("\nCUSTOMER PREDICTION")

print(
    predict_customer_conversion.invoke({
        "customer_id": customer_id
    })
)