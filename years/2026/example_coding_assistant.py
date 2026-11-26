import streamlit as st
from llm import DEFAULT_MODEL_NAME as MODEL_NAME, query_llm

TITLE = "Example: Coding Assistant"


def run(api_key: str, api_endpoint: str):
    """Example module adapted from the 2025 class."""
    st.header("Coding Assistant (Example)")
    st.caption("Example module from the 2025 class — use this file as a template.")
    st.write("Explain code, fix bugs, or generate code.")

    mode = st.selectbox(
        "Task",
        ["Explain Code", "Fix Bugs", "Generate"],
    )

    user_input = st.text_area("Input Code / Description", height=220)
    language = st.selectbox("Response Language", ["English", "Greek"])

    if st.button("Run"):
        if not user_input:
            st.warning("Please enter code.")
            return

        if mode == "Explain Code":
            prompt = (
                f"Explain the following code step by step. Output in {language}.\n\n"
                f"--- CODE START ---\n{user_input}\n--- CODE END ---"
            )
        elif mode == "Fix Bugs":
            prompt = (
                f"Identify all bugs in the following code and propose corrected code. "
                f"Output in {language}.\n\n"
                f"--- CODE START ---\n{user_input}\n--- CODE END ---"
            )
        else:
            prompt = (
                f"Generate a complete, correct piece of code based on the following description. "
                f"Output in {language}.\n\n"
                f"Description:\n{user_input}"
            )

        with st.spinner(f"Consulting {MODEL_NAME}..."):
            result = query_llm(prompt, api_key, api_endpoint)

        st.subheader("Result")
        st.markdown(result)
