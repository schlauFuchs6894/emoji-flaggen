import streamlit as st
import random

st.set_page_config(page_title="Flaggen-Quiz", page_icon="🌍", layout="centered")
st.title("🌍 Flaggen-Quiz (Emoji-Version)")

# Liste der Länder mit Flaggen-Emojis
flags = {
    "Deutschland": "🇩🇪",
    "Frankreich": "🇫🇷",
    "Italien": "🇮🇹",
    "Japan": "🇯🇵",
    "China": "🇨🇳",
    "USA": "🇺🇸",
    "Kanada": "🇨🇦",
    "Brasilien": "🇧🇷",
    "Mexiko": "🇲🇽",
    "Spanien": "🇪🇸",
    "Portugal": "🇵🇹",
    "Australien": "🇦🇺",
    "Indien": "🇮🇳",
    "Südkorea": "🇰🇷",
    "Schweiz": "🇨🇭",
    "Schweden": "🇸🇪",
    "Norwegen": "🇳🇴",
    "Finnland": "🇫🇮",
    "Griechenland": "🇬🇷",
    "Türkei": "🇹🇷",
}

# Session State initialisieren
if "score" not in st.session_state:
    st.session_state.score = 0
if "question_index" not in st.session_state:
    st.session_state.question_index = 0
if "answered" not in st.session_state:
    st.session_state.answered = False
if "num_questions" not in st.session_state:
    st.session_state.num_questions = 10

# Fortschritt
st.metric("Punkte", st.session_state.score)
st.write(f"Frage {st.session_state.question_index + 1} / {st.session_state.num_questions}")

# Wenn Quiz vorbei
if st.session_state.question_index >= st.session_state.num_questions:
    st.success(f"Quiz beendet! 🎉 Du hast {st.session_state.score} von {st.session_state.num_questions} Punkten erreicht.")
    if st.button("Neues Spiel starten"):
        st.session_state.score = 0
        st.session_state.question_index = 0
        st.session_state.answered = False
    st.stop()

# Neue Frage generieren
if not st.session_state.answered:
    countries = list(flags.keys())
    correct_country = random.choice(countries)
    st.session_state.correct_country = correct_country
    choices = random.sample(countries, k=4)
    if correct_country not in choices:
        choices[random.randrange(4)] = correct_country
    st.session_state.choices = choices

# Zeige Flagge
st.markdown(f"<h1 style='text-align:center; font-size:100px'>{flags[st.session_state.correct_country]}</h1>", unsafe_allow_html=True)
st.write("Welche Flagge ist das?")

# Antwortmöglichkeiten
cols = st.columns(2)
selected = None
for i, choice in enumerate(st.session_state.choices):
    with cols[i % 2]:
        if st.button(choice, disabled=st.session_state.answered):
            selected = choice

# Auswertung
if selected and not st.session_state.answered:
    st.session_state.answered = True
    if selected == st.session_state.correct_country:
        st.success("✅ Richtig!")
        st.session_state.score += 1
    else:
        st.error(f"❌ Falsch — richtig wäre **{st.session_state.correct_country}** gewesen.")
    st.session_state.question_index += 1

# Nächste Frage Button
if st.session_state.answered:
    if st.button("➡️ Nächste Frage"):
        st.session_state.answered = False
        st.experimental_rerun()

st.progress(st.session_state.question_index / st.session_state.num_questions)
