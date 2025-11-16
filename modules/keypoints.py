import re
from collections import Counter

def split_sentences(text):
    return re.split(r'(?<=[.!?])\s+', text)

def extract_keypoints(text, max_points=5):
    sentences = split_sentences(text)
    words = re.findall(r'\w+', text.lower())
    freq = Counter(words)

    scored_sentences = []
    for sent in sentences:
        sent_words = re.findall(r'\w+', sent.lower())
        score = sum(freq[w] for w in sent_words)
        scored_sentences.append((score, sent))

    top_sentences = [s for _, s in sorted(scored_sentences, reverse=True)[:max_points]]

    keypoints = [" ".join(s.split()[:25]) for s in top_sentences]
    return keypoints
