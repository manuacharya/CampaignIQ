import streamlit as st
import pandas as pd
import requests
import plotly.express as px

from ui import (
    BASE_DIR,
    PRIMARY,
    load_dataset,
    page_header,
    display_chart
)


API_URL = "http://127.0.0.1:8000"


page_header(
    "Model Intelligence",
    "Understand prediction performance and "
    "the factors influencing conversion."
)


tab1, tab2, tab3 = st.tabs([
    "Model Performance",
    "Prediction Explanation",
    "Customer Scores"
])


# Tab 1: Model performance

with tab1:

    report_path = (
        BASE_DIR / "reports" /
        "model_evaluation.csv"
    )


    if report_path.exists():

        report = pd.read_csv(
            report_path
        )


        metric_names = {

            "Accuracy": "Accuracy",

            "BalancedAccuracy":
                "Balanced Accuracy",

            "Precision": "Precision",

            "ConversionRecall":
                "Conversion Detection Rate",

            "NonConversionRecall":
                "Non-conversion Detection Rate",

            "F1": "F1 Score",

            "MacroF1": "Macro F1 Score",

            "AveragePrecision":
                "Average Precision"
        }


        selected_metric = st.selectbox(

            "Compare Models By",

            options=list(
                metric_names.keys()
            ),

            index=1,

            format_func=lambda value:
                metric_names[value]
        )


        with st.container(border=True):

            fig = px.bar(
                report.sort_values(
                    selected_metric
                ),
                x=selected_metric,
                y="Model",
                orientation="h",
                color_discrete_sequence=[
                    PRIMARY
                ],
                text_auto=".3f"
            )

            fig.update_xaxes(
                range=[0, 1],
                title=metric_names[selected_metric]
            )

            fig.update_yaxes(
                title=None
            )

            display_chart(
                fig,
                height=380
            )


        with st.expander(
            "Detailed Model Evaluation"
        ):

            st.dataframe(
                report.round(4),
                hide_index=True,
                use_container_width=True
            )


        st.caption(
            "These results compare experimental models. "
            "The application continues to use its "
            "original saved prediction model."
        )


    else:

        st.warning(
            "The model evaluation report "
            "is not available."
        )


# Tab 2: Prediction explanation

with tab2:

    st.subheader(
        "What Influenced This Prediction?"
    )


    df = load_dataset()


    customer_id = st.selectbox(
        "Select Customer ID",
        df["CustomerID"].astype(int).tolist()
    )


    if st.button(
        "Explain Prediction",
        type="primary"
    ):

        try:

            with st.spinner(
                "Reviewing prediction factors..."
            ):

                response = requests.get(
                    f"{API_URL}/explain/{customer_id}",
                    timeout=60
                )

                response.raise_for_status()

                result = response.json()


            st.metric(
                "Estimated Conversion Likelihood",
                f"{result['conversion_probability']:.2%}"
            )


            contributions = pd.DataFrame(
                result["contributions"]
            )


            contributions["Feature"] = (
                contributions["Feature"]
                .str.replace(
                    "num__",
                    "",
                    regex=False
                )
                .str.replace(
                    "cat__",
                    "",
                    regex=False
                )
            )


            contributions["Influence"] = (
                contributions["SHAP"].apply(
                    lambda value:
                    "Raises score"
                    if value >= 0
                    else "Lowers score"
                )
            )


            with st.container(border=True):

                fig = px.bar(
                    contributions.head(12),
                    x="SHAP",
                    y="Feature",
                    orientation="h",
                    color="Influence",
                    color_discrete_map={
                        "Raises score": "#7353D1",
                        "Lowers score": "#EF806F"
                    }
                )

                fig.update_yaxes(
                    autorange="reversed",
                    title=None
                )

                fig.update_xaxes(
                    title="Contribution to model score"
                )

                fig.add_vline(
                    x=0,
                    line_dash="dash"
                )

                display_chart(
                    fig,
                    height=400
                )


            with st.expander(
                "Detailed Explanation"
            ):

                st.dataframe(
                    contributions.round(4),
                    hide_index=True,
                    use_container_width=True
                )


            st.caption(
                "These factors explain changes in the "
                "model's raw score, not percentage-point "
                "changes in conversion probability. "
                "They do not establish causation."
            )


        except requests.RequestException as error:

            st.error(
                "The prediction explanation "
                "could not be generated."
            )

            with st.expander(
                "Technical Details"
            ):

                st.code(str(error))


# Tab 3: Customer scores

with tab3:

    export_path = (
        BASE_DIR / "reports" /
        "campaigniq_powerbi_data.csv"
    )


    if export_path.exists():

        scored_data = pd.read_csv(
            export_path
        )


        c1, c2, c3 = st.columns(3)


        c1.metric(
            "Scored Customers",
            f"{len(scored_data):,}"
        )


        c2.metric(
            "Predicted Conversions",
            f"{int(scored_data['PredictedConversion'].sum()):,}"
        )


        c3.metric(
            "Average Conversion Score",
            f"{scored_data['PredictedProbability'].mean():.1%}"
        )


        bands = sorted(
            scored_data["ScoreBand"].unique()
        )


        selected_bands = st.multiselect(
            "Filter Customers by Likelihood",
            options=bands,
            default=bands
        )


        filtered = scored_data[
            scored_data["ScoreBand"].isin(
                selected_bands
            )
        ]


        if filtered.empty:

            st.info(
                "Select at least one likelihood group."
            )


        else:

            with st.container(border=True):

                fig = px.histogram(
                    filtered,
                    x="PredictedProbability",
                    color="ScoreBand",
                    nbins=30,
                    color_discrete_map={
                        "High Probability":
                            "#7353D1",

                        "Medium Probability":
                            "#E8AE51",

                        "Low Probability":
                            "#EF806F"
                    }
                )

                fig.update_xaxes(
                    title="Estimated Conversion Likelihood",
                    tickformat=".0%"
                )

                fig.update_yaxes(
                    title="Customers"
                )

                display_chart(fig)


            display_data = filtered[[
                "CustomerID",
                "CampaignChannel",
                "CampaignType",
                "PredictedProbability",
                "ScoreBand",
                "ConversionRank"
            ]].copy()


            display_data[
                "PredictedProbability"
            ] = (
                display_data[
                    "PredictedProbability"
                ] * 100
            ).round(2)


            display_data = display_data.rename(
                columns={
                    "CustomerID":
                        "Customer",

                    "CampaignChannel":
                        "Channel",

                    "CampaignType":
                        "Campaign",

                    "PredictedProbability":
                        "Likelihood (%)",

                    "ScoreBand":
                        "Category",

                    "ConversionRank":
                        "Rank"
                }
            )


            st.dataframe(
                display_data,
                hide_index=True,
                use_container_width=True
            )


            st.download_button(
                "Download Customer Scores",
                data=filtered.to_csv(
                    index=False
                ),
                file_name="campaigniq_customer_scores.csv",
                mime="text/csv"
            )


            st.caption(
                "These scores include original training "
                "records and are not independent "
                "validation results."
            )


    else:

        st.warning(
            "Customer score data is not available."
        )