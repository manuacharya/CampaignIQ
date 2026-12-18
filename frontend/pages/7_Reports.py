import streamlit as st

from ui import BASE_DIR, page_header


page_header(
    "Reports",
    "Download the original business intelligence report."
)


reports_dir = BASE_DIR / "reports"

powerbi_files = sorted(
    reports_dir.glob("*.pbix")
)


with st.container(border=True):

    st.subheader("Power BI Report")

    st.write(
        "Digital Marketing Campaign "
        "Conversion Analysis"
    )

    st.caption(
        "The original Power BI dashboard "
        "created as part of the capstone project."
    )

    if powerbi_files:

        selected_file = st.selectbox(
            "Available Report",
            powerbi_files,
            format_func=lambda file: file.name
        )

        st.download_button(
            "Download Power BI Report",
            data=selected_file.read_bytes(),
            file_name=selected_file.name,
            mime="application/octet-stream",
            type="primary"
        )

        st.caption(
            "Open the downloaded file in "
            "Microsoft Power BI Desktop on Windows."
        )

    else:

        st.warning(
            "No Power BI report was found "
            "in the reports folder."
        )