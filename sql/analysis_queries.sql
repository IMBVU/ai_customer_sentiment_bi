-- Customer experience KPIs by class
SELECT
    department_name,
    class_name,
    reviews,
    avg_rating,
    recommend_rate
FROM customer_experience_kpis
ORDER BY avg_rating ASC;

-- Negative feedback themes
SELECT
    department_name,
    class_name,
    feedback_theme,
    COUNT(*) AS negative_reviews
FROM womens_ecommerce_reviews
WHERE sentiment = 'Negative'
GROUP BY department_name, class_name, feedback_theme
ORDER BY negative_reviews DESC;

-- Sentiment mix by department
SELECT
    department_name,
    sentiment,
    COUNT(*) AS review_count
FROM womens_ecommerce_reviews
GROUP BY department_name, sentiment
ORDER BY department_name, review_count DESC;
