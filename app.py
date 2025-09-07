import streamlit as st
from app.utils import detect_anomalies, compute_replacement_recommendations, load_data_preview

st.title("AquaPulse Water MVP")
data = load_data_preview()
st.write(data.head())

anomalies = detect_anomalies(data)
st.write(anomalies)

recommendations = compute_replacement_recommendations(data)
st.write(recommendations)