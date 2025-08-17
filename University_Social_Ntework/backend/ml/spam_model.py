"""Minimal TF–IDF spam detector with an in-memory bootstrap dataset.
In production, train separately and load a persisted model with joblib.
"""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

_bootstrap_X = [
    "Win a free phone now!!!",
    "Congratulations, claim your prize",
    "Click here to get cash",
    "Exam on Monday for DSA",
    "Assignment submission deadline is Friday",
    "Study group meeting at 5 PM",
    "Library closes at 7 PM"
]
_bootstrap_y = ["spam","spam","spam","ham","ham","ham","ham"]

model = Pipeline([
    ("tfidf", TfidfVectorizer(stop_words='english')),
    ("nb", MultinomialNB())
])
model.fit(_bootstrap_X, _bootstrap_y)

def is_spam(text: str) -> bool:
    pred = model.predict([text])[0]
    return pred == 'spam'