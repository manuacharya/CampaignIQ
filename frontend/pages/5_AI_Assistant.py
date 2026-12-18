import streamlit as st
import requests

from ui import load_dataset


API_URL = "http://127.0.0.1:8000/chat"

df = load_dataset()


# Session state

if "campaigniq_chat" not in st.session_state:

    st.session_state.campaigniq_chat = []


friendly_names = {

    "get_dataset_overview":
        "Reviewed overall marketing data",

    "get_campaign_performance":
        "Compared campaign performance",

    "predict_customer_conversion":
        "Estimated customer conversion",

    "predict_new_customer":
        "Estimated conversion for a new customer",

    "simulate_customer_campaign":
        "Compared campaign scenarios"
}


suggested_prompt = None


# Conversation header

if st.session_state.campaigniq_chat:

    left, right = st.columns([3, 1])

    with left:

        st.subheader("AI Assistant")

    with right:

        if st.button(
            "New Conversation",
            icon=":material/add:",
            use_container_width=True
        ):

            st.session_state.campaigniq_chat = []

            st.rerun()


# Welcome screen

if not st.session_state.campaigniq_chat:

    st.html(
        '<div class="ci-hero">'
        '<h1>Turn marketing data into decisions.</h1>'
        '<p>Explore campaign performance, understand '
        'your customers and predict conversion '
        'through a simple conversation.</p>'
        '</div>'
    )


    # Marketing KPIs

    total = len(df)

    converted = int(
        df["Conversion"].sum()
    )

    rate = df["Conversion"].mean() * 100


    st.html(
        '<div class="ci-kpi-grid">'

        '<div class="ci-kpi ci-kpi-violet">'
        '<div class="ci-kpi-label">Customers</div>'
        f'<div class="ci-kpi-number">{total:,}</div>'
        '</div>'

        '<div class="ci-kpi ci-kpi-coral">'
        '<div class="ci-kpi-label">Conversions</div>'
        f'<div class="ci-kpi-number">{converted:,}</div>'
        '</div>'

        '<div class="ci-kpi ci-kpi-blue">'
        '<div class="ci-kpi-label">Conversion Rate</div>'
        f'<div class="ci-kpi-number">{rate:.2f}%</div>'
        '</div>'

        '</div>'
    )


    # Suggested conversation starters

    st.html(
        '<div class="ci-action-heading">'
        'Explore your campaigns'
        '</div>'
    )


    sample_id = int(
        df["CustomerID"].iloc[0]
    )


    with st.container(key="assistant_actions"):

        c1, c2 = st.columns(2)


        with c1:

            if st.button(
                "Summarize campaign performance",
                icon=":material/monitoring:",
                key="ask_performance",
                use_container_width=True
            ):

                suggested_prompt = (
                    "Summarize the marketing dataset "
                    "and provide key campaign insights."
                )


            if st.button(
                "Predict customer conversion",
                icon=":material/target:",
                key="ask_prediction",
                use_container_width=True
            ):

                suggested_prompt = (
                    "Predict conversion for a 35-year-old "
                    "customer in an email marketing channel "
                    "with 12 website visits. Use typical "
                    "dataset values for missing information."
                )


        with c2:

            if st.button(
                "Find the best marketing channel",
                icon=":material/emoji_events:",
                key="ask_channel",
                use_container_width=True
            ):

                suggested_prompt = (
                    "Which marketing channel has the "
                    "highest conversion rate? "
                    "Compare all channels."
                )


            if st.button(
                "Simulate a campaign scenario",
                icon=":material/tune:",
                key="ask_simulation",
                use_container_width=True
            ):

                suggested_prompt = (
                    f"For customer ID {sample_id}, "
                    "simulate an advertising spend of 7000 "
                    "and click-through rate of 20 percent."
                )


# Display previous messages

for message in st.session_state.campaigniq_chat:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


        if message.get("tools_used"):

            with st.expander("Analysis Details"):

                for tool in message["tools_used"]:

                    st.caption(
                        friendly_names.get(
                            tool,
                            "Analyzed campaign data"
                        )
                    )


# Chat input

typed_prompt = st.chat_input(
    "Ask anything about your marketing data...",
    max_chars=2000
)

prompt = typed_prompt or suggested_prompt


# Submit conversation

if prompt:

    with st.chat_message("user"):

        st.markdown(prompt)


    history = [
        {
            "role": message["role"],
            "content": message["content"][:12000]
        }

        for message in
        st.session_state.campaigniq_chat[-10:]
    ]


    user_message = {
        "role": "user",
        "content": prompt
    }

    history.append(user_message)


    with st.chat_message("assistant"):

        try:

            with st.spinner(
                "Reviewing your campaign data..."
            ):

                response = requests.post(
                    API_URL,
                    json={"messages": history},
                    timeout=120
                )

                response.raise_for_status()

                result = response.json()


            st.session_state.campaigniq_chat.append(
                user_message
            )

            st.session_state.campaigniq_chat.append({

                "role": "assistant",

                "content": result["answer"],

                "tools_used": result.get(
                    "tools_used",
                    []
                )
            })

            st.rerun()


        except requests.RequestException as error:

            st.error(
                "I couldn't complete your request. "
                "Please try again."
            )

            with st.expander("Technical Details"):

                st.code(str(error))