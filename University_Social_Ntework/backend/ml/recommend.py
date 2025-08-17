"""Simple content + interaction based recommendations.
For demo: suggests groups and friends using keyword overlap and shared interactions.
"""
from collections import Counter
from math import sqrt

# Cosine similarity for sparse keyword vectors

def cosine_sim(a: Counter, b: Counter) -> float:
    if not a or not b:
        return 0.0
    common = set(a.keys()) & set(b.keys())
    num = sum(a[k]*b[k] for k in common)
    den = sqrt(sum(v*v for v in a.values())) * sqrt(sum(v*v for v in b.values()))
    return (num/den) if den else 0.0

# Demo user profile vectorizer

def vectorize_profile(user):
    bag = Counter()
    for field in (user.branch or "", user.year or "", user.bio or ""):
        for tok in field.lower().split():
            bag[tok] += 1
    return bag