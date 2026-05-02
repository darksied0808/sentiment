# sentiment_model.py
import time
import csv
import random
import matplotlib.pyplot as plt
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from transformers import pipeline, RobertaTokenizer
from wordcloud import WordCloud
import torch
import torch.nn as nn

# Initialize VADER and RoBERTa models
vader_analyzer = SentimentIntensityAnalyzer()
roberta_analyzer = pipeline("sentiment-analysis")
tokenizer = RobertaTokenizer.from_pretrained("roberta-base")

def categorize_sentiment(score):
    if score >= 0.8:
        return 'Very Positive'
    elif 0.6 <= score < 0.8:
        return 'Positive'
    elif 0.2 <= score < 0.6:
        return 'Neutral'
    elif -0.2 <= score < 0.2:
        return 'Negative'
    elif score < -0.2:
        return 'Very Negative'

def analyze_sentiment(comment):
    """Analyze the sentiment of the comment using VADER and RoBERTa models."""
    vader_score = vader_analyzer.polarity_scores(comment)['compound']
    roberta_score = roberta_analyzer(comment)[0]['score']
    
    sentiment_score = vader_score if vader_score != 0 else roberta_score
    sentiment_category = categorize_sentiment(sentiment_score)
    
    return sentiment_category, sentiment_score

# youtube_comment_fetcher.py (Update generate_pie_chart and generate_wordcloud)

def generate_pie_chart(sentiments):
    labels = list(sentiments.keys())
    sizes = list(sentiments.values())
    plt.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=140)
    plt.axis('equal')
    plt.savefig('static/pie_chart.png')  # Save the pie chart as an image
    plt.close()

            



def save_results_to_csv(video_id, comments, sentiments, sentiment_values, likes):
    """Save the sentiment analysis results to a CSV file."""
    with open(f'{video_id}_sentiment_analysis_results.csv', mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(['Comment', 'Sentiment', 'Sentiment Value', 'Likes'])
        for comment, sentiment, sentiment_value, like_count in zip(comments, sentiments, sentiment_values, likes):
            writer.writerow([comment, sentiment, sentiment_value, like_count])
    print(f"Sentiment analysis results saved to '{video_id}_sentiment_analysis_results.csv'")

def display_comment_statistics(total_comments, sentiment_counts):
    """Display sentiment statistics."""
    print(f"\n--- Comment Statistics ---")
    print(f"Total Comments: {total_comments}")
    print(f"Very Positive Comments: {sentiment_counts['Very Positive']}")
    print(f"Positive Comments: {sentiment_counts['Positive']}")
    print(f"Neutral Comments: {sentiment_counts['Neutral']}")
    print(f"Negative Comments: {sentiment_counts['Negative']}")
    print(f"Very Negative Comments: {sentiment_counts['Very Negative']}")
    print(f"-----------------------------------")
