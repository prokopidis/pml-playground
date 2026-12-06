# PML 2026 - Student Projects

## Modules

### Job Finder

* Δημήτρης Δούμας, Δημήτρης Κυριαζής, Συμεών-Ιωάννης Λαδόπουλος ([job_finder.py](./job_finder.py))

Suggests a career path in English or Greek based on hobbies, character traits, favorite school subjects, and expected yearly income.

### Feynman

* Βαλεντίνος Θεοφίλου

Physics concept Explainer and problem solver.

### Video-Game Suggestion

* Στέφανος Δομπρίδης, Σωτήρης Βλάχος

Video game suggestion system based on user preference.

### Fuel Price Predictor

* Γιώργο Μαμούδης Αλέξανδρος Ραφαήλ Τσιτίνης

8-day forecast system for fuel prices.

### Movie/TV-series Recommender system

* Δημήτρης Παρώνης, Γιώργος Παρώνης

Enter your preference and the system recommends a movie or tv series.

### Example: Concept Explainer

* Template: [example_concept_explainer.py](./example_concept_explainer.py)

Explain complex concepts tailored to a selected target audience (five-year-old, high school student, or university professor) in English or Greek, with TTS audio playback.

### Example: Coding Assistant

* Template: [example_coding_assistant.py](./example_coding_assistant.py)

Explain code, fix bugs, or generate code in English or Greek.

### Example: Guess My City

* Multi-turn city deduction with `matplotlib` & `seaborn`: [example_guess_my_city.py](./example_guess_my_city.py)

Supports Europe (default) and Greece (obscure towns). Computes exact Haversine distances and compass bearings in Python, renders a `seaborn` scatter radar after each turn, and uses `chat_llm()` for clues.

### Example: Multi-Turn Guessing Game

* Minimal multi-turn starter template: [example_multi_turn_game.py](./example_multi_turn_game.py)

Minimal 20-questions guessing game using `chat_llm()` and a namespaced `st.session_state` key.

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
