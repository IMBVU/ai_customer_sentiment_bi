import pandas as pd
import numpy as np
from pathlib import Path

DATA_PATH = Path("../data/processed/womens_ecommerce_reviews_cleaned.csv")
KPI_OUTPUT = Path("../outputs/customer_experience_kpis.csv")
THEME_OUTPUT = Path("../outputs/top_negative_feedback_themes.csv")

def build_kpis(df):
    kpis = df.groupby(["department_name", "class_name"], dropna=False).agg(
        reviews=("rating", "count"),
        avg_rating=("rating", "mean"),
        recommend_rate=("recommended_ind", "mean"),
        positive_feedback=("positive_feedback_count", "sum"),
    ).reset_index()

    kpis["avg_rating"] = kpis["avg_rating"].round(2)
    kpis["recommend_rate"] = (kpis["recommend_rate"] * 100).round(1)
    return kpis

def build_negative_themes(df):
    neg = df[df["sentiment"] == "Negative"]
    themes = neg.groupby(["department_name", "class_name", "feedback_theme"], dropna=False).size().reset_index(name="negative_review_count")
    return themes.sort_values("negative_review_count", ascending=False)

if __name__ == "__main__":
    df = pd.read_csv(DATA_PATH)
    build_kpis(df).to_csv(KPI_OUTPUT, index=False)
    build_negative_themes(df).head(100).to_csv(THEME_OUTPUT, index=False)
    print("Sentiment outputs refreshed.")
