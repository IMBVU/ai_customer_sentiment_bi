import pandas as pd
from pathlib import Path

DATA_PATH = Path("../data/processed/womens_ecommerce_reviews_cleaned.csv")
KPI_PATH = Path("../outputs/customer_experience_kpis.csv")
THEME_PATH = Path("../outputs/top_negative_feedback_themes.csv")

def generate_summary():
    df = pd.read_csv(DATA_PATH)
    kpi = pd.read_csv(KPI_PATH)
    themes = pd.read_csv(THEME_PATH)

    total_reviews = len(df)
    avg_rating = df["rating"].mean()
    positive_pct = (df["sentiment"].eq("Positive").mean() * 100)
    negative_pct = (df["sentiment"].eq("Negative").mean() * 100)
    top_theme = themes.iloc[0]["feedback_theme"] if len(themes) else "N/A"

    return (
        f"Executive Summary: The dataset includes {total_reviews:,} customer reviews with an average rating of "
        f"{avg_rating:.2f}. Positive reviews represent {positive_pct:.1f}% of feedback, while negative reviews represent "
        f"{negative_pct:.1f}%. The most common negative feedback theme is {top_theme}. Recommended action: review product "
        f"fit, quality, and value perception for the lowest-rated classes to improve customer satisfaction."
    )

if __name__ == "__main__":
    print(generate_summary())
