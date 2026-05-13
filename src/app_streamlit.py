import streamlit as st
import pandas as pd

st.set_page_config(page_title="AI Customer Sentiment BI", layout="wide")

st.title("AI Customer Sentiment & Business Intelligence Dashboard")
st.caption("Built with Women's E-Commerce Clothing Reviews data")

reviews = pd.read_csv("../data/processed/womens_ecommerce_reviews_cleaned.csv")
kpis = pd.read_csv("../outputs/customer_experience_kpis.csv")
themes = pd.read_csv("../outputs/top_negative_feedback_themes.csv")

k1, k2, k3, k4 = st.columns(4)
k1.metric("Reviews", f"{len(reviews):,}")
k2.metric("Avg Rating", f"{reviews['rating'].mean():.2f}")
k3.metric("Positive Sentiment", f"{reviews['sentiment'].eq('Positive').mean()*100:.1f}%")
k4.metric("Negative Sentiment", f"{reviews['sentiment'].eq('Negative').mean()*100:.1f}%")

st.subheader("Customer Experience KPIs")
st.dataframe(kpis)

st.subheader("Sentiment Mix")
st.bar_chart(reviews["sentiment"].value_counts())

st.subheader("Top Negative Feedback Themes")
st.dataframe(themes.head(20))

st.subheader("AI-Style Executive Insight")
top_theme = themes.iloc[0]["feedback_theme"] if len(themes) else "N/A"
st.write(
    f"The strongest improvement opportunity appears to be related to **{top_theme}**. "
    f"Teams should review low-rated product classes and compare complaint themes against recommendation rate."
)
