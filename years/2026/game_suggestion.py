# Στέφανος Δομπρίδης, Σωτήρης Βλάχος

import asyncio
import edge_tts
import streamlit as st
from llm import get_active_model, query_llm

TITLE = "Video-Game Suggestion"
VOICES = {
    "English": "en-US-AriaNeural",
    "Greek": "el-GR-AthinaNeural",
}


async def _synthesize_mp3(text: str, voice: str) -> bytes:
    """Synthesize text to MP3 bytes using edge-tts."""
    communicate = edge_tts.Communicate(text, voice)
    chunks = []
    async for chunk in communicate.stream():
        if chunk["type"] == "audio":
            chunks.append(chunk["data"])
    return b"".join(chunks)


def run(api_key: str, api_endpoint: str):
    """Example module adapted from the 2026 class with text-to-speech playback."""
    st.header("Video-Game Suggestion")
    st.caption("Stefanos Dompridis, Sotiris Vlachos")
    st.write("Fill in the gaps below to get a game suggestion based on your preferences.")

    

    budget = st.slider("Budget (€)", 5,150,20, step=5, help="Set the budget for the game suggestion in euros.")

    selected_categories = st.multiselect("Select the category you prefer", ["Action", 
                                                               "Adventure", 
                                                               "Role-Playing", 
                                                               "Shooter", "Strategy", 
                                                               "Simulation", 
                                                               "Sports/Racing", 
                                                               "Puzzle"],               default=["Action"], help="Choose one or more categories for the game suggestion.")
    
    
    console=st.radio("Select the console you prefer", ["PC", "PlayStation", "Xbox", "Nintendo Switch"], horizontal=True, help="Choose the console for the game suggestion.")
    
    playmode=st.radio("Select the play mode you prefer", ["Single-player", "Multiplayer", "Co-op"], horizontal=True, help="Choose the play mode for the game suggestion.")
    
    mood=st.multiselect("Select the mood you prefer", ["Immersive", "Competitive", "Relaxing", "Action-packed"], default=["Relaxing"], help="Choose one or more moods for the game suggestion.")

    topic_input = st.text_area("(Optional) Describe your ideal game", placeholder="I want an open-world game with a great story, realistic graphics and satisfying combat...",height=100)
    
    output_language = st.radio(
            "Output Language",
            ["English", "Greek"],
            horizontal=True,
        )
    


    if st.button("Suggest me a game"):

        final_prompt = f"""
            You are an expert video-game recommendation assistant.

            Your job is to recommend the best video game based on the user's preferences.

            USER PREFERENCES:
            - Budget: up to €{budget}
            - Preferred genres: {selected_categories if selected_categories else "No preference"}
            - Platform: {console}
            - Play mode: {playmode}
            - Preferred moods: {mood if mood else "No preference"}
            - Additional preferences (use more weight): {topic_input if topic_input.strip() else "None"}

            INSTRUCTIONS:
            1. Recommend ONE game that best matches the user's preferences.
            2. The game must be compatible with the selected platform.
            3. Respect the user's budget. Do not recommend a game that exceeds it.
            4. Prioritize the user's written preferences over generic recommendations.
            5. Explain why this game is a good match.
            6. Describe its gameplay, story, and overall experience.
            7. Mention any important disadvantages or reasons the user might not like it.
            8. If you are uncertain about its price or availability, clearly say so instead of inventing information.
            

            RESPONSE FORMAT:
            -- Game Title

            -- Price:
            Provide an approximate price or say that it depends on the store/sale.

            -- Overview:
            Briefly explain the game and its story without major spoilers.

            -- Gameplay:
            Describe what the player actually does.

            -- Why it matches:
            Explain how it fits the user's preferences.

            -- Things to consider:
            Mention possible disadvantages.

            Keep the response engaging, clear and well-organized.
            Respond entirely in {output_language}.
            """

        with st.spinner(f"Consulting {get_active_model()}..."):
            result = query_llm(final_prompt, api_key, api_endpoint)

        st.subheader("Your Game Recommendation")
        st.markdown(result)

        try:
            with st.spinner("Generating audio..."):
                audio_bytes = asyncio.run(_synthesize_mp3(result, VOICES[output_language]))
            st.audio(audio_bytes, format="audio/mp3")
        except Exception as e:
            st.warning(f"Audio generation failed: {e}")