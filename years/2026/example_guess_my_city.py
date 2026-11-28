import math
import random
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import streamlit as st
from llm import chat_llm, get_active_model

TITLE = "Example: Guess My City"
STATE_KEY = "example_guess_my_city_state"
MAX_TURNS = 7

GREECE_OBSCURE_TOWNS: dict[str, tuple[float, float]] = {
    "Kastoria": (40.5193, 21.2687),
    "Naousa": (40.6294, 22.0681),
    "Gytheio": (36.7611, 22.5644),
    "Metsovo": (39.7697, 21.1822),
    "Edessa": (40.8025, 22.0475),
    "Nafpaktos": (38.3917, 21.8275),
    "Xanthi": (41.1350, 24.8880),
    "Florina": (40.7820, 21.4098),
    "Karditsa": (39.3650, 21.9214),
    "Preveza": (38.9593, 20.7517),
    "Grevena": (40.0846, 21.4274),
    "Karpenisi": (38.9167, 21.7947),
    "Sparti": (37.0745, 22.4303),
    "Nafplio": (37.5673, 22.8016),
    "Orestiada": (41.5036, 26.5297),
}

EUROPEAN_CITIES: dict[str, tuple[float, float]] = {
    "Athens": (37.9838, 23.7275),
    "Thessaloniki": (40.6401, 22.9444),
    "Rome": (41.9028, 12.4964),
    "Milan": (45.4642, 9.1900),
    "Paris": (48.8566, 2.3522),
    "Lyon": (45.7640, 4.8357),
    "Madrid": (40.4168, -3.7038),
    "Barcelona": (41.3874, 2.1686),
    "Lisbon": (38.7223, -9.1393),
    "London": (51.5072, -0.1276),
    "Dublin": (53.3498, -6.2603),
    "Amsterdam": (52.3676, 4.9041),
    "Brussels": (50.8503, 4.3517),
    "Berlin": (52.5200, 13.4050),
    "Munich": (48.1351, 11.5820),
    "Zurich": (47.3769, 8.5417),
    "Vienna": (48.2082, 16.3738),
    "Prague": (50.0755, 14.4378),
    "Warsaw": (52.2297, 21.0122),
    "Budapest": (47.4979, 19.0402),
    "Bucharest": (44.4268, 26.1025),
    "Sofia": (42.6977, 23.3219),
    "Zagreb": (45.8150, 15.9819),
    "Belgrade": (44.7866, 20.4489),
    "Stockholm": (59.3293, 18.0686),
    "Oslo": (59.9139, 10.7522),
    "Copenhagen": (55.6761, 12.5683),
    "Helsinki": (60.1699, 24.9384),
    "Reykjavik": (64.1466, -21.9426),
}

REGIONS: dict[str, dict] = {
    "Europe": {
        "cities": EUROPEAN_CITIES,
        "xlim": (-24.0, 30.0),
        "ylim": (34.0, 67.0),
        "label": "European cities",
    },
    "Greece — Obscure Towns": {
        "cities": GREECE_OBSCURE_TOWNS,
        "xlim": (19.0, 29.0),
        "ylim": (34.5, 42.0),
        "label": "Greek towns",
    },
}


def haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Compute great-circle distance in kilometers between two coordinates."""
    r = 6371.0
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lon2 - lon1)
    a = math.sin(dphi / 2) ** 2 + math.cos(phi1) * math.cos(phi2) * math.sin(dlambda / 2) ** 2
    return 2 * r * math.atan2(math.sqrt(a), math.sqrt(1 - a))


def compass_bearing(lat1: float, lon1: float, lat2: float, lon2: float) -> str:
    """Return 8-wind compass direction from (lat1, lon1) to (lat2, lon2)."""
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    dlambda = math.radians(lon2 - lon1)
    y = math.sin(dlambda) * math.cos(phi2)
    x = math.cos(phi1) * math.sin(phi2) - math.sin(phi1) * math.cos(phi2) * math.cos(dlambda)
    deg = (math.degrees(math.atan2(y, x)) + 360) % 360
    dirs = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"]
    return dirs[round(deg / 45) % 8]


def _match_city(text: str, cities: dict[str, tuple[float, float]]) -> str | None:
    cleaned = text.strip().lower()
    for city in cities:
        if city.lower() == cleaned:
            return city
    return None


def _render_guess_plot(
    guesses: list[dict],
    region_cfg: dict,
    target_city: str | None = None,
):
    """Render a compact matplotlib/seaborn scatter plot of city guesses."""
    cities = region_cfg["cities"]
    sns.set_theme(style="whitegrid")
    fig, ax = plt.subplots(figsize=(4.5, 3.0), dpi=100)

    all_lons = [coord[1] for coord in cities.values()]
    all_lats = [coord[0] for coord in cities.values()]
    ax.scatter(all_lons, all_lats, c="#cbd5e1", s=25, zorder=1, label=region_cfg["label"])

    if guesses:
        df = pd.DataFrame(guesses)
        sns.scatterplot(
            data=df,
            x="lon",
            y="lat",
            hue="distance_km",
            palette="coolwarm_r",
            s=100,
            edgecolor="#0f172a",
            zorder=3,
            ax=ax,
        )
        for _, row in df.iterrows():
            ax.annotate(
                f"{row['city']} ({int(row['distance_km'])} km)",
                (row["lon"], row["lat"]),
                textcoords="offset points",
                xytext=(5, 4),
                fontsize=7.5,
            )

    if target_city and target_city in cities:
        t_lat, t_lon = cities[target_city]
        ax.scatter([t_lon], [t_lat], marker="*", s=200, c="#16a34a", zorder=4, label=f"Target: {target_city}")

    ax.set_xlim(*region_cfg["xlim"])
    ax.set_ylim(*region_cfg["ylim"])
    ax.set_xlabel("Longitude")
    ax.set_ylabel("Latitude")
    ax.set_title("Guess Radar (Distance to Target)")
    ax.legend(loc="upper left", fontsize=7)
    fig.tight_layout()
    st.pyplot(fig, width="content")
    plt.close(fig)


def _build_system_prompt(target_city: str, region_name: str, language: str) -> str:
    return (
        f"You are hosting a 'Guess My City' ({region_name}) deduction game in {language}. "
        f"The secret target city is {target_city}. Never reveal {target_city} unless the player guesses it or reaches {MAX_TURNS} turns. "
        "Python computes exact distances and compass directions and passes them to you in bracketed notes when a city is guessed. "
        "Rules:\n"
        "1. On start, give one cryptic opening clue (climate, geography, or culture) without naming the city.\n"
        "2. For yes/no questions, answer Yes / No / Partly and add one brief hint.\n"
        "3. When a wrong city is guessed, acknowledge the exact Python-computed distance/direction and add one subtle hint.\n"
        "4. When the target city is guessed, congratulate the player and share 2 brief facts."
    )


def run(api_key: str, api_endpoint: str):
    """Multi-turn city deduction game combining Python math, seaborn/matplotlib plots, and chat_llm."""
    st.header("Guess My City (Example)")
    st.caption("Python computes distances; seaborn/matplotlib plots each turn; LLM gives hints.")

    col1, col2 = st.columns(2)
    region_name = col1.selectbox("Region", list(REGIONS.keys()))
    language = col2.radio("Language", ["English", "Greek"], horizontal=True)

    if st.button("Start / New Game"):
        region_cfg = REGIONS[region_name]
        target = random.choice(list(region_cfg["cities"].keys()))
        system_prompt = _build_system_prompt(target, region_name, language)
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": "Start a new game and give me the first clue."},
        ]
        with st.spinner(f"Consulting {get_active_model()}..."):
            opening = chat_llm(messages, api_key, api_endpoint)

        st.session_state[STATE_KEY] = {
            "region": region_name,
            "target": target,
            "guesses": [],
            "solved": False,
            "history": [{"role": "assistant", "content": opening, "guesses": []}],
            "llm_messages": messages + [{"role": "assistant", "content": opening}],
        }
        st.rerun()

    state = st.session_state.get(STATE_KEY)
    if not state:
        st.info("Click **Start / New Game** to begin. Guess city names or ask yes/no questions.")
        return

    region_cfg = REGIONS[state["region"]]
    turns_used = sum(1 for m in state["history"] if m["role"] == "user")
    st.caption(f"Region: {state['region']} • Turns used: {turns_used} / {MAX_TURNS}")

    for entry in state["history"]:
        with st.chat_message(entry["role"]):
            st.markdown(entry["content"])
            if entry["role"] == "assistant":
                reveal = state["target"] if (state["solved"] or turns_used >= MAX_TURNS) else None
                _render_guess_plot(entry.get("guesses", []), region_cfg, target_city=reveal)

    if user_msg := st.chat_input("Guess a city or ask a yes/no question..."):
        state["history"].append({"role": "user", "content": user_msg})
        with st.chat_message("user"):
            st.markdown(user_msg)

        target = state["target"]
        cities = region_cfg["cities"]
        t_lat, t_lon = cities[target]
        matched = _match_city(user_msg, cities)

        llm_input = user_msg
        if matched:
            g_lat, g_lon = cities[matched]
            dist_km = haversine_km(g_lat, g_lon, t_lat, t_lon)
            bearing = compass_bearing(g_lat, g_lon, t_lat, t_lon)
            state["guesses"].append(
                {"city": matched, "lat": g_lat, "lon": g_lon, "distance_km": round(dist_km)}
            )
            if matched == target:
                state["solved"] = True
                llm_input = f"{user_msg}\n[System note: Player guessed the exact target {target}!]"
            else:
                llm_input = (
                    f"{user_msg}\n[System note: Player guessed {matched}. "
                    f"Exact distance to {target}: {dist_km:.0f} km, direction: {bearing}.]"
                )

        state["llm_messages"].append({"role": "user", "content": llm_input})
        with st.chat_message("assistant"):
            with st.spinner(f"Consulting {get_active_model()}..."):
                reply = chat_llm(state["llm_messages"], api_key, api_endpoint)
            st.markdown(reply)
            snapshot = list(state["guesses"])
            turns_now = turns_used + 1
            reveal = target if (state["solved"] or turns_now >= MAX_TURNS) else None
            _render_guess_plot(snapshot, region_cfg, target_city=reveal)

        state["llm_messages"].append({"role": "assistant", "content": reply})
        state["history"].append({"role": "assistant", "content": reply, "guesses": snapshot})
