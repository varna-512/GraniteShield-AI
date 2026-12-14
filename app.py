import streamlit as st
from detector import analyze_indicators
from granite_client import analyze_with_granite
st.set_page_config(page_title="GraniteShield AI", page_icon="🛡️", layout="wide")
st.title("🛡️ GraniteShield AI")
st.caption("IBM Granite-powered phishing detection assistant")
st.warning("Decision-support only. Do not click suspicious links or enter credentials based solely on this result.")

with st.sidebar:
    st.header("Configuration")
    st.write("IBM Granite inference via IBM watsonx.ai")
    st.caption("Configure credentials in `.env` (see README).")
    model = st.text_input("Granite model ID", value="ibm/granite-4-h-small")

content = st.text_area("Paste an email, message, or URL to analyze", height=220,
                       placeholder="Example: Your account will be suspended. Verify your password at ...")
analyze = st.button("Analyze content", type="primary", use_container_width=True)

if analyze:
    if not content.strip():
        st.error("Please enter message text or a URL.")
        st.stop()
    with st.spinner("Checking indicators and querying IBM Granite..."):
        indicators = analyze_indicators(content)
        try:
            ai_result = analyze_with_granite(content, indicators, model)
        except Exception as exc:
            st.error(f"IBM Granite request failed: {exc}")
            st.info("Verify your watsonx.ai API key, project ID, regional endpoint, and model access.")
            st.stop()

    risk = ai_result.get("risk_level", "Unknown")
    col1, col2 = st.columns([1,2])
    with col1:
        st.subheader("Risk assessment")
        st.metric("Risk level", risk)
        st.write("**Confidence:**", ai_result.get("confidence", "Not specified"))
    with col2:
        st.subheader("Granite explanation")
        st.write(ai_result.get("explanation", "No explanation returned."))
        recs = ai_result.get("recommendations", [])
        if recs:
            st.subheader("Safety recommendations")
            for rec in recs:
                st.markdown(f"- {rec}")
    st.subheader("Observable indicators")
    if indicators:
        for item in indicators:
            st.markdown(f"- {item}")
    else:
        st.write("No predefined indicators triggered. This does not prove the content is safe.")
    st.caption("Model output can be incorrect. Verify sender identity and destination domain independently.")
