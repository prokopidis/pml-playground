import streamlit as st
from llm import get_active_model, query_llm

TITLE = "Ask mom"


def run(api_key: str, api_endpoint: str):
    """A Katsikaris, P Sakellariou"""
    st.header("Ask mom.")
    st.caption("A. Katsikaris, P. Sakellariou — Ask mom about your everyday problems.")
    st.write("Enter a question and the answer mood.")

    topic_input = st.text_area("Question", height=100)

    # number_of_excuses = st.slider("Χρονολογία:", 1930, 1990, 1950)

    mood = st.radio(
        "Mood",
        ["Disappointed", "Angry", "Very Angry", "Furious"],
        horizontal=True,
    )

    language = st.radio(
        "Output language",
        ["Greek", "English", "Mandarin Chinese"],
        horizontal=True,
    )

    if st.button("Generate Answer."):
        if not topic_input:
            st.warning("Please enter a topic first.")
            return

        final_prompt = (
            f"Answer this question '{topic_input}' like a parent. It must be a short monologue. "
            f"With {mood} mood. "
            f"Provide the answer in {language}."
        )

        with st.spinner(f"Consulting {get_active_model()}..."):
            result = query_llm(final_prompt, api_key, api_endpoint)

        st.subheader("Result")
        st.markdown(result)
