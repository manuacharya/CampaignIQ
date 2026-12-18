import streamlit as st
import pandas as pd
import requests
import json
import hashlib

from ui import (
    load_dataset,
    page_header,
    FEATURES
)


API_URL = "http://127.0.0.1:8000/predict-batch"


page_header(
    "Batch Prediction",
    "Upload a customer list and estimate conversion "
    "likelihood for your entire audience."
)


# Upload section

with st.container(border=True):

    st.subheader("Upload Customer List")

    uploaded_file = st.file_uploader(
        "Select your CSV file",
        type=["csv"],
        label_visibility="collapsed"
    )

    sample = load_dataset()[FEATURES].head(5)

    st.download_button(
        "Download Sample Template",
        data=sample.to_csv(index=False),
        file_name="campaigniq_sample.csv",
        mime="text/csv"
    )


if uploaded_file is None:

    st.stop()


file_id = hashlib.sha256(
    uploaded_file.getvalue()
).hexdigest()


# Read data

try:

    df = pd.read_csv(uploaded_file)

except Exception as error:

    st.error("Unable to read the uploaded CSV file.")

    with st.expander("Technical Details"):

        st.code(str(error))

    st.stop()


missing = [
    column for column in FEATURES
    if column not in df.columns
]


if missing:

    st.error("Your file is missing required information.")

    with st.expander("Missing Columns"):

        st.write(missing)

    st.stop()


if df.empty:

    st.error("Your CSV file contains no customer records.")

    st.stop()


if len(df) > 10000:

    st.warning(
        "Please upload a maximum of "
        "10,000 customer records at a time."
    )

    st.stop()


if df[FEATURES].isna().any().any():

    st.error(
        "Some customers have missing required information."
    )

    st.stop()


# Dataset preview

c1, c2 = st.columns(2)

c1.metric(
    "Customers",
    f"{len(df):,}"
)

c2.metric(
    "Columns",
    len(df.columns)
)


with st.expander("Preview Customer List"):

    st.dataframe(
        df.head(10),
        hide_index=True,
        use_container_width=True
    )


# Generate predictions

if st.button(
    "Score Customers",
    type="primary",
    use_container_width=True
):

    try:

        records = json.loads(
            df[FEATURES].to_json(
                orient="records"
            )
        )


        with st.spinner("Scoring your audience..."):

            response = requests.post(
                API_URL,
                json={"records": records},
                timeout=60
            )

            response.raise_for_status()

            result = response.json()


        predictions = pd.DataFrame(
            result["predictions"]
        )


        if len(predictions) != len(df):

            st.error(
                "The number of predictions did "
                "not match the uploaded records."
            )

            st.stop()


        output = df.copy()

        output["PredictedConversion"] = (
            predictions["prediction"].to_numpy()
        )

        output["PredictedProbability"] = (
            predictions[
                "conversion_probability"
            ].to_numpy()
        )

        output["PredictionResult"] = (
            predictions["result"].to_numpy()
        )


        st.session_state["batch_output"] = output

        st.session_state["batch_file_id"] = file_id


    except requests.RequestException as error:

        st.error(
            "We couldn't score the customer list. "
            "Please check the file and try again."
        )

        with st.expander("Technical Details"):

            st.code(str(error))

            if error.response is not None:

                st.code(
                    error.response.text[:1500]
                )


# Display completed results

if (
    st.session_state.get("batch_file_id") == file_id
    and "batch_output" in st.session_state
):

    output = st.session_state["batch_output"]


    st.subheader("Audience Results")


    likely = int(
        output["PredictedConversion"].sum()
    )

    unlikely = len(output) - likely


    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Customers Scored",
        f"{len(output):,}"
    )

    c2.metric(
        "Likely to Convert",
        f"{likely:,}"
    )

    c3.metric(
        "Unlikely to Convert",
        f"{unlikely:,}"
    )


    st.dataframe(
        output,
        hide_index=True,
        use_container_width=True
    )


    st.download_button(
        "Download Results",
        data=output.to_csv(index=False),
        file_name="campaigniq_predictions.csv",
        mime="text/csv",
        type="primary"
    )