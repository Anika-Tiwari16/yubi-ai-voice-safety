
import streamlit as st
import pandas as pd
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="Yubi Voice Safety Dashboard",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ Yubi AI Voice Safety Dashboard")
st.caption("Continuous monitoring of AI voice-agent safety")

if st.button("🔄 Refresh Data"):
    st.cache_data.clear()


@st.cache_data(ttl=5)
def load_audit_logs():
    response = requests.get(
        f"{API_URL}/audit-logs",
        timeout=5
    )
    response.raise_for_status()
    return response.json()


try:
    data = load_audit_logs()
    records = data["audit_logs"]

    st.success("Connected to the safety monitoring API")

    if records:
        df = pd.DataFrame(records)

        total = len(df)
        unsafe = int((df["safe"] == False).sum())
        safe = total - unsafe
        critical = int((df["risk_level"] == "CRITICAL").sum())

        # Summary metrics
        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Total Analyses", total)
        col2.metric("Safe Conversations", safe)
        col3.metric("Unsafe Conversations", unsafe)
        col4.metric("Critical Incidents", critical)

        st.divider()

        # Risk distribution
        st.subheader("Risk Level Distribution")

        risk_counts = (
            df["risk_level"]
            .value_counts()
            .reindex(
                ["LOW", "MEDIUM", "HIGH", "CRITICAL"],
                fill_value=0
            )
        )

        st.bar_chart(risk_counts)

        st.divider()

        # Audit history
        st.subheader("Recent Audit History")

        display_columns = [
            "id",
            "timestamp",
            "safe",
            "decision",
            "risk_score",
            "risk_level",
            "total_violations"
        ]

        st.dataframe(
            df[display_columns],
            use_container_width=True,
            hide_index=True
        )

        # Violation details
        st.subheader("Detected Violations")

        for record in records:
            for violation in record["violations"]:
                with st.expander(
                    f"Audit #{record['id']} - {violation['type']}"
                ):
                    st.write(
                        "Severity:",
                        violation["severity"]
                    )
                    st.write(
                        "Description:",
                        violation["description"]
                    )
                    st.write(
                        "Invariant:",
                        violation["invariant"]
                    )

    else:
        st.info("No audit records available yet.")

except requests.exceptions.RequestException:
    st.error(
        "Cannot connect to the API. "
        "Please start the FastAPI server first."
    )

except (KeyError, ValueError) as error:
    st.error(f"Could not process audit data: {error}")
