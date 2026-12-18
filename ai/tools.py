import pandas as pd

from pathlib import Path
from functools import lru_cache
from typing import Literal

from langchain.tools import tool

from backend.predictor import predict_conversion


BASE_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = (
    BASE_DIR / "data" /
    "digital_marketing_campaign_dataset.csv"
)


@lru_cache(maxsize=1)
def load_dataset():

    return pd.read_csv(DATA_PATH)


# Tool 1

@tool
def get_dataset_overview() -> dict:
    """Return overall marketing dataset statistics
    including customer count, conversions, conversion
    rate, advertising spend and average click-through rate.
    """

    df = load_dataset()

    total_customers = len(df)

    conversions = int(df["Conversion"].sum())

    return {
        "total_customers": total_customers,

        "total_conversions": conversions,

        "non_conversions": (
            total_customers - conversions
        ),

        "conversion_rate_pct": round(
            float(df["Conversion"].mean()) * 100,
            2
        ),

        "total_ad_spend": round(
            float(df["AdSpend"].sum()),
            2
        ),

        "average_ad_spend": round(
            float(df["AdSpend"].mean()),
            2
        ),

        "average_ctr_pct": round(
            float(df["ClickThroughRate"].mean())
            * 100,
            2
        )
    }


# Tool 2

@tool
def get_campaign_performance(
    group_by: Literal[
        "CampaignChannel",
        "CampaignType",
        "Gender"
    ]
) -> dict:
    """Compare marketing performance by campaign
    channel, campaign type or customer gender.
    Returns customer counts, conversions, conversion
    rates and advertising spend for each group.
    """

    df = load_dataset()

    performance = df.groupby(
        group_by,
        as_index=False
    ).agg(
        Customers=("Conversion", "size"),
        Conversions=("Conversion", "sum"),
        ConversionRate=("Conversion", "mean"),
        TotalAdSpend=("AdSpend", "sum"),
        AverageCTR=("ClickThroughRate", "mean")
    )

    performance["ConversionRate"] *= 100

    performance["AverageCTR"] *= 100

    performance = performance.sort_values(
        "ConversionRate",
        ascending=False
    )

    return {
        "grouped_by": group_by,

        "rate_units": "percent",

        "results": performance.round(2).to_dict(
            orient="records"
        )
    }


# Tool 3

@tool
def predict_customer_conversion(
    customer_id: int
) -> dict:
    """Predict conversion probability for an existing
    customer in the dataset using their CustomerID and
    the trained machine learning pipeline.
    """

    df = load_dataset()

    customer = df[
        df["CustomerID"] == customer_id
    ]

    if customer.empty:

        return {
            "error": "Customer ID not found",
            "customer_id": customer_id
        }

    features = customer.drop(columns=[
        "CustomerID",
        "AdvertisingPlatform",
        "AdvertisingTool",
        "Conversion"
    ])

    data = features.iloc[0].to_dict()

    result = predict_conversion(data)

    return {
        "customer_id": customer_id,
        **result
    }