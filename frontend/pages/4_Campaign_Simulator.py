import streamlit as st
import pandas as pd
import requests
import json
import plotly.express as px

from ui import (
    load_dataset,
    page_header,
    display_chart,
    FEATURES
)


API_URL = "http://127.0.0.1:8000/predict-batch"

df = load_dataset()


page_header(
    "Campaign Simulator",
    "Explore how changes to campaign parameters "
    "affect estimated conversion likelihood."
)


# Customer selection

customer_id = st.selectbox(
    "Select Customer",
    df["CustomerID"].astype(int).tolist()
)


customer = df[
    df["CustomerID"] == customer_id
].iloc[:1]


features = customer[FEATURES]

baseline = json.loads(
    features.to_json(orient="records")
)[0]


with st.expander("View Customer Details"):

    st.dataframe(
        features,
        hide_index=True,
        use_container_width=True
    )


# Scenario controls

with st.container(border=True):

    st.subheader("Campaign Parameters")


    with st.form(
        f"scenario_{customer_id}"
    ):

        c1, c2, c3 = st.columns(3)


        ad_spend = c1.number_input(
            "Advertising Spend",
            min_value=0.0,
            value=float(
                baseline["AdSpend"]
            ),
            step=100.0
        )


        time_on_site = c2.number_input(
            "Time on Website",
            min_value=0.0,
            value=float(
                baseline["TimeOnSite"]
            ),
            step=0.5
        )


        ctr = c3.number_input(
            "Click-through Rate (%)",
            min_value=0.0,
            max_value=100.0,
            value=float(
                baseline["ClickThroughRate"] * 100
            ),
            step=0.1,
            format="%.2f"
        )


        submitted = st.form_submit_button(
            "Compare Campaigns",
            type="primary",
            use_container_width=True
        )


# Generate scenario

if submitted:

    scenario = baseline.copy()

    scenario["AdSpend"] = ad_spend

    scenario["TimeOnSite"] = time_on_site

    scenario["ClickThroughRate"] = ctr / 100


    payload = {
        "records": [
            baseline,
            scenario
        ]
    }


    try:

        with st.spinner(
            "Comparing campaign scenarios..."
        ):

            response = requests.post(
                API_URL,
                json=payload,
                timeout=30
            )

            response.raise_for_status()

            results = response.json()["predictions"]


        original = results[0][
            "conversion_percentage"
        ]

        modified = results[1][
            "conversion_percentage"
        ]

        difference = modified - original


        st.subheader("Campaign Comparison")


        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Original Likelihood",
            f"{original:.2f}%"
        )

        c2.metric(
            "Modified Likelihood",
            f"{modified:.2f}%"
        )

        c3.metric(
            "Difference",
            f"{difference:+.2f} pp"
        )


        comparison = pd.DataFrame({

            "Campaign": [
                "Original",
                "Modified"
            ],

            "Likelihood": [
                original,
                modified
            ]
        })


        with st.container(border=True):

            fig = px.bar(
                comparison,
                x="Campaign",
                y="Likelihood",
                color="Campaign",
                text_auto=".2f",
                color_discrete_map={
                    "Original": "#A395E5",
                    "Modified": "#EF806F"
                }
            )

            fig.update_yaxes(
                range=[0, 100],
                ticksuffix="%",
                title=None
            )

            fig.update_xaxes(
                title=None
            )

            fig.update_layout(
                showlegend=False
            )

            display_chart(fig)


        with st.expander(
            "View Parameter Comparison"
        ):

            parameters = pd.DataFrame({

                "Parameter": [
                    "Advertising Spend",
                    "Time on Website",
                    "Click-through Rate (%)"
                ],

                "Original": [
                    baseline["AdSpend"],
                    baseline["TimeOnSite"],
                    baseline["ClickThroughRate"] * 100
                ],

                "Modified": [
                    ad_spend,
                    time_on_site,
                    ctr
                ]

            })

            st.dataframe(
                parameters.round(2),
                hide_index=True,
                use_container_width=True
            )


        st.caption(
            "These estimates show how the model responds "
            "to changes in customer information. "
            "They do not guarantee real-world improvements."
        )


    except requests.RequestException as error:

        st.error(
            "We couldn't compare the campaign scenarios. "
            "Please try again."
        )

        with st.expander("Technical Details"):

            st.code(str(error))