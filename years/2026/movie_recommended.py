# Δημήτρης Παρώνης, Γιώργος Παρώνης.

import streamlit as st
from llm import get_active_model, query_llm

TITLE = "Movie Recommendations"


def run(api_key: str, api_endpoint: str):
    st.header(TITLE)
    st.caption("Δημήτρης Παρώνης, Γιώργος Παρώνης")
    st.write("-----------------------------------------------------")

    language = st.selectbox("Response Language", ["English", "Greek"])

    mode = st.selectbox(
        "What do you want to see",
        ["TV Series", "Movie"],
    )

    movie_runtime = ["60' - 120'", "120' - 180'", "More than 180'"]
    series_runtime = ['1 season', '1 - 4 seasons', '4+ seasons']


    if mode == "Movie":
                runtime = st.selectbox('Runtime',
                            movie_runtime)
                award = st.selectbox("Has won an Oscar award.",
                                ['Yes', 'No']  )    
    elif mode == 'TV Series':
        runtime = st.selectbox('Seasons',
                    series_runtime)
        award = st.selectbox("Has won an Emmy award.",
                        ['Yes', 'No']  )


    year = st.selectbox('Release decade',
                        ['1960s','1970s','1980s','1990s','2000s','2010s','2020s'])


    genre = st.selectbox('Genre',
                        ['Action / Adventure','Comedy', 'Drama', 'Fantasy', 'Crime','Sci-fi','Other'])

    
    user_input = st.text_area("Describe any other preferences", height=220)



    if st.button("Run"):
        if not user_input:
            st.warning("PLease submit more details")
            return


        if mode == "Movie":
            prompt = (
                f"Recommend a movie based on these preferences: '{user_input}'. "
                f"Runtime: {runtime} minutes, release decade: {year}, genre: {genre}, won an Oscar: {award}. "
                f"Do not mention the number or year of awards. Output in {language}."
            )
        elif mode == 'TV Series':
            prompt = (
                f"Recommend a TV series based on these preferences: '{user_input}'. "
                f"Length: {runtime}, release decade: {year}, genre: {genre}, won an Emmy: {award}. "
                f"Do not mention the number or year of awards. Output in {language}."
            )

        with st.spinner(f"Consulting {get_active_model()}..."):
            result = query_llm(prompt, api_key, api_endpoint)

        st.subheader("Result")
        st.markdown(result)