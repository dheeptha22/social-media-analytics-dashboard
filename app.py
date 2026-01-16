import streamlit as st
import pandas as pd
import json
import os
import time

st.set_page_config(
    page_title="Social Media Engagement Analytics",
    layout="wide"
)

st.title("📊 Real-Time Social Media Engagement Analytics Dashboard")

# ---- Auto Refresh (Every 30 seconds) ----
if "last_refresh" not in st.session_state:
    st.session_state.last_refresh = time.time()

if time.time() - st.session_state.last_refresh > 30:
    st.session_state.last_refresh = time.time()
    st.rerun()

# ---- Load Data ----
if not os.path.exists("data/processed_posts.json"):
    st.error("Processed data not found. Run processor.py first.")
    st.stop()

with open("data/processed_posts.json", "r", encoding="utf-8") as f:
    data = json.load(f)

df = pd.DataFrame(data)

# ---- Metrics ----
col1, col2 = st.columns(2)
col1.metric("📰 Total Articles", len(df))
col2.metric("🔥 Avg Engagement Score", int(df["engagement_score"].mean()))

# ---- Charts ----
st.subheader("📈 Sentiment Distribution")
st.bar_chart(df["sentiment"].value_counts())

# ---- Table ----
st.subheader("🏆 Top Engaging Articles")
st.dataframe(
    df.sort_values("engagement_score", ascending=False)[
        ["title", "source", "engagement_score", "sentiment"]
    ],
    use_container_width=True
)
