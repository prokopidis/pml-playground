# PML - Student Projects

Applications built by PML students with AI.

## Classes

* [2026](./years/2026/README.md) — Example templates included
* [2025](./years/2025/README.md) — 13 student-built modules

## Installation

<details>
<summary>Setup, running instructions, requirements, and project structure</summary>

1. **Clone or download** this repository
2. **Install dependencies** with [uv](https://docs.astral.sh/uv/):

   ```bash
   uv sync
   ```

3. **Configure credentials** in `.streamlit/secrets.toml` (optional; otherwise use manual mode in the sidebar):

   ```toml
   OPENAI_API_KEY = "your-api-key"
   OPENAI_BASE_URL = "https://your-openai-compatible-endpoint/v1"
   ```

### Running the Application

Start the Streamlit app:

```bash
uv run streamlit run streamlit_app.py
```

The app will open in your default browser at `http://localhost:8501`.

### Requirements

* Python >= 3.12
* uv
* streamlit >= 1.51.0
* openai >= 2.8.0

See [pyproject.toml](pyproject.toml) and [uv.lock](uv.lock) for complete dependencies.

### Project Structure

```
pml-playground/
├── streamlit_app.py          # Main application shell & year selector
├── llm.py                    # Shared OpenAI-compatible LLM client helper
├── assets/                   # Images and static media
│   └── logo.jpg              # 2025 class logo
├── years/
│   ├── 2025/
│   │   ├── README.md         # 2025 class documentation
│   │   └── projects.py       # 2025 student modules
│   └── 2026/
│       ├── README.md         # 2026 class documentation
│       └── projects.py       # 2026 student modules (empty)
├── pyproject.toml            # Project metadata & dependencies
├── uv.lock                   # Locked dependency versions
├── .python-version           # Python 3.12
├── .streamlit/
│   └── secrets.toml          # API credentials (gitignored)
└── README.md                 # This file
```

</details>
