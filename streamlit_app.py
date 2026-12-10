import base64
import importlib.util
import logging
import os
from pathlib import Path
import streamlit as st
from llm import AVAILABLE_MODELS

logging.basicConfig(format="%(asctime)s - %(message)s", level=logging.INFO)
logger = logging.getLogger(__name__)

YEARS_DIR = Path(__file__).parent / "years"
AVAILABLE_YEARS = ["2026", "2025"]

HAU_LOGO = "https://siteresources.blob.core.windows.net/siteresourcescontainer/hauportal/media/root/settings/footer/logo.svg"
LATSIS_LOGO = "https://www.protovoulia21.gr/wp-content/uploads/2019/11/idryma-latsi-GR.png"
PHAROS_LOGO = "https://www.pharos-aifactory.eu/wp-content/uploads/2024/05/2026-PHAROS_LOGOS_SUDTITLE.png"
ILSP_LOGO = "https://www.ilsp.gr/wp-content/uploads/2026/07/AthenaRC_ILSP_Logo_EN_Standard_Colour.png"

PROGRAM_URL = "https://www.hau.gr/el-gr/training/news/2025/11/programmatizontas-to-avrio"
PHAROS_URL = "https://www.pharos-aifactory.eu/"
ILSP_URL = "https://www.ilsp.gr/"


def load_year(year: str) -> tuple[dict, dict]:
    """Load PROJECTS and BRANDING mappings for a given class year."""
    module_path = YEARS_DIR / year / "projects.py"
    if not module_path.exists():
        return {}, {}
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


def inject_styles():
    st.markdown(
        """
        <style>
        .main-header {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 1.5rem;
            background: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-bottom: 4px solid #002B5C;
            border-radius: 14px;
            padding: 1rem 1.75rem;
            margin-bottom: 1.5rem;
            box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
            overflow: hidden;
        }
        .header-logo-left img {
            height: 60px;
            width: auto;
            object-fit: contain;
        }
        .header-logo-right img {
            height: 200px;
            width: auto;
            object-fit: contain;
            margin: -34px -12px;
        }
        .header-center {
            text-align: center;
            flex: 1;
        }
        .header-title {
            margin: 0;
            font-size: 1.5rem;
            font-weight: 700;
            color: #002B5C;
            line-height: 1.25;
        }
        .header-title a {
            color: #002B5C !important;
            text-decoration: none;
        }
        .header-title a:hover {
            text-decoration: underline;
        }
        .app-footer {
            display: flex;
            align-items: center;
            justify-content: center;
            flex-wrap: wrap;
            gap: 1.5rem;
            background: #F8FAFC;
            border: 1px solid #E2E8F0;
            border-radius: 12px;
            padding: 0.85rem 1.5rem;
            margin-top: 2.5rem;
        }
        .footer-logos {
            display: flex;
            align-items: center;
            gap: 1.5rem;
            flex-wrap: wrap;
        }
        .footer-logos img {
            height: 36px;
            max-width: 165px;
            width: auto;
            object-fit: contain;
        }
        .footer-divider {
            width: 1px;
            height: 26px;
            background: #CBD5E1;
        }
        .footer-powered {
            font-size: 0.88rem;
            color: #334155;
            font-weight: 500;
        }
        .footer-powered strong {
            color: #002B5C;
        }
        @media (max-width: 768px) {
            .main-header {
                flex-direction: column;
                text-align: center;
            }
            .header-logo-right img {
                margin: 0;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_header():
    st.markdown(
        f"""
        <div class="main-header">
            <div class="header-logo-left">
                <a href="{PROGRAM_URL}" target="_blank" rel="noopener noreferrer">
                    <img src="{HAU_LOGO}" alt="Hellenic American Union" />
                </a>
            </div>
            <div class="header-center">
                <h1 class="header-title">
                    <a href="{PROGRAM_URL}" target="_blank" rel="noopener noreferrer">
                        PML Student Projects
                    </a>
                </h1>
            </div>
            <div class="header-logo-right">
                <img src="{LATSIS_LOGO}" alt="John S. Latsis Public Benefit Foundation" />
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_footer():
    models_text = " + ".join(f"<strong>{m}</strong>" for m in AVAILABLE_MODELS)
    st.markdown(
        f"""
        <div class="app-footer">
            <div class="footer-logos">
                <a href="{PHAROS_URL}" target="_blank" rel="noopener noreferrer">
                    <img src="{PHAROS_LOGO}" alt="Pharos Greek AI Factory" />
                </a>
            </div>
            <div class="footer-divider"></div>
            <div class="footer-powered">
                Powered by {models_text}
            </div>
            <div class="footer-divider"></div>
            <div class="footer-logos">
                <a href="{ILSP_URL}" target="_blank" rel="noopener noreferrer">
                    <img src="{ILSP_LOGO}" alt="Athena R.C. / ILSP" />
                </a>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def main():
    st.set_page_config(
        page_title="PML Student Projects",
        layout="wide",
    )
    inject_styles()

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
                selection = st.radio(
                    "Available Apps:",
                    list(project_modules.keys()),
                    key=f"selected_app_{selected_year}",
                    label_visibility="collapsed",
                )
            else:
                selection = None
                st.info(f"No projects available for {selected_year} yet.")

    final_key = actual_api_key if credentials_loaded else api_key_input
    final_endpoint = actual_endpoint if credentials_loaded else endpoint_input

    render_header()

    if selection and selection in project_modules:
        try:
            project_modules[selection](final_key, final_endpoint)
        except Exception as e:
            st.error(f"An error occurred: {e}")
    elif not project_modules:
        st.header(f"PML {selected_year}")
        st.info(f"No student projects have been added for {selected_year} yet.")

    render_footer()


if __name__ == "__main__":
    main()
