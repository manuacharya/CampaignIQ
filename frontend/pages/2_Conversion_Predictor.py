import streamlit as st
import requests
import pandas as pd

from ui import load_dataset, page_header


API_URL = "http://127.0.0.1:8000/predict"

df = load_dataset()


page_header(
    "Customer Prediction",
    "Estimate how likely a customer is to convert."
)


def numeric_input(column, label):

    if pd.api.types.is_integer_dtype(df[column]):

        return st.number_input(
            label,
            min_value=0,
            value=int(df[column].median()),
            step=1
        )

    return st.number_input(
        label,
        min_value=0.0,
        value=float(df[column].median())
    )


def category_input(column, label):

    options = sorted(
        df[column].unique().tolist()
    )

    default = df[column].mode()[0]

    return st.selectbox(
        label,
        options,
        index=options.index(default)
    )


with st.form("customer_prediction"):

    # Customer demographics

    with st.expander(
        "Customer Profile",
        expanded=True
    ):

        c1, c2, c3 = st.columns(3)

        with c1:

            age = numeric_input("Age", "Age")

        with c2:

            gender = category_input(
                "Gender",
                "Gender"
            )

        with c3:

            income = numeric_input(
                "Income",
                "Income"
            )


    # Campaign details

    with st.expander(
        "Campaign Details",
        expanded=True
    ):

        c1, c2 = st.columns(2)

        with c1:

            channel = category_input(
                "CampaignChannel",
                "Marketing Channel"
            )

            campaign = category_input(
                "CampaignType",
                "Campaign Type"
            )

            spend = numeric_input(
                "AdSpend",
                "Advertising Spend"
            )

        with c2:

            ctr = st.number_input(
                "Click-through Rate (%)",
                min_value=0.0,
                max_value=100.0,
                value=round(
                    float(
                        df["ClickThroughRate"].median()
                    ) * 100,
                    2
                ),
                step=0.1
            )

            conversion_rate = st.number_input(
                "Recorded Conversion Rate (%)",
                min_value=0.0,
                max_value=100.0,
                value=round(
                    float(
                        df["ConversionRate"].median()
                    ) * 100,
                    2
                ),
                step=0.1,
                help=(
                    "Use a rate already known before "
                    "the outcome being predicted."
                )
            )


    # Engagement details

    with st.expander("Customer Engagement"):

        c1, c2, c3 = st.columns(3)

        with c1:

            visits = numeric_input(
                "WebsiteVisits",
                "Website Visits"
            )

            pages = numeric_input(
                "PagesPerVisit",
                "Pages per Visit"
            )

        with c2:

            time = numeric_input(
                "TimeOnSite",
                "Time on Website"
            )

            shares = numeric_input(
                "SocialShares",
                "Social Shares"
            )

        with c3:

            opens = numeric_input(
                "EmailOpens",
                "Email Opens"
            )

            clicks = numeric_input(
                "EmailClicks",
                "Email Clicks"
            )


    # Purchase history

    with st.expander("Purchase History"):

        c1, c2 = st.columns(2)

        with c1:

            purchases = numeric_input(
                "PreviousPurchases",
                "Previous Purchases"
            )

        with c2:

            loyalty = numeric_input(
                "LoyaltyPoints",
                "Loyalty Points"
            )


    st.caption(
        "All fields are pre-filled with typical "
        "values from the dataset. Adjust them "
        "to match your customer."
    )


    submitted = st.form_submit_button(
        "Predict Conversion",
        type="primary",
        use_container_width=True
    )


# Generate prediction

if submitted:

    payload = {
        "Age": age,
        "Gender": gender,
        "Income": income,
        "CampaignChannel": channel,
        "CampaignType": campaign,
        "AdSpend": spend,

        # Convert percentages back to fractions

        "ClickThroughRate": ctr / 100,

        "ConversionRate": conversion_rate / 100,

        "WebsiteVisits": visits,
        "PagesPerVisit": pages,
        "TimeOnSite": time,
        "SocialShares": shares,
        "EmailOpens": opens,
        "EmailClicks": clicks,
        "PreviousPurchases": purchases,
        "LoyaltyPoints": loyalty
    }


    try:

        with st.spinner(
            "Analyzing customer information..."
        ):

            response = requests.post(
                API_URL,
                json=payload,
                timeout=15
            )

            response.raise_for_status()

            result = response.json()


        # Prediction output

        with st.container(border=True):

            st.subheader("Prediction Result")

            c1, c2 = st.columns([1, 2])

            c1.metric(
                "Estimated Conversion Likelihood",
                f"{result['conversion_percentage']:.1f}%"
            )

            with c2:

                if result["prediction"] == 1:

                    st.success(
                        "This customer is likely to convert."
                    )

                else:

                    st.warning(
                        "This customer is unlikely to convert."
                    )

                st.caption(
                    "Estimate based on the supplied "
                    "customer and campaign information."
                )

            st.progress(
                result["conversion_probability"]
            )

            st.caption(
                "Predictions are estimates, "
                "not guaranteed outcomes."
            )


    except requests.RequestException as error:

        st.error(
            "We couldn't generate the prediction. "
            "Please try again."
        )

        with st.expander("Technical Details"):

            st.code(str(error))