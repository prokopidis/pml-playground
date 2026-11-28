import streamlit as st
from llm import DEFAULT_MODEL_NAME as MODEL_NAME, query_llm

TITLE = "Job Finder"

# Δούμας Δημήτρης
# Κυριαζής Δημήτρης
# Λαδόπουλος Συμεών-Ιωάννης


def run(api_key: str, api_endpoint: str):
    """Example module."""
    st.header("Job Finder")
    st.caption("Δημήτρης Δούμας, Δημήτρης Κυριαζής, Συμεών-Ιωάννης Λαδόπουλος")

    # target_audience = st.selectbox(
    #     "Target Audience (years)",
    #     ["10-18", "18-25", "25-35", "35-50"],
    # )

    hobbies = st.text_area("Hobbies", height=50)

    character = st.multiselect(
        "Character",
        ["Kind", "Brave", "Loyal", "Patient", "Responsible", "Creative", "Cheerful", "Helpful", "Social"],
        default="Kind",
    )

    favorite_subjects = st.multiselect(
        "Favorite Subjects",
        [
            "Maths", "Physics", "Biology", "Chemistry", "Physical Education", "Language",
            "History", "Social Studies", "Geography", "Art", "Music", "Computer Science",
            "Marketing", "Foreign Languages", "Philosophy", "Psychology", "Sociology", "Religious Studies",
        ],
        default="Maths",
    )

    yearly_income = st.slider("Yearly Income(€)", max_value=1000000, min_value=10000, step=25000)

    output_language = st.radio(
        "Output Language",
        ["English", "Greek"],
        horizontal=True,
    )

    if st.button("Find me a job!"):
        if not hobbies:
            st.warning("Please enter a hobby first.")
            return

        final_prompt = (
            f"Find me a job for a person whose favourite school subjects are {str(favorite_subjects)}. "
            f"The person's character is {str(character)}. "
            f"The expected yearly income is {str(yearly_income)}. "
            f"The person's favourite hobbies are: '{str(hobbies)}' "
            f"Provide the explanation in {output_language}."
        )

        with st.spinner(f"Consulting {MODEL_NAME}..."):
            result = query_llm(final_prompt, api_key, api_endpoint)

        st.subheader("Result")
        st.markdown(result)
