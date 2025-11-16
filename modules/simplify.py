import re
import string

def split_sentences(text):
    return re.split(r'(?<=[.!?])\s+', text)

def simplify_text(text):
    sentences = split_sentences(text)
    simplified = []

    for s in sentences:
        s_clean = s.lower().translate(str.maketrans('', '', string.punctuation))
        if len(s_clean) > 200:
            s_clean = s_clean[:200] + "..."
        simplified.append(s_clean)

    return ". ".join(simplified)
