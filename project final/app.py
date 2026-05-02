# app.py
from flask import Flask, render_template, request
from sentiment_model import analyze_sentiment, generate_pie_chart, save_results_to_csv, display_comment_statistics
from youtube_comment_fetcher import get_comments,get_live_chat_comments

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    video_id = request.form['video_id']
    video_type=request.form['video_type']
    if video_type == 'live':
        comments = get_live_chat_comments(video_id)
    else:
        comments = get_comments(video_id)


    
    # Fetch and analyze comments

    
    if comments:
        comment_texts = [comment for comment, _ in comments]
        sentiments = []
        sentiment_values = []
        sentiment_counts = {
            'Very Positive': 0,
            'Positive': 0,
            'Neutral': 0,
            'Negative': 0,
            'Very Negative': 0
        }
        
        # Simulating true labels for accuracy calculation (replace with real labels in production)
        true_labels = ['Positive', 'Negative', 'Neutral', 'Positive', 'Negative'] * (len(comment_texts) // 5)
        
        # Analyze sentiment
        for comment_text in comment_texts:
            sentiment, sentiment_value = analyze_sentiment(comment_text)
            sentiments.append(sentiment)
            sentiment_values.append(sentiment_value)
            sentiment_counts[sentiment] += 1
        
        # Generate charts
        generate_pie_chart(sentiment_counts)
        
        
        # Save results
        save_results_to_csv(video_id, comment_texts, sentiments, sentiment_values, [likes for _, likes in comments])
        
        # Render the result.html template with the analysis results
        return render_template('result.html', 
                               video_id=video_id,
                               total_comments=len(comment_texts),
                               very_positive=sentiment_counts['Very Positive'],
                               positive=sentiment_counts['Positive'],
                               neutral=sentiment_counts['Neutral'],
                               negative=sentiment_counts['Negative'],
                               very_negative=sentiment_counts['Very Negative'])
    else:
        return "No comments found or error fetching comments."

if __name__ == "__main__":
    app.run(debug=True)
