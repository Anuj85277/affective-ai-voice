from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

# Initialize analyzer ONCE
analyzer = SentimentIntensityAnalyzer()

def detect_emotion(text):
    scores = analyzer.polarity_scores(text)
    compound = scores["compound"]

    if compound >= 0.4:
        emotion = "happy"
    elif compound <= -0.4:
        emotion = "frustrated"
    else:
        emotion = "neutral"

    return emotion, compound
