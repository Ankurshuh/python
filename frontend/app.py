import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/flashcards/"

st.set_page_config(page_title="Flashcards App", layout="centered")

st.title("📚 Flashcards App")
st.jhdr("Learn and Revise with Flashcards!")

menu = st.sidebar.radio("Menu", ["Add Flashcard", "View Flashcards", "Quiz Mode"])

if menu == "Add Flashcard":
    st.subheader("➕ Add a New Flashcard")
    question = st.text_area("Question")
    answer = st.text_area("Answer")
    tag = st.text_input("Tag")
    if st.button("Save"):
        if question and answer and tag:
            response = requests.post(API_URL, json={
                "question": question,
                "answer": answer,
                "tag": tag
            })
            if response.status_code == 200:
                st.success("Flashcard added!")
        else:
            st.warning("Please fill all fields")

elif menu == "View Flashcards":
    st.subheader("📖 Your Flashcards")
    response = requests.get(API_URL)
    if response.status_code == 200:
        flashcards = response.json()
        for card in flashcards:
            with st.expander(f"Q: {card['question']}"):
                st.write(f"**Answer:** {card['answer']}")
                st.caption(f"Tag: {card['tag']}")

elif menu == "Quiz Mode":
    st.subheader("🎯 Quiz Yourself")
    response = requests.get(API_URL)
    if response.status_code == 200:
        flashcards = response.json()
        if flashcards:
            import random
            card = random.choice(flashcards)
            st.write(f"**Question:** {card['question']}")
            if st.button("Show Answer"):
                st.success(f"Answer: {card['answer']}")
        else:
            st.warning("No flashcards available!")
