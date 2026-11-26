import base64
import importlib.util
import logging
import os
from pathlib import Path
import streamlit as st
from llm import AVAILABLE_MODELS

logging.basicConfig(format='%(asctime)s - %(message)s', level=logging.INFO)
logger = logging.getLogger(__name__)

YEARS_DIR = Path(__file__).parent / "years"
AVAILABLE_YEARS = ["2026", "2025"]


def load_year(year: str) -> tuple[dict, dict]:
    """Load PROJECTS and BRANDING mappings for a given class year."""
    module_path = YEARS_DIR / year / "projects.py"
    spec = importlib.util.spec_from_file_location(f"years_{year}_projects", module_path)
    if spec is None or spec.loader is None:
        return {}, {}
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return getattr(module, "PROJECTS", {}), getattr(module, "BRANDING", {})


def load_credentials() -> tuple[str, str, bool]:
    """Load API key and base URL from st.secrets or environment variables."""
    if "OPENAI_API_KEY" in st.secrets and "OPENAI_BASE_URL" in st.secrets:
        return st.secrets["OPENAI_API_KEY"], st.secrets["OPENAI_BASE_URL"], True

    if "LLM_CREDENTIALS" in st.secrets:
        try:
            return (
                st.secrets["LLM_CREDENTIALS"]["API_KEY"],
                st.secrets["LLM_CREDENTIALS"]["API_ENDPOINT"],
                True,
            )
        except KeyError:
            logger.warning("Secrets found under LLM_CREDENTIALS but keys are missing.")

    env_key = os.environ.get("OPENAI_API_KEY", "")
    env_url = os.environ.get("OPENAI_BASE_URL", "")
    if env_key and env_url:
        return env_key, env_url, True

    return "", "", False


def main():
    st.set_page_config(
        page_title="PML Student Projects",
        layout="wide",
    )

    # Retrieve Secrets
    actual_api_key, actual_endpoint, credentials_loaded = load_credentials()

    with st.sidebar:
        branding_container = st.container()
        st.divider()
        app_container = st.container()
        st.divider()

        # --- CONFIGURATION (Expandable) ---
        with st.expander("Configuration", expanded=not credentials_loaded):
            st.selectbox(
                "Select Model",
                AVAILABLE_MODELS,
                key="selected_model",
            )

            selected_year = st.selectbox("Select Year", AVAILABLE_YEARS)
            project_modules, branding = load_year(selected_year)

            if credentials_loaded:
                st.success("Credentials loaded from Secrets.")
            else:
                st.info("Running in manual mode.")

            key_for_display = "••••••••••••••••" if credentials_loaded else ""
            endpoint_for_display = actual_endpoint if credentials_loaded else ""

            api_key_input = st.text_input(
                "LLM API Key",
                value=key_for_display,
                type="password",
                disabled=credentials_loaded,
                help="Loaded from st.secrets" if credentials_loaded else "Enter key",
            )

            endpoint_input = st.text_input(
                "LLM Endpoint URL",
                value=endpoint_for_display,
                disabled=credentials_loaded,
                help="Loaded from st.secrets" if credentials_loaded else "Enter endpoint",
            )

        with branding_container:
            st.title(branding.get("title", f"PML {selected_year}"))

            logo_file = branding.get("logo")
            target_url = branding.get("url")

            if logo_file:
                logo_path = Path(logo_file)
                if logo_path.exists():
                    try:
                        with open(logo_path, "rb") as f:
                            img_bytes = f.read()
                        encoded = base64.b64encode(img_bytes).decode()

                        if target_url:
                            html_code = f'''
                                <a href="{target_url}" target="_blank">
                                    <img src="data:image/jpeg;base64,{encoded}" width="150" style="margin-top: 10px; margin-bottom: 10px;">
                                </a>
                            '''
                        else:
                            html_code = f'''
                                <img src="data:image/jpeg;base64,{encoded}" width="150" style="margin-top: 10px; margin-bottom: 10px;">
                            '''
                        st.markdown(html_code, unsafe_allow_html=True)
                    except Exception as e:
                        logger.error(f"Failed to process logo image: {e}")

            if target_url:
                st.markdown(f"[{target_url}]({target_url})")

        with app_container:
            st.subheader("Select App")
            if project_modules:
                selection = st.radio("Available Apps:", list(project_modules.keys()))
            else:
                selection = None
                st.info(f"No projects available for {selected_year} yet.")

    final_key = actual_api_key if credentials_loaded else api_key_input
    final_endpoint = actual_endpoint if credentials_loaded else endpoint_input

    if selection and selection in project_modules:
        try:
            project_modules[selection](final_key, final_endpoint)
        except Exception as e:
            st.error(f"An error occurred: {e}")
    elif not project_modules:
        st.header(f"PML {selected_year}")
        st.info(f"No student projects have been added for {selected_year} yet.")


if __name__ == "__main__":
    main()
