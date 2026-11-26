import logging
import streamlit as st
from openai import OpenAI, OpenAIError

logger = logging.getLogger(__name__)

DEFAULT_MODEL_NAME = "phos-m3-14b"
AVAILABLE_MODELS = ["phos-m3-14b", "krikri-8b"]


def get_active_model() -> str:
    """Return the model selected in Streamlit session state, or the default."""
    return st.session_state.get("selected_model", DEFAULT_MODEL_NAME)


def query_llm(
    prompt: str,
    api_key: str,
    api_endpoint: str,
    model_name: str | None = None,
) -> str:
    """Execute a chat completion request against an OpenAI-compatible LLM endpoint."""
    if not api_key:
        return "Error: API Key is missing. Please configure the application."

    if not api_endpoint:
        return "Error: API Endpoint is missing."

    resolved_model = model_name or get_active_model()

    try:
        client = OpenAI(
            api_key=api_key,
            base_url=api_endpoint,
        )

        logger.info(f"Sending request to {api_endpoint} using model {resolved_model}")

        response = client.chat.completions.create(
            model=resolved_model,
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=500,
        )

        return response.choices[0].message.content

    except OpenAIError as e:
        logger.error(f"OpenAI API Error: {e}")
        return f"API Error: {str(e)}"
    except Exception as e:
        logger.error(f"General Error: {e}")
        return f"An unexpected error occurred: {str(e)}"
