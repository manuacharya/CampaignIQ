import streamlit as st
import plotly.express as px

from ui import (
    load_dataset,
    page_header,
    display_chart,
    CHART_COLORS
)


df = load_dataset()


page_header(
    "Marketing Overview",
    "A snapshot of your audience and "
    "campaign performance."
)


# KPI section

c1, c2, c3, c4 = st.columns(4)


c1.metric(
    "Total Customers",
    f"{len(df):,}"
)

c2.metric(
    "Conversions",
    f"{df['Conversion'].sum():,}"
)

c3.metric(
    "Conversion Rate",
    f"{df['Conversion'].mean():.1%}"
)

c4.metric(
    "Average Ad Spend",
    f"{df['AdSpend'].mean():,.0f}"
)


# Campaign performance

channel = df.groupby(
    "CampaignChannel",
    as_index=False
).agg(
    Customers=("Conversion", "size"),
    Rate=("Conversion", "mean")
)

channel["Rate"] *= 100


left, right = st.columns([1.4, 1])


with left:

    with st.container(border=True):

        st.subheader("Marketing Channel Performance")

        fig = px.bar(
            channel.sort_values(
                "Rate",
                ascending=True
            ),
            x="Rate",
            y="CampaignChannel",
            color="CampaignChannel",
            orientation="h",
            text_auto=".1f",
            color_discrete_sequence=CHART_COLORS
        )

        fig.update_xaxes(
            range=[0, 100],
            ticksuffix="%",
            title=None
        )

        fig.update_yaxes(
            title=None
        )

        fig.update_layout(
            showlegend=False
        )

        display_chart(
            fig,
            height=280
        )


with right:

    with st.container(border=True):

        st.subheader("Conversion Breakdown")

        outcomes = df["Conversion"].map({
            1: "Converted",
            0: "Not Converted"
        }).value_counts().reset_index()

        outcomes.columns = [
            "Outcome",
            "Customers"
        ]

        fig = px.pie(
            outcomes,
            names="Outcome",
            values="Customers",
            color="Outcome",
            hole=0.65,
            color_discrete_map={
                "Converted": "#7353D1",
                "Not Converted": "#EF806F"
            }
        )

        fig.update_traces(
            textposition="inside",
            textinfo="percent"
        )

        display_chart(
            fig,
            height=280
        )


# Shortcuts

st.subheader("Explore CampaignIQ")

c1, c2, c3 = st.columns(3)


with c1:

    with st.container(border=True):

        st.markdown("**Ask the AI Assistant**")

        st.caption(
            "Explore your marketing data "
            "through conversation."
        )

        st.page_link(
            "pages/5_AI_Assistant.py",
            label="Start Conversation",
            icon=":material/auto_awesome:"
        )


with c2:

    with st.container(border=True):

        st.markdown("**Predict a Customer**")

        st.caption(
            "Estimate the likelihood "
            "of customer conversion."
        )

        st.page_link(
            "pages/2_Conversion_Predictor.py",
            label="Create Prediction",
            icon=":material/target:"
        )


with c3:

    with st.container(border=True):

        st.markdown("**Explore Campaigns**")

        st.caption(
            "Compare marketing performance "
            "and customer engagement."
        )

        st.page_link(
            "pages/1_Campaign_Intelligence.py",
            label="Open Analytics",
            icon=":material/monitoring:"
        )