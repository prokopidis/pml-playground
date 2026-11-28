import asyncio
import edge_tts
import streamlit as st
from llm import get_active_model, query_llm

TITLE = "Example: Concept Explainer"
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
    """Example module adapted from the 2025 class with text-to-speech playback."""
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

    temperature = st.slider("Creativity", 0.0, 1.0, 0.4, 0.1)

    if st.button("Generate Explanation"):
        if not topic_input:
            st.warning("Please enter a topic first.")
            return

        final_prompt = (
            f"Explain the concept of '{topic_input}' "
            f"specifically to a {complexity_level}. "
            f"Provide the explanation in {output_language}."
        )

        with st.spinner(f"Consulting {get_active_model()}..."):
            result = query_llm(final_prompt, api_key, api_endpoint, temperature=temperature)

        st.subheader("Result")
        st.markdown(result)

        with st.spinner("Generating audio..."):
            audio_bytes = asyncio.run(_synthesize_mp3(result, VOICES[output_language]))
        st.audio(audio_bytes, format="audio/mp3")
