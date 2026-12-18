import streamlit as st
import pandas as pd

from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = (
    BASE_DIR / "data" /
    "digital_marketing_campaign_dataset.csv"
)

PRIMARY = "#7353D1"
SUCCESS = "#7353D1"
TEXT = "#29243F"

CHART_COLORS = [
    "#7353D1",
    "#EF806F",
    "#5396D8",
    "#E8AE51",
    "#A395E5"
]

FEATURES = [
    "Age",
    "Gender",
    "Income",
    "CampaignChannel",
    "CampaignType",
    "AdSpend",
    "ClickThroughRate",
    "ConversionRate",
    "WebsiteVisits",
    "PagesPerVisit",
    "TimeOnSite",
    "SocialShares",
    "EmailOpens",
    "EmailClicks",
    "PreviousPurchases",
    "LoyaltyPoints"
]


@st.cache_data
def load_dataset():

    return pd.read_csv(DATA_PATH)


def apply_style():

    st.html("""
    <style>

    .block-container {
        max-width: 1350px;
        padding-top: 2rem;
        padding-bottom: 2rem;
    }

    h1 {
        font-size: 2rem !important;
        font-weight: 650 !important;
        letter-spacing: -0.045em;
    }

    h2 {
        font-size: 1.4rem !important;
        font-weight: 600 !important;
    }

    h3 {
        font-size: 1.1rem !important;
    }

    [data-testid="stSidebar"] {
        background-color: #24213F;
        border-right: 1px solid #393451;
    }

    [data-testid="stSidebar"] h2 {
        color: #F4F1FF;
        font-size: 1.6rem !important;
        letter-spacing: -0.05em;
    }

    [data-testid="stSidebar"]
    [data-testid="stPageLink"] {
        border-radius: 8px;
        margin-bottom: 4px;
    }

    [data-testid="stMetric"] {
        background-color: #FCFBFF;
        border: 1px solid #E6E2F0;
        border-radius: 12px;
        padding: 15px 18px;
    }

    [data-testid="stMetricValue"] {
        font-weight: 650;
        color: #40316D;
    }

    .stButton > button,
    .stDownloadButton > button,
    [data-testid="stFormSubmitButton"] button {
        border-radius: 9px;
        min-height: 42px;
        font-weight: 500;
    }

    [data-testid="stChatMessage"] {
        border-radius: 12px;
    }

    .assistant-heading {
        max-width: 760px;
        padding-top: 10px;
        padding-bottom: 8px;
    }

    .assistant-heading h1 {
        font-size: clamp(1.8rem, 3vw, 2.8rem) !important;
        font-weight: 650 !important;
        line-height: 1.15;
        letter-spacing: -0.055em;
        color: #29243F;
    }

    .assistant-heading p {
        font-size: 1rem;
        line-height: 1.6;
        color: #746C89;
    }

    .brief-strip {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        background: linear-gradient(
            110deg,
            #ECE6FA,
            #F5E8F1,
            #FCEDE5
        );
        border: 1px solid #E4DDEE;
        border-radius: 12px;
        padding: 20px;
        margin: 10px 0 20px;
        gap: 12px;
    }

    .brief-item {
        display: flex;
        flex-direction: column;
    }

    .brief-value {
        font-size: 1.8rem;
        font-weight: 650;
        letter-spacing: -0.05em;
        color: #5B419B;
    }

    .brief-label {
        font-size: 0.83rem;
        color: #746C89;
    }

    @media (max-width: 600px) {

        .brief-strip {
            padding: 12px;
            gap: 8px;
        }

        .brief-value {
            font-size: 1.2rem;
        }

        .brief-label {
            font-size: 0.72rem;
        }

    }

    </style>
    """)


def page_header(title, description=None):

    st.title(title)

    if description:

        st.caption(description)


def display_chart(fig, height=320):

    fig.update_layout(
        template="plotly_white",

        paper_bgcolor="rgba(0,0,0,0)",

        plot_bgcolor="rgba(0,0,0,0)",

        colorway=CHART_COLORS,

        font=dict(
            color="#746C89",
            size=12
        ),

        height=height,

        margin=dict(
            l=20,
            r=20,
            t=35,
            b=20
        ),

        legend=dict(
            orientation="h",
            y=1.1
        )
    )

    fig.update_xaxes(
        showgrid=False
    )

    fig.update_yaxes(
        gridcolor="#E6E2F0"
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        theme=None,
        config={"displayModeBar": False}
    )