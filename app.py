from flask import Flask, render_template, request
import pandas as pd
import pickle
import os

app = Flask(__name__)

# 1. Define paths (relative to this app.py file)
PICKLE_DIR = 'pickle_file'

# 2. Load the files once when the server starts
# Using os.path.join ensures compatibility on different operating systems (Windows/Linux/Heroku)
model = pickle.load(open(os.path.join(PICKLE_DIR, 'model.pkl'), 'rb'))
tfidf = pickle.load(open(os.path.join(PICKLE_DIR, 'tfidf_vectorizer.pkl'), 'rb'))
user_final_rating = pickle.load(open(os.path.join(PICKLE_DIR, 'user_final_rating.pkl'), 'rb'))
cleaned_df = pickle.load(open(os.path.join(PICKLE_DIR, 'cleaned_df.pkl'), 'rb'))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    user_input = request.form.get('username')
    
    # Check if user exists
    if user_input in user_final_rating.index:
        # Get Top 20 recommendations
        top20_list = user_final_rating.loc[user_input].sort_values(ascending=False)[0:20].index
        
        # Filter data for those products
        top20_data = cleaned_df[cleaned_df['name'].isin(top20_list)].copy()
        
        # Predict Sentiment
        # NOTE: Ensure 'cleaned_text' matches the column name in your pickle file
        X = tfidf.transform(top20_data['cleaned_text'])
        top20_data['predicted_sentiment'] = model.predict(X)
        
        # Calculate sentiment percentage (mean of 1s and 0s)
        # Sort by sentiment score and take top 5
        res = top20_data.groupby('name')['predicted_sentiment'].mean().sort_values(ascending=False).head(5)
        
        product_names = res.index.tolist()
        return render_template('index.html', products=product_names, user=user_input)
    
    else:
        return render_template('index.html', error=f"User '{user_input}' not found. Please try another name.")

if __name__ == '__main__':
    app.run(debug=True)