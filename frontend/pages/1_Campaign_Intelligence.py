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
    "Campaign Analytics",
    "Compare marketing performance and "
    "explore your customer audience."
)


# Filters

with st.container(border=True):

    c1, c2, c3 = st.columns(3)


    all_channels = sorted(
        df["CampaignChannel"].unique()
    )

    all_campaigns = sorted(
        df["CampaignType"].unique()
    )

    all_genders = sorted(
        df["Gender"].unique()
    )


    channels = c1.multiselect(
        "Marketing Channel",
        options=all_channels,
        default=all_channels
    )


    campaigns = c2.multiselect(
        "Campaign Type",
        options=all_campaigns,
        default=all_campaigns
    )


    genders = c3.multiselect(
        "Gender",
        options=all_genders,
        default=all_genders
    )


filtered = df[
    df["CampaignChannel"].isin(channels)
    &
    df["CampaignType"].isin(campaigns)
    &
    df["Gender"].isin(genders)
]


if filtered.empty:

    st.warning(
        "No customers match the selected filters."
    )

    st.stop()


# KPI cards

c1, c2, c3, c4 = st.columns(4)


c1.metric(
    "Customers",
    f"{len(filtered):,}"
)

c2.metric(
    "Conversions",
    f"{filtered['Conversion'].sum():,}"
)

c3.metric(
    "Conversion Rate",
    f"{filtered['Conversion'].mean():.1%}"
)

c4.metric(
    "Average Click Rate",
    f"{filtered['ClickThroughRate'].mean():.1%}"
)


# Campaign summary

channel_summary = filtered.groupby(
    "CampaignChannel",
    as_index=False
).agg(
    Customers=("Conversion", "size"),
    Conversions=("Conversion", "sum"),
    ConversionRate=("Conversion", "mean"),
    AdSpend=("AdSpend", "sum")
)

channel_summary["ConversionRate"] *= 100


type_summary = filtered.groupby(
    "CampaignType",
    as_index=False
).agg(
    ConversionRate=("Conversion", "mean")
)

type_summary["ConversionRate"] *= 100


# Performance charts

c1, c2 = st.columns(2)


with c1:

    with st.container(border=True):

        st.subheader("Performance by Channel")

        fig = px.bar(
            channel_summary.sort_values(
                "ConversionRate",
                ascending=True
            ),
            x="ConversionRate",
            y="CampaignChannel",
            orientation="h",
            color="CampaignChannel",
            text_auto=".1f",
            color_discrete_sequence=CHART_COLORS
        )

        fig.update_xaxes(
            title=None,
            range=[0, 100],
            ticksuffix="%"
        )

        fig.update_yaxes(
            title=None
        )

        fig.update_layout(
            showlegend=False
        )

        display_chart(fig)


with c2:

    with st.container(border=True):

        st.subheader("Performance by Campaign")

        fig = px.bar(
            type_summary.sort_values(
                "ConversionRate",
                ascending=True
            ),
            x="ConversionRate",
            y="CampaignType",
            orientation="h",
            color="CampaignType",
            text_auto=".1f",
            color_discrete_sequence=[
                "#EF806F",
                "#5396D8",
                "#E8AE51",
                "#A395E5"
            ]
        )

        fig.update_xaxes(
            title=None,
            range=[0, 100],
            ticksuffix="%"
        )

        fig.update_yaxes(
            title=None
        )

        fig.update_layout(
            showlegend=False
        )

        display_chart(fig)


# Audience distribution

c1, c2 = st.columns(2)


with c1:

    with st.container(border=True):

        st.subheader("Customer Age Distribution")

        fig = px.histogram(
            filtered,
            x="Age",
            nbins=15,
            color_discrete_sequence=[
                "#5396D8"
            ]
        )

        fig.update_layout(
            xaxis_title="Age",
            yaxis_title="Customers"
        )

        display_chart(fig)


with c2:

    with st.container(border=True):

        st.subheader("Audience by Channel")

        fig = px.pie(
            filtered,
            names="CampaignChannel",
            hole=0.60,
            color_discrete_sequence=CHART_COLORS
        )

        display_chart(fig)


# Additional details

with st.expander(
    "Campaign Performance Details"
):

    display_data = channel_summary.rename(
        columns={
            "CampaignChannel": "Channel",

            "ConversionRate":
                "Conversion Rate (%)",

            "AdSpend":
                "Advertising Spend"
        }
    )

    st.dataframe(
        display_data.round(2),
        hide_index=True,
        use_container_width=True
    )


st.download_button(
    "Download Filtered Data",
    data=filtered.to_csv(index=False),
    file_name="campaigniq_filtered_data.csv",
    mime="text/csv"
)