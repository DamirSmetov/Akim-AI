# SPDX-License-Identifier: Apache-2.0
"""Akim AI prototype dashboard (Streamlit). Run: streamlit run app.py"""
import streamlit as st

from classifier import LOW_CONFIDENCE, predict_one, to_gold, train_classifier
from pipeline import load_bronze, prioritise, to_silver

st.set_page_config(page_title="Akim AI — prototype", page_icon="🏙️", layout="wide")


@st.cache_resource
def build():
    bronze = load_bronze()
    silver = to_silver(bronze)
    model, accuracy = train_classifier(silver)
    return len(bronze), silver, to_gold(silver, model), model, accuracy


bronze_n, silver, gold, model, accuracy = build()

st.title("🏙️ Akim AI — Municipal Data Intelligence (prototype)")
st.info("Demo on SYNTHETIC data for Almaty. It shows one vertical slice of our architecture: "
        "Bronze → Silver → Gold. The full stack (Airflow, ClickHouse, Qdrant, RAG) is on the roadmap.")

c1, c2, c3, c4 = st.columns(4)
c1.metric("Bronze (raw reports)", bronze_n)
c2.metric("Silver (cleaned)", len(silver), f"-{bronze_n - len(silver)} duplicates/junk")
c3.metric("Gold categories", gold["category"].nunique())
c4.metric("Classifier CV accuracy", "n/a" if accuracy != accuracy else f"{accuracy:.0%}")

all_cats = sorted(gold["category"].unique())
chosen = st.sidebar.multiselect("Category", all_cats, default=all_cats)
st.sidebar.caption("Source code: github.com/DamirSmetov/Akim-AI")
view = gold[gold["category"].isin(chosen)]

left, right = st.columns(2)
with left:
    st.subheader("Reports by category")
    st.bar_chart(view["category"].value_counts())
with right:
    st.subheader("Geospatial view")
    st.map(view.rename(columns={"lat": "latitude", "lon": "longitude"}), size=40)

st.subheader("🔥 Priority problems (independent reports × distinct sources)")
st.dataframe(prioritise(view).head(10))

st.subheader("🤖 Try the classifier")
text = st.text_input("Describe a city problem", "Во дворе не горят фонари уже неделю")
if text:
    category, confidence = predict_one(model, text)
    st.success(f"Category: **{category}** (confidence {confidence:.0%})")
    if confidence < LOW_CONFIDENCE:
        st.warning("Low confidence → this report would be routed to a human operator (Do No Harm).")
st.caption("Limitation: the model is trained on small synthetic data; real-world accuracy will be lower.")
