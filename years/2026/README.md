# PML 2026 - Student Projects

## Modules

### Example: Concept Explainer

* Example template (adapted from the 2025 class): [example_concept_explainer.py](./example_concept_explainer.py)

Explain complex concepts tailored to a selected target audience (five-year-old, high school student, or university professor) in English or Greek.

### Example: Coding Assistant

* Example template (adapted from the 2025 class): [example_coding_assistant.py](./example_coding_assistant.py)

Explain code, fix bugs, or generate code in English or Greek.

## Adding Projects

1. Create a new file in `years/2026/` (e.g., `years/2026/my_app.py`). Do not edit `projects.py`.
2. Define `TITLE` and `run(api_key: str, api_endpoint: str)` in your file (see [example_concept_explainer.py](./example_concept_explainer.py)):

   ```python
   import streamlit as st
   from llm import query_llm

   TITLE = "My App"

   def run(api_key: str, api_endpoint: str):
       st.header(TITLE)
       ...
   ```

3. Document the module and its contributors in this file.
