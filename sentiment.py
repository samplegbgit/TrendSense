from nltk.sentiment import SentimentIntensityAnalyzer
from data_manager import load_posts


def analyze_sentiment():

    posts = load_posts()

    if not posts:
        print("No posts available.")
        return

    sia = SentimentIntensityAnalyzer()

    for post in posts:

        score = sia.polarity_scores(post)

        if score["compound"] > 0.2:
            sentiment = "Positive"
        elif score["compound"] < -0.2:
            sentiment = "Negative"
        else:
            sentiment = "Neutral"

        print("\nPost:", post.strip())
        print("Sentiment:", sentiment)