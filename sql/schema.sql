CREATE TABLE womens_ecommerce_reviews (
    clothing_id INTEGER,
    age INTEGER,
    title TEXT,
    review_text TEXT,
    rating INTEGER,
    recommended_ind INTEGER,
    positive_feedback_count INTEGER,
    division_name TEXT,
    department_name TEXT,
    class_name TEXT,
    sentiment TEXT,
    feedback_theme TEXT
);

CREATE TABLE customer_experience_kpis (
    department_name TEXT,
    class_name TEXT,
    reviews INTEGER,
    avg_rating DECIMAL(5,2),
    recommend_rate DECIMAL(5,1),
    positive_feedback INTEGER
);
