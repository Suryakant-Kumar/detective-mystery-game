import streamlit as st
import random
from cases import get_cases

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="Detective Files",
    page_icon="🕵️‍♂️",
    layout="wide"
)

# -----------------------------
# INIT SESSION STATE
# -----------------------------
if "data" not in st.session_state:
    st.session_state.data = get_cases()
    st.session_state.suspects = st.session_state.data["suspects"]
    st.session_state.murderer = random.randint(0, len(st.session_state.suspects)-1)
    st.session_state.clues = []
    st.session_state.attempts = 0

case = st.session_state.data
suspects = st.session_state.suspects

# -----------------------------
# NETFLIX STYLE CSS
# -----------------------------
st.markdown("""
<style>

body {
    background-color: #0b0b0b;
    color: white;
}

.title {
    font-size: 50px;
    font-weight: 900;
    color: #e50914;
    text-align: center;
}

.subtitle {
    text-align: center;
    color: #aaa;
    margin-bottom: 20px;
}

.section {
    font-size: 22px;
    font-weight: bold;
    margin-top: 20px;
    color: white;
}

.card {
    background-color: #181818;
    padding: 15px;
    border-radius: 10px;
    margin: 10px;
    border: 1px solid #333;
    transition: 0.3s;
}

.card:hover {
    border: 1px solid #e50914;
    transform: scale(1.03);
}

.clue {
    background-color: #111;
    padding: 10px;
    border-left: 3px solid #e50914;
    margin: 5px 0;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# HEADER
# -----------------------------
st.markdown("<div class='title'>🕵️ DETECTIVE FILES</div>", unsafe_allow_html=True)
st.markdown(f"<div class='subtitle'>Case: {case['crime']}</div>", unsafe_allow_html=True)

# -----------------------------
# SUSPECTS (NETFLIX CARDS)
# -----------------------------
st.markdown("<div class='section'>👥 Suspects</div>", unsafe_allow_html=True)

cols = st.columns(3)

for i, s in enumerate(suspects):
    with cols[i]:
        st.markdown(f"""
        <div class='card'>
            <h3>{s['name']}</h3>
            <p>🧠 {s['alibi']}</p>
        </div>
        """, unsafe_allow_html=True)

# -----------------------------
# INTERROGATION
# -----------------------------
st.markdown("<div class='section'>🕵️ Interrogation</div>", unsafe_allow_html=True)

suspect_names = [s["name"] for s in suspects]
choice = st.selectbox("Select suspect", suspect_names)

if st.button("Interrogate"):
    idx = suspect_names.index(choice)
    s = suspects[idx]

    st.session_state.attempts += 1

    st.info(f"Alibi: {s['alibi']}")

    if s["clue"] not in st.session_state.clues:
        st.session_state.clues.append(s["clue"])
        st.success(f"💡 New Clue: {s['clue']}")
    else:
        st.warning("Clue already found")

# -----------------------------
# INVESTIGATION BOARD
# -----------------------------
st.markdown("<div class='section'>📌 Investigation Board</div>", unsafe_allow_html=True)

if not st.session_state.clues:
    st.warning("No clues found yet...")
else:
    for c in st.session_state.clues:
        st.markdown(f"<div class='clue'>🔎 {c}</div>", unsafe_allow_html=True)

# -----------------------------
# ACCUSATION
# -----------------------------
st.markdown("<div class='section'>⚖️ Final Accusation</div>", unsafe_allow_html=True)

accuse = st.selectbox("Who is the culprit?", suspect_names)

if st.button("Solve Case"):
    idx = suspect_names.index(accuse)

    if idx == st.session_state.murderer:
        st.success("🎉 CASE SOLVED!")
        score = max(0, 100 - st.session_state.attempts * 10)
        st.balloons()
        st.markdown(f"🏆 Detective Score: {score}")
    else:
        st.error("❌ Wrong accusation!")
        st.markdown(f"💀 Real culprit: {suspects[st.session_state.murderer]['name']}")

# -----------------------------
# NEW CASE BUTTON
# -----------------------------
if st.button("🔄 New Case"):
    st.session_state.data = get_cases()
    st.session_state.suspects = st.session_state.data["suspects"]
    st.session_state.murderer = random.randint(0, len(st.session_state.suspects)-1)
    st.session_state.clues = []
    st.session_state.attempts = 0
    st.rerun()