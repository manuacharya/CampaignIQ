import streamlit as st

from ui import apply_style


st.set_page_config(
    page_title="CampaignIQ",
    page_icon=":material/monitoring:",
    layout="wide",
    initial_sidebar_state="expanded"
)

apply_style()


# CampaignIQ visual identity

st.html("""
<style>

    .block-container {
        max-width: 1280px;
        padding-top: 2.4rem;
        padding-bottom: 2rem;
    }

    /* SIDEBAR */

    [data-testid="stSidebar"] {
        background: #211A34;
        border-right: 1px solid #352B4A;
    }

    .ci-brand {
        display: flex;
        align-items: center;
        gap: 12px;
        margin: 8px 0 24px;
    }

    .ci-brand-mark {
        width: 40px;
        height: 40px;
        min-width: 40px;
        border-radius: 12px;
        background: linear-gradient(
            145deg,
            #A78BFA,
            #7353D1
        );
        display: flex;
        align-items: flex-end;
        justify-content: center;
        gap: 3px;
        padding: 10px;
        box-shadow: 0 4px 16px #7353D144;
    }

    .ci-brand-mark span {
        width: 5px;
        border-radius: 5px;
        background: white;
    }

    .ci-brand-mark span:nth-child(1) {
        height: 9px;
        opacity: 0.6;
    }

    .ci-brand-mark span:nth-child(2) {
        height: 15px;
        opacity: 0.8;
    }

    .ci-brand-mark span:nth-child(3) {
        height: 21px;
    }

    .ci-brand-name {
        color: #FFFFFF;
        font-size: 21px;
        font-weight: 700;
        letter-spacing: -0.9px;
        line-height: 1.2;
        white-space: nowrap;
    }

    .ci-brand-name strong {
        color: #BCA8FF;
    }

    .ci-brand-description {
        color: #B8AEC9;
        font-size: 11px;
        margin-top: 3px;
    }

    [data-testid="stSidebar"]
    [data-testid="stPageLink"] {
        margin-bottom: 2px;
    }

    [data-testid="stSidebar"]
    [data-testid="stPageLink"] a {
        border-radius: 8px;
        padding: 9px 11px;
        transition: background-color 0.16s ease;
    }

    [data-testid="stSidebar"]
    [data-testid="stPageLink"] a:hover {
        background-color: #39304E;
    }


    /* AI ASSISTANT HERO */

    .ci-hero {
        position: relative;
        overflow: hidden;
        isolation: isolate;
        background: linear-gradient(
            115deg,
            #271D40 0%,
            #3C285C 65%,
            #594080 100%
        );
        border: 1px solid #51406E;
        border-radius: 18px;
        padding: 26px 30px;
        min-height: 150px;
    }

    .ci-hero::before {
        content: "";
        position: absolute;
        z-index: -1;
        width: 260px;
        height: 260px;
        border: 1px solid #FFFFFF20;
        border-radius: 50%;
        right: -45px;
        top: -100px;
    }

    .ci-hero::after {
        content: "";
        position: absolute;
        z-index: -1;
        width: 210px;
        height: 210px;
        border: 1px solid #FFFFFF25;
        border-radius: 50%;
        right: -12px;
        top: -28px;
    }

    .ci-hero h1 {
        color: #FFFFFF !important;
        font-size: clamp(1.7rem, 2.7vw, 2.35rem)
            !important;
        font-weight: 650 !important;
        line-height: 1.2 !important;
        letter-spacing: -0.045em;
        max-width: 650px;
        margin: 0 0 10px;
        padding: 0;
    }

    .ci-hero p {
        color: #E0D5F0 !important;
        font-size: 0.95rem;
        line-height: 1.5;
        max-width: 630px;
        margin: 0;
    }


    /* KPI CARDS */

    .ci-kpi-grid {
        display: grid;
        grid-template-columns: repeat(3, minmax(0, 1fr));
        gap: 14px;
        margin: 2px 0 5px;
    }

    .ci-kpi {
        border-radius: 13px;
        padding: 16px 18px;
        border: 1px solid transparent;
        min-height: 100px;
    }

    .ci-kpi-violet {
        background: #EEE8FC;
        border-color: #E0D6F6;
        color: #6545B6;
    }

    .ci-kpi-coral {
        background: #FCEAE6;
        border-color: #F2D9D3;
        color: #B94E42;
    }

    .ci-kpi-blue {
        background: #E6EFFB;
        border-color: #D4E3F7;
        color: #356BA7;
    }

    .ci-kpi-label {
        font-size: 0.8rem;
        font-weight: 500;
        margin-bottom: 5px;
    }

    .ci-kpi-number {
        font-size: clamp(1.4rem, 2.1vw, 1.95rem);
        letter-spacing: -0.055em;
        font-weight: 700;
        line-height: 1.2;
    }


    /* AI QUICK ACTIONS */

    .ci-action-heading {
        font-weight: 650;
        font-size: 1.05rem;
        color: #29243F;
        margin: 6px 0 0;
    }

    .st-key-assistant_actions button {
        background: #FFFFFF;
        border: 1px solid #E3DDEC;
        border-radius: 12px;
        justify-content: flex-start;
        text-align: left;
        min-height: 60px;
        padding: 12px 17px;
        font-weight: 550;
        box-shadow: 0 2px 5px #29243F07;
        transition:
            border-color 0.18s ease,
            background-color 0.18s ease;
    }

    .st-key-assistant_actions button:hover {
        background-color: #F0EAFB;
        border-color: #A78BFA;
        color: #6545B6;
    }

    .st-key-ask_performance button {
        border-left: 4px solid #8B5CF6;
    }

    .st-key-ask_channel button {
        border-left: 4px solid #EF806F;
    }

    .st-key-ask_prediction button {
        border-left: 4px solid #5396D8;
    }

    .st-key-ask_simulation button {
        border-left: 4px solid #E8AE51;
    }


    /* GLOBAL COMPONENTS */

    [data-testid="stMetric"] {
        background: #FFFFFF;
        border: 1px solid #E7E0F0;
        border-radius: 13px;
        box-shadow: 0 2px 6px #29243F06;
    }

    [data-testid="stChatMessage"] {
        border-radius: 14px;
    }

    [data-testid="stChatInput"] {
        border-radius: 14px;
    }


    /* RESPONSIVE LAYOUT */

    @media (max-width: 700px) {

        .ci-hero {
            padding: 20px;
        }

        .ci-kpi-grid {
            grid-template-columns: 1fr;
            gap: 8px;
        }

        .ci-kpi {
            min-height: auto;
            padding: 12px 15px;
        }

    }

</style>
""")


# Application pages

assistant = st.Page(
    "pages/5_AI_Assistant.py",
    title="AI Assistant",
    icon=":material/auto_awesome:",
    default=True
)

overview = st.Page(
    "overview.py",
    title="Overview",
    icon=":material/dashboard:"
)

analytics = st.Page(
    "pages/1_Campaign_Intelligence.py",
    title="Campaign Analytics",
    icon=":material/monitoring:"
)

predictor = st.Page(
    "pages/2_Conversion_Predictor.py",
    title="Customer Prediction",
    icon=":material/target:"
)

simulator = st.Page(
    "pages/4_Campaign_Simulator.py",
    title="Campaign Simulator",
    icon=":material/tune:"
)

model_insights = st.Page(
    "pages/6_Model_Intelligence.py",
    title="Model Intelligence",
    icon=":material/insights:"
)

batch = st.Page(
    "pages/3_Batch_Prediction.py",
    title="Batch Prediction",
    icon=":material/groups:"
)

reports = st.Page(
    "pages/7_Reports.py",
    title="Reports",
    icon=":material/description:"
)


pages = [
    assistant,
    overview,
    analytics,
    predictor,
    simulator,
    model_insights,
    batch,
    reports
]


navigation = st.navigation(
    pages,
    position="hidden"
)


# Sidebar branding and navigation

with st.sidebar:

    st.html(
        '<div class="ci-brand">'
        '<div class="ci-brand-mark">'
        '<span></span>'
        '<span></span>'
        '<span></span>'
        '</div>'
        '<div>'
        '<div class="ci-brand-name">'
        'Campaign<strong>IQ</strong>'
        '</div>'
        '<div class="ci-brand-description">'
        'Marketing intelligence'
        '</div>'
        '</div>'
        '</div>'
    )

    for page in pages:
        st.page_link(page)


navigation.run()