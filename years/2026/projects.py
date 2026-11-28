import importlib.util
import logging
from pathlib import Path
import streamlit as st

logger = logging.getLogger(__name__)

BRANDING = {
    "title": "PML 2026 students playing with AI",
}


def _make_error_view(filename: str, error: Exception | str):
    """Return a fallback view function that reports a module load error."""
    def _render_error(_api_key: str, _api_endpoint: str):
        st.error(f"Failed to load `{filename}`: {error}")
    return _render_error


def _discover_projects() -> dict:
    """Auto-discover student project modules in this directory with load isolation."""
    entries: list[tuple[tuple[int, str], str, object]] = []
    year_dir = Path(__file__).parent

    for path in sorted(year_dir.glob("*.py")):
        if path.name == "projects.py" or path.name.startswith("_"):
            continue

        is_example = path.name.startswith("example_")
        try:
            spec = importlib.util.spec_from_file_location(f"years_2026_{path.stem}", path)
            if spec is None or spec.loader is None:
                raise ImportError(f"Could not create module spec for {path.name}")
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)

            title = getattr(module, "TITLE", None)
            run_fn = getattr(module, "run", None)
            if not isinstance(title, str) or not title.strip():
                raise ValueError("Missing non-empty `TITLE` string.")
            if not callable(run_fn):
                raise ValueError("Missing callable `run(api_key, api_endpoint)`.")

            group = 0 if title == "Job Finder" else (2 if is_example or title.startswith("Example:") else 1)
            entries.append(((group, path.stem.lower()), title, run_fn))
        except Exception as e:
            logger.exception(f"Failed to load 2026 module {path.name}: {e}")
            group = 2 if is_example else 1
            entries.append(((group, path.stem.lower()), f"{path.stem} (error)", _make_error_view(path.name, e)))

    entries.sort(key=lambda item: item[0])
    return {title: fn for _, title, fn in entries}


PROJECTS = _discover_projects()
