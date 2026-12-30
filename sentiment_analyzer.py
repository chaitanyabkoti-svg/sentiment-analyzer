import pandas as pd
import matplotlib.pyplot as plt
from collections import Counter
import re

# Sample social media posts
posts = [
    "Python is an amazing programming language",
    "I love artificial intelligence",
    "This movie is very bad",
    "Today is a wonderful day",
    "I hate this application",
    "NLP is very interesting",
    "The new technology is excellent",
    "This service is disappointing",
    "I am happy today",
    "The product is not good"
]

# Positive and negative words
positive_words = [
    "amazing", "love", "wonderful", "interesting",
    "excellent", "happy", "good", "great", "best"
]

negative_words = [
    "bad", "hate", "disappointing", "poor",
    "worst", "sad", "terrible"
]

# Stopwords
stopwords = [
    "is", "the", "a", "an", "i", "am", "this",
    "it", "of", "and", "to", "in", "very"
]

# Text preprocessing
def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-z\s]', '', text)
    return text.split()

# Sentiment analysis
def analyze_sentiment(text):
    words = clean_text(text)

    positive = sum(word in positive_words for word in words)
    negative = sum(word in negative_words for word in words)

    # Handle simple negation
    for i, word in enumerate(words[:-1]):
        if word in ["not", "never"] and words[i + 1] in positive_words:
            positive -= 1
            negative += 1

    if positive > negative:
        return "Positive"
    elif negative > positive:
        return "Negative"
    else:
        return "Neutral"

# Analyze all posts
data = []

for post in posts:
    sentiment = analyze_sentiment(post)
    data.append([post, sentiment])

df = pd.DataFrame(data, columns=["Social Media Post", "Sentiment"])

print("\nSOCIAL MEDIA TREND AND SENTIMENT ANALYZER")
print("-----------------------------------------")
print(df.to_string(index=False))

# Sentiment summary
sentiment_count = df["Sentiment"].value_counts()

print("\nSENTIMENT SUMMARY")
print(sentiment_count)

# Find trending keywords
all_words = []

for post in posts:
    words = clean_text(post)
    for word in words:
        if word not in stopwords:
            all_words.append(word)

trending_words = Counter(all_words)

print("\nTOP TRENDING WORDS")

for word, count in trending_words.most_common(10):
    print(word, ":", count)

# Sentiment visualization
sentiment_count.plot(
    kind="bar",
    title="Social Media Sentiment Analysis"
)

plt.xlabel("Sentiment")
plt.ylabel("Number of Posts")
plt.tight_layout()
plt.show()

# Trending keywords visualization
top_words = trending_words.most_common(10)

if top_words:
    words, counts = zip(*top_words)

    plt.bar(words, counts)
    plt.title("Top Trending Keywords")
    plt.xlabel("Keywords")
    plt.ylabel("Frequency")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

print("\nAnalysis Completed Successfully!")
