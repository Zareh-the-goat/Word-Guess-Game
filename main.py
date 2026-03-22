import streamlit as st
import random

st.title("🔍 Word Guessing Game (Hangman)")
st.caption("Guess the letters before you run out of all your lives.")

WORDS = ["luster","peevish","upright","unique","miscellaneous","drone","indulge","verify","goad","singe","animated","constituent","downright","oration","seethe","literate","loom","hanker","culmiate","brood"]

if "word" not in st.session_state:
    st.session_state.word = random.choice(WORDS)
    st.session_state.guessed = []
    st.session_state.lives = 3
    st.session_state.message = ""
    st.session_state.finished= False

word = st.session_state.word

def get_display_word():
    display = ""
    for ch in word:
        if ch in st.session_state.guessed:
            display += ch + " "
        else:
            display += "_"
    return display.strip()

def is_word_complete():
    for ch in word:
        if ch not in st.session_state.guessed:
            return False
    return True

col1, col2 = st.columns(2)
col1.metric("❤️ Lives", st.session_state.lives)
col2.metric("🔤 Guessed letters", len(st.session_state.guessed))

st.write("---")
st.markdown(f"### Word: `{get_display_word()}`")

if not st.session_state.finished:
    letter = st.text_input("Type ONE letter:", max_chars=1).lower().strip()

    if st.button("Guess"):
        if letter == "" or not letter.isalpha():
            st.session_state.message = "❌ Please type a letter (a-z)."
        elif letter in st.session_state.guessed:
            st.session_state.message = "⚠ You already guessed the letter."
        else:
            st.session_state.guessed.append(letter)

            if letter in word:
                st.session_state.message = "✅ Correct"
            else:
                st.session_state.lives -= 1
                st.session_state.message = "❌ Wrong"


            if is_word_complete():
                st.session_state.finished = True
                st.session_state.message = f"🎉 You won, the word was *{word}*."
            elif st.session_state.lives <= 0:
                st.session_state.finished = True
                st.session_state.message = f"☠️ Sorry, the word was **{word}*."


st.write("")
if st.session_state.message:
    if "won" in st.session_state.message:
        st.success (st.session_state.message)
    elif "lost" in (st.session_state.message):
        st.error(st.session_state.message)
    elif "Correct" in st.session_state.message:
        st.success(st.session_state.message)
    elif "Wrong" in st.session_state.message:
        st.error(st.session_state.message)
    else:
        st.info(st.session_state.message)

if st.session_state.guessed:
    st.write("## Letters Guessed:")
    st.write(",".join(st.session_state.guessed))

st.write("--")

if st.button("Restart Game"):
    st.session_state.word = random.choice(WORDS)
    st.session_state.guessed = []
    st.session_state.lives = 6
    st.session_state.message = ""
    st.session_state.finished = False







