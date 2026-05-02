# YouTube Sentiment Analysis

A Flask-based web application that analyzes sentiment of YouTube video comments using VADER and transformer models.

## Features

- Fetch comments from YouTube videos (regular and live streams)
- Real-time progress bar for comment fetching
- Sentiment analysis using VADER and DistilBERT models
- Generate sentiment distribution pie charts
- Create word clouds from comments
- Export results to CSV

## Installation

```bash
pip install vaderSentiment transformers wordcloud torch flask pytube google-auth-httplib2 google-auth-oauthlib google-api-python-client tqdm
```

## Usage

1. Start the Flask app:
```bash
python app.py
```

2. Open your browser and navigate to:
```
http://localhost:5000
```

3. Enter a YouTube video ID and select video type (regular or live)

4. Click Analyze to fetch comments and view sentiment analysis

## Files

- `app.py` - Flask application
- `youtube_comment_fetcher.py` - YouTube API integration with progress bar
- `sentiment_model.py` - Sentiment analysis models and visualization
- `templates/index.html` - Web interface
- `templates/result.html` - Results page
- `static/` - Static assets (charts, images)

## Requirements

- Python 3.8+
- YouTube API Key
- Internet connection

## License

MIT
