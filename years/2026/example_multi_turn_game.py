import streamlit as st
from llm import chat_llm, get_active_model

TITLE = "Example: Multi-Turn Guessing Game"
STATE_KEY = "template_multi_turn_game_messages"
SYSTEM_PROMPT = (
    "You are hosting a 20-questions guessing game. "
    "Ask one clear yes/no question per turn to guess what the player is thinking of. "
    "When confident, make a final guess."
)


def run(api_key: str, api_endpoint: str):
    """Minimal multi-turn guessing game template using chat_llm."""
    st.header(TITLE)
    st.caption("Minimal multi-turn template — copy and adapt this file.")

    if STATE_KEY not in st.session_state:
        st.session_state[STATE_KEY] = [
            {"role": "system", "content": SYSTEM_PROMPT},
        ]

    if st.button("Reset"):
        st.session_state[STATE_KEY] = [
            {"role": "system", "content": SYSTEM_PROMPT},
        ]
        st.rerun()

    for msg in st.session_state[STATE_KEY]:
        if msg["role"] != "system":
            with st.chat_message(msg["role"]):
                st.markdown(msg["content"])

    if user_msg := st.chat_input("Say 'Start' or answer Yes / No..."):
        st.session_state[STATE_KEY].append({"role": "user", "content": user_msg})
        with st.chat_message("user"):
            st.markdown(user_msg)

        with st.chat_message("assistant"):
            with st.spinner(f"Consulting {get_active_model()}..."):
                reply = chat_llm(st.session_state[STATE_KEY], api_key, api_endpoint)
            st.markdown(reply)

        st.session_state[STATE_KEY].append({"role": "assistant", "content": reply})
