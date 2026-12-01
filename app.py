import os

import requests
import streamlit as st

st.set_page_config(
    page_title="Groww Review Intelligence",
    page_icon="📊",
    layout="wide",
)

st.title("📊 Groww Review Intelligence")
st.caption("Turn customer reviews into product signals, fee insights and an actionable weekly pulse.")

with st.sidebar:
    st.subheader("How it works")
    st.markdown(
        "1. Upload a Groww reviews CSV.\n"
        "2. The n8n + Groq workflow analyses the reviews.\n"
        "3. Review the generated product insights and fee explainer.\n"
        "4. Human approval controls downstream document and email actions."
    )
    st.divider()
    st.caption("Prototype · AI-generated findings should be checked against source reviews.")

st.subheader("Upload customer reviews")
uploaded = st.file_uploader(
    "Choose a CSV file",
    type=["csv"],
    help="Use a CSV with a review text column (for example: text or reviewText) and an optional rating column.",
)

def get_setting(name: str) -> str:
    """Read a Streamlit secret when configured, otherwise fall back to env vars."""
    try:
        value = st.secrets.get(name, "")
    except Exception:
        value = ""
    return str(value or os.getenv(name, "")).strip()


webhook_url = get_setting("N8N_WEBHOOK_URL")
webhook_secret = get_setting("N8N_WEBHOOK_SECRET")

if uploaded is not None:
    st.success(f"Ready to analyse: {uploaded.name}")
    if st.button("Analyse reviews", type="primary", use_container_width=True):
        if not webhook_url or not webhook_secret:
            st.error(
                "The n8n connection is not configured yet. "
                "Add N8N_WEBHOOK_URL and N8N_WEBHOOK_SECRET in Streamlit app secrets."
            )
        else:
            with st.spinner("Sending the CSV to the Groww Review Intelligence workflow…"):
                try:
                    uploaded.seek(0)
                    response = requests.post(
                        webhook_url,
                        headers={"X-Webhook-Secret": webhook_secret},
                        files={"Groww_Reviews_CSV": (uploaded.name, uploaded.getvalue(), "text/csv")},
                        data={"fileName": uploaded.name},
                        timeout=300,
                    )
                    response.raise_for_status()
                    try:
                        payload = response.json()
                    except ValueError:
                        payload = {"message": response.text}

                    st.session_state["analysis_result"] = payload
                    st.success("The workflow returned a response.")
                except requests.RequestException as exc:
                    st.error(f"Could not reach the n8n workflow: {exc}")

result = st.session_state.get("analysis_result")
if result is not None:
    st.divider()
    st.subheader("Analysis results")

    if isinstance(result, list) and result:
        result = result[0]
    if isinstance(result, dict) and "data" in result and isinstance(result["data"], dict):
        result = result["data"]

    if isinstance(result, dict):
        pulse = result.get("weekly_product_pulse") or result.get("product_pulse")
        explainer = result.get("fee_explainer") or result.get("feeExplainer")
        themes = result.get("top_themes") or result.get("themes") or result.get("theme_counts")
        quotes = result.get("representative_quotes") or result.get("quotes")
        notes = result.get("notes_record")

        if pulse:
            st.markdown("### Weekly Product Pulse")
            st.write(pulse)

        if themes:
            st.markdown("### Review themes")
            if isinstance(themes, list):
                st.dataframe(themes, use_container_width=True, hide_index=True)
            else:
                st.write(themes)

        if quotes:
            st.markdown("### Customer voice")
            if isinstance(quotes, list):
                for quote in quotes[:3]:
                    quote_text = quote.get("quote", "") if isinstance(quote, dict) else str(quote)
                    if quote_text:
                        st.info(quote_text)
            else:
                st.write(quotes)

        if explainer:
            st.markdown("### Fee explainer")
            if isinstance(explainer, dict):
                for bullet in explainer.get("bullets", []):
                    st.markdown(f"- {bullet}")
                if explainer.get("last_checked"):
                    st.caption(f"Last checked: {explainer['last_checked']}")
                for url in explainer.get("sources", []):
                    st.markdown(f"- [Official source]({url})")
            else:
                st.write(explainer)

        if notes:
            st.markdown("### Notes")
            st.write(notes)

        with st.expander("View raw workflow response"):
            st.json(result)
    else:
        st.json(result)

st.divider()
st.caption("Human approval remains in the n8n workflow. This prototype does not send emails automatically.")
