import pandas as pd
import math

from langchain.tools import tool
from pydantic import ValidationError

from ai.tools import load_dataset
from backend.schemas import CampaignInput

from backend.predictor import (
    predict_conversion,
    predict_batch
)

# Validate and normalize prediction data

def validate_data(data):

    df = load_dataset()

    normalized = data.copy()

    categorical = [
        "Gender",
        "CampaignChannel",
        "CampaignType"
    ]

    for column in categorical:

        options = df[column].unique().tolist()

        matches = [
            option for option in options
            if str(option).lower()
            == str(normalized[column]).strip().lower()
        ]

        if not matches:

            return None, {
                "error": f"Invalid value for {column}",
                "allowed_values": options
            }

        normalized[column] = matches[0]


    for column, value in normalized.items():

        if isinstance(value, (int, float)):

            if not math.isfinite(value):

                return None, {
                    "error": f"Invalid number for {column}"
                }


    try:

        validated = CampaignInput(**normalized)

        return validated.model_dump(), None

    except ValidationError as error:

        return None, {
            "error": "Invalid customer information",

            "details": [
                {
                    "field": ".".join(
                        str(part)
                        for part in item["loc"]
                    ),
                    "message": item["msg"]
                }

                for item in error.errors()
            ]
        }


# Tool 4: Predict a new customer

@tool
def predict_new_customer(
    age: int | None = None,
    gender: str | None = None,
    income: float | None = None,
    campaign_channel: str | None = None,
    campaign_type: str | None = None,
    ad_spend: float | None = None,
    click_through_rate_pct: float | None = None,
    recorded_conversion_rate_pct: float | None = None,
    website_visits: int | None = None,
    pages_per_visit: float | None = None,
    time_on_site: float | None = None,
    social_shares: int | None = None,
    email_opens: int | None = None,
    email_clicks: int | None = None,
    previous_purchases: int | None = None,
    loyalty_points: int | None = None,
    use_typical_values: bool = False
) -> dict:
    """Predict conversion for a new customer described
    in natural language. Rate arguments use percentages,
    for example 15 for 15 percent. Use typical dataset
    values for missing information only when the user
    explicitly authorizes it.
    """

    df = load_dataset()

    data = {
        "Age": age,
        "Gender": gender,
        "Income": income,
        "CampaignChannel": campaign_channel,
        "CampaignType": campaign_type,
        "AdSpend": ad_spend,

        "ClickThroughRate": (
            click_through_rate_pct / 100
            if click_through_rate_pct is not None
            else None
        ),

        "ConversionRate": (
            recorded_conversion_rate_pct / 100
            if recorded_conversion_rate_pct is not None
            else None
        ),

        "WebsiteVisits": website_visits,
        "PagesPerVisit": pages_per_visit,
        "TimeOnSite": time_on_site,
        "SocialShares": social_shares,
        "EmailOpens": email_opens,
        "EmailClicks": email_clicks,
        "PreviousPurchases": previous_purchases,
        "LoyaltyPoints": loyalty_points
    }


    missing = [
        column

        for column, value in data.items()

        if value is None
    ]


    # Do not silently invent customer information

    if missing and not use_typical_values:

        return {
            "status": "missing_information",

            "missing_fields": missing,

            "message": (
                "Ask the user to supply the missing "
                "information or explicitly authorize "
                "typical dataset values."
            )
        }


    # Fill missing values using dataset statistics

    assumptions = {}

    for column in missing:

        if pd.api.types.is_numeric_dtype(
            df[column]
        ):

            value = df[column].median()

            if pd.api.types.is_integer_dtype(
                df[column]
            ):

                value = int(value)

            else:

                value = float(value)

        else:

            value = str(
                df[column].mode()[0]
            )


        data[column] = value

        assumptions[column] = value


    validated_data, error = validate_data(data)

    if error:

        return error


    result = predict_conversion(
        validated_data
    )


    return {
        "status": "success",

        "prediction": result,

        "assumptions": assumptions,

        "assumption_count": len(assumptions),

        "note": (
            "This is an estimated conversion prediction. "
            "If typical values were used, the result "
            "represents an illustrative customer scenario. "
            "The recorded ConversionRate feature has an "
            "unverified data definition."
        )
    }

@tool
def simulate_customer_campaign(
    customer_id: int,
    ad_spend: float | None = None,
    click_through_rate_pct: float | None = None,
    time_on_site: float | None = None
) -> dict:
    """Compare an existing customer's original
    conversion prediction with a modified scenario.
    The user may change advertising spend,
    click-through rate percentage or time on site.
    All unspecified features remain unchanged.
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


    baseline = customer.drop(columns=[
        "CustomerID",
        "AdvertisingPlatform",
        "AdvertisingTool",
        "Conversion"
    ]).iloc[0].to_dict()


    scenario = baseline.copy()

    changes = {}


    if ad_spend is not None:

        changes["AdSpend"] = {
            "original": baseline["AdSpend"],
            "modified": ad_spend
        }

        scenario["AdSpend"] = ad_spend


    if click_through_rate_pct is not None:

        changes["ClickThroughRate"] = {
            "original_pct": (
                baseline["ClickThroughRate"] * 100
            ),
            "modified_pct": click_through_rate_pct
        }

        scenario["ClickThroughRate"] = (
            click_through_rate_pct / 100
        )


    if time_on_site is not None:

        changes["TimeOnSite"] = {
            "original": baseline["TimeOnSite"],
            "modified": time_on_site
        }

        scenario["TimeOnSite"] = time_on_site


    if not changes:

        return {
            "error": (
                "Specify at least one campaign "
                "parameter to modify."
            )
        }


    validated_baseline, error = validate_data(
        baseline
    )

    if error:
        return error


    validated_scenario, error = validate_data(
        scenario
    )

    if error:
        return error


    predictions = predict_batch([
        validated_baseline,
        validated_scenario
    ])


    original = predictions[0][
        "conversion_percentage"
    ]

    modified = predictions[1][
        "conversion_percentage"
    ]


    difference = round(
        modified - original,
        2
    )


    return {
        "customer_id": customer_id,

        "baseline_probability_pct": original,

        "scenario_probability_pct": modified,

        "difference_percentage_points": difference,

        "changes": changes,

        "note": (
            "This is a model-based what-if estimate. "
            "It does not establish causation or "
            "guarantee actual conversion improvement."
        )
    }