import streamlit as st
import pandas as pd
import os

LOG_FILE = "logs.csv"

st.set_page_config(page_title="Network IDS Dashboard", layout="wide")
st.title("🔐 Network Traffic Monitoring & IDS Dashboard")

if os.path.exists(LOG_FILE):
    df = pd.read_csv(LOG_FILE)

    st.subheader("Recent Logs")
    st.dataframe(df.tail(20), use_container_width=True)

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Protocol Distribution")
        if "protocol" in df.columns:
            st.bar_chart(df["protocol"].value_counts())

    with col2:
        st.subheader("Traffic Status")
        if "status" in df.columns:
            st.bar_chart(df["status"].value_counts())

    st.subheader("Top Source IPs")
    if "src_ip" in df.columns:
        st.bar_chart(df["src_ip"].value_counts().head(10))

else:
    st.warning("logs.csv not found. Run capture.py first.")