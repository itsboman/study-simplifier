from collections import Counter
import re

def summarize_text(text, max_sentences=5):
    sentences = re.split(r'(?<=[.!?]) +', text)
    words = re.findall(r'\w+', text.lower())
    freq = Counter(words)

    sentence_scores = []
    for sent in sentences:
        sent_words = re.findall(r'\w+', sent.lower())
        score = sum(freq[w] for w in sent_words)
        sentence_scores.append((score, sent))

    top_sentences = [s for _, s in sorted(sentence_scores, reverse=True)[:max_sentences]]
    return " ".join(top_sentences)
