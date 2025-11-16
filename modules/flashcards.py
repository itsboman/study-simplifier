import re

def split_sentences(text):
    return re.split(r'(?<=[.!?])\s+', text)

def generate_flashcards(text, keypoints):
    sentences = split_sentences(text)
    flashcards = []

    for term in keypoints:
        answer_sentence = next((s for s in sentences if term.lower() in s.lower()), None)
        if answer_sentence:
            flashcards.append({"Q": f"What is this about: {term}?", "A": answer_sentence})
        else:
            flashcards.append({"Q": f"What is this about: {term}?", "A": "Explanation not found in text."})

    return flashcards[:5]
