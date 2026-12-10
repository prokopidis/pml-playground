# PML 2026 - Student Projects

## Modules

### Job Finder

* Δημήτρης Δούμας, Δημήτρης Κυριαζής, Συμεών-Ιωάννης Λαδόπουλος ([job_finder.py](./job_finder.py))

Suggests a career path in English or Greek based on hobbies, character traits, favorite school subjects, and expected yearly income.

### Feynman

* Βαλεντίνος Θεοφίλου ([Feynman.py](./Feynman.py))

Physics concept Explainer and problem solver.

### Video-Game Suggestion

* Στέφανος Δομπρίδης, Σωτήρης Βλάχος ([game_suggestion.py](./game_suggestion.py))

Video game suggestion system based on user preference.

### Fuel Price Predictor

* Γιώργος Μαμούδης, Αλέξανδρος Ραφαήλ Τσιτίνης ([fuel_price_predictor.py](./fuel_price_predictor.py))

8-day forecast system for fuel prices.

### Movie/TV-series Recommender system

* Δημήτρης Παρώνης, Γιώργος Παρώνης ([movie_recommended.py](./movie_recommended.py))

Enter your preference and the system recommends a movie or tv series.

### Ονομαστική γιορτή

* Διώνη Γκουντή, Αλέξανδρος Κατσικάρης, Γιώργος Κιτσώνης ([name_days.py](./name_days.py))

Find the nameday of a given name by religious tradition (Eastern Orthodox, Roman Catholic, Lutheran) in English or Greek.

### Ask mom

* Αλέξανδρος Κατσικάρης, Παναγιώτης Σακελλαρίου ([ask_mom.py](./ask_mom.py))

Answers everyday questions as a short parental monologue in a chosen mood and language (Greek, English, or Mandarin Chinese).

### Find the character

* Παναγιώτης Σακελλαρίου ([find_the_character.py](./find_the_character.py))

Multi-turn 5-questions guessing game where the LLM guesses a Lord of the Rings character in English or Greek.

## Adding Projects

1. Create a new file in `years/2026/` (e.g., `years/2026/my_app.py`). Do not edit `projects.py`.
2. Define `TITLE` and `run(api_key: str, api_endpoint: str)` in your file:

   ```python
   import streamlit as st
   from llm import query_llm

   TITLE = "My App"

   def run(api_key: str, api_endpoint: str):
       st.header(TITLE)
       ...
   ```
3. Document the module and its contributors in this file.
