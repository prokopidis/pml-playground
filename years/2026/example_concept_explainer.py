import streamlit as st
from llm import DEFAULT_MODEL_NAME as MODEL_NAME, query_llm

TITLE = "Example: Concept Explainer"


def run(api_key: str, api_endpoint: str):
    """Example module adapted from the 2025 class."""
    st.header("Concept Explainer (Example)")
    st.caption("Example module from the 2025 class — use this file as a template.")
    st.write("Enter a complex topic and select an audience.")

    topic_input = st.text_area("Enter the concept to explain", height=100)

    complexity_level = st.selectbox(
        "Target Audience",
        ["Five-year-old", "High School Student", "University Professor"],
    )

    output_language = st.radio(
        "Output Language",
        ["English", "Greek"],
        horizontal=True,
    )

    if st.button("Generate Explanation"):
        if not topic_input:
            st.warning("Please enter a topic first.")
            return

        final_prompt = (
            f"Explain the concept of '{topic_input}' "
            f"specifically to a {complexity_level}. "
            f"Provide the explanation in {output_language}."
        )

        with st.spinner(f"Consulting {MODEL_NAME}..."):
            result = query_llm(final_prompt, api_key, api_endpoint)

        st.subheader("Result")
        st.markdown(result)
