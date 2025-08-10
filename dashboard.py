import streamlit as st
from ingest import load_config
from engine import evaluate_config
import pandas as pd
import io
from fpdf import FPDF

CRITICAL_CONTROLS = ["A.9.2.3", "A.13.1.1", "A.12.4.1"]

st.set_page_config(page_title="Compliance Checker", layout="wide")
st.title(" Compliance Gap Checker Agent")

uploaded_file = st.file_uploader("Upload configuration file", type=["json", "yaml", "yml", "csv"])

if uploaded_file:
    try:
        config = load_config(uploaded_file)
        results = evaluate_config(config)

        compliant = [r for r in results if r['result'] == 'Compliant']
        score = (len(compliant) / len([r for r in results if r['result'] != 'Needs Review'])) * 100 if results else 0

        st.metric(" Compliance Score", f"{score:.1f}%")
        st.write("---")

        st.subheader(" Detailed Compliance Report")
        for r in results:
            is_critical = any(r['control'].startswith(c) for c in CRITICAL_CONTROLS)
            control_label = f"🔥 **CRITICAL** - {r['control']}" if is_critical else r['control']
            st.markdown(f"**[{r['result']}]** - {control_label} | _{r['description']}_", unsafe_allow_html=True)
            if r.get("remediation"):
                st.info(f" Remediation: {r['remediation']}")
            if r.get("ai_remediation"):
                st.warning(f" AI Recommendation: {r['ai_remediation']}")

        df = pd.DataFrame(results)
        csv_buffer = io.StringIO()
        df.to_csv(csv_buffer, index=False)
        st.download_button("⬇️ Download Report (CSV)", data=csv_buffer.getvalue(), file_name="compliance_report.csv", mime="text/csv")

          
    except Exception as e:
        st.error(f"❌ Error: {e}")