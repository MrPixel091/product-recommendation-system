# product-recommendation-system
To develop an end-to-end Sentiment-Aware Product Recommendation System for 'Ebuss' that enhances user experience by personalizing product discovery through combined behavioral and textual analysis.

Ebuss: Sentiment-Aware Product Recommendation System
📖 Project Overview
The Ebuss Product Recommendation System is an end-to-end e-commerce solution designed to improve product discovery. Unlike traditional systems that rely solely on star ratings, this engine integrates Collaborative Filtering with Advanced Natural Language Processing (NLP). By validating user behavior against the semantic context of written reviews, the system ensures that recommendations are not only personalized but also highly rated for their actual performance and quality.

🚀 Key Features
Personalized Recommendations: Uses User-User and Item-Item collaborative filtering to generate tailored suggestions based on historical purchase patterns.

Sentiment Validation: Uses TF-IDF Vectorization and a Machine Learning classifier to analyze user reviews, ensuring only products with positive community sentiment are prioritized.

Re-Ranking Logic: An intelligent layer that filters candidate products based on predicted customer satisfaction scores.

Web-Ready Deployment: Built with Flask and optimized for production on Heroku, providing a real-time, user-friendly interface.

🛠 Technical Stack
Language: Python

ML/Data Science: Scikit-Learn, Pandas, NumPy, XGBoost

NLP: TF-IDF, Sentiment Analysis

Web Framework: Flask, Gunicorn

Deployment: Heroku

⚙️ How It Works
Data Preparation: Cleans raw user reviews and rating data.

Filtering: Generates a list of "Top 20" candidate products using Collaborative Filtering.

Sentiment Analysis: Analyzes the review text for these 20 products to generate a "Sentiment Affinity Score."

Ranking: Sorts products by sentiment and displays the Top 5 to the end-user.

📈 Business Value
Improved Accuracy: Overcomes common recommendation issues like the "cold start" problem and poor product quality recommendations.

Higher Satisfaction: Increases user trust by filtering out products with high purchase counts but low satisfaction (negative reviews).

Scalable Framework: A robust architecture ready to be integrated into larger e-commerce platforms.

🖥 Deployment
This application is deployed on Heroku. You can access the live version here:
