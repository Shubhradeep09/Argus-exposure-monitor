from pathlib import Path
import pandas as pd
import streamlit as st
import company
import database
import scanner
import style

ROOT = Path(__file__).parent
ORDER = ["critical", "high", "medium", "low"]

st.set_page_config(page_title="Argus", page_icon=str(ROOT / "assets/logo.png"))
style.apply()

with st.form("company"):
    # One row per pair, so the fields keep this order when stacked on a phone
    left, right = st.columns(2)
    name = left.text_input("Company name", placeholder="Example Finance")
    domain = right.text_input("Website domain", placeholder="examplefinance.in")
    left, right = st.columns(2)
    email_domain = left.text_input("Email domain", placeholder="examplefinance.in")
    alert_email = right.text_input("Alert email", placeholder="security@examplefinance.in")
    left, right = st.columns(2)
    ip_text = left.text_area("Public IP ranges (optional)", placeholder="203.0.113.0/24",
                             help="One per line")
    software_text = right.text_area("Software used (optional)", placeholder="Fortinet, FortiOS",
                                    help="One per line, written as Vendor, Product")
    submitted = st.form_submit_button("Scan now", type="primary")

if submitted:
    watch, errors = company.build_watch(name, domain, email_domain, alert_email,
                                        ip_text, software_text)
    for error in errors:
        st.error(error)
    if not errors:
        with st.spinner("Scanning..."):
            st.session_state.report = scanner.scan(watch)
        st.session_state.watch = watch

watch = st.session_state.get("watch")
if not watch:
    st.caption("Enter your company details and press Scan now.")
    st.stop()

st.caption(f"Showing results for {watch['domain']}")
for source, status, message in st.session_state.report:
    show = st.success if status == "done" else st.warning
    show(f"{source}: {status}. {message}")

db = database.connect(database.path_for(watch["domain"]))
df = pd.read_sql("SELECT * FROM findings WHERE source != 'demo'", db)  # never show test rows
db.close()

# A popover opens and closes each time its button is clicked
with st.popover("Severity"):
    chosen = [level for level in ORDER if st.checkbox(level, value=True, key=f"severity_{level}")]

df = df[df.severity.isin(chosen)].sort_values("severity", key=lambda s: s.map(ORDER.index))
st.metric("Findings", len(df))
st.dataframe(df, hide_index=True)
