import streamlit as st
from llm import get_active_model, query_llm

TITLE = "Ονομαστική γιορτή"


def run(api_key: str, api_endpoint: str):
  """Example module."""
  st.header("Ονομαστική γιορτή")
  st.caption("Διώνη Γκουντή, Αλέξανδρος Κατσικάρης, Γιώργος Κιτσώνης")
  st.write("Enter a name.")

  religion = st.selectbox(
    "Religion",
    ["Eastern Orthodox", "Roman Catholic", "Lutheran"],
  )

  first_name = st.text_input("Enter your name")
  language = st.selectbox("Response Language", ["English", "Greek"])

  if st.button("Run"):
    if not first_name:
      st.warning("Please enter a name first.")
      return

    final_prompt = (
      f"Find the {religion} nameday(s) for the name '{first_name.strip()}'. "
      "If multiple dates exist, it depends on a movable feast, or it varies by country, note that briefly. "
      "If you are not certain of the exact date, say so instead of guessing. "
      f"Output in {language}."
    )

    with st.spinner(f"Consulting {get_active_model()}..."):
      result = query_llm(final_prompt, api_key, api_endpoint, temperature=0.2)

    st.subheader("Result")
    st.markdown(result)
