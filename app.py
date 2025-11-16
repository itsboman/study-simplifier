import streamlit as st
from modules.simplify import simplify_text
from modules.summarize import summarize_text
from modules.keypoints import extract_keypoints
from modules.flashcards import generate_flashcards

st.set_page_config(page_title="Study Simplifier", layout="wide")
st.title("Study Simplifier")

text = st.text_area("Paste your text here:", height=250)

if st.button("Process Text") and text.strip():
    simplified = simplify_text(text)
    st.subheader("Simplified Text")
    st.write(simplified)

    summary = summarize_text(text)
    st.subheader("Summary")
    st.write(summary)

    keypoints = extract_keypoints(text)
    st.subheader("Keypoints")
    for kp in keypoints:
        st.markdown(f"- {kp}")

    flashcards = generate_flashcards(text, keypoints)
    st.subheader("Flashcards")
    for i, card in enumerate(flashcards, 1):
        st.markdown(f"**Q{i}: {card['Q']}**")
        st.markdown(f"A: {card['A']}")
