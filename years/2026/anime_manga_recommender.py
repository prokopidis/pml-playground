import streamlit as st
from llm import DEFAULT_MODEL_NAME as MODEL_NAME, query_llm

TITLE = "Anime-Manga Recommender"


def run(api_key: str, api_endpoint: str):
    """Example module."""
    st.header("Anime-Manga Recommender")
    st.caption(" Ραφαήλ Φίλιππος Βαφιάς: Find a new series to watch or new books to read...")

    mode = st.selectbox(
        "Recommend",
        ["Anime", "Manga", "Manhwa"],
    )
    sort = st.selectbox(
        "Sort by (TopToBottom)",
        ["Popularity", "Rating", "Length"]
    )
    user_input = st.text_area("Input genre/specifics of said content you are looking for.", height=220)
    language = st.selectbox("Respond In?", ["English", "Greek"])

    if st.button("Run"):
        if not user_input:
            st.warning("Invalid Input.")
            return

        if mode == "Anime":
            prompt = (
                f"Give Anime recommendations based on the user's description"
                f"Sorting it, Top To Bottom via {sort}"
                f"Output in {language}.\n\n"
                f"--- CODE START ---\n{user_input}\n--- CODE END ---"
            )
        elif mode == "Manga":
            prompt = (
                f"Give Manga recommendations based on the user's description"
                f"Sorting it, Top To Bottom via {sort}"
                f"Output in {language}.\n\n"
                f"--- CODE START ---\n{user_input}\n--- CODE END ---"
            )
        else:
            prompt = (
                f"Give Manhwa recommendations based on the user's description"
                f"Sorting it, Top To Bottom via {sort}"
                f"Output in {language}.\n\n"
                f"--- CODE START ---\n{user_input}\n--- CODE END ---"
            )
        with st.spinner(f"Consulting {MODEL_NAME}..."):
            result = query_llm(prompt, api_key, api_endpoint)
        st.markdown(result)
