import random
import streamlit as st

st.set_page_config(
    page_title="Προγραμματίζοντας το Αύριο | Project Showcase",
    page_icon="🚀",
    layout="wide",
)

# --- Custom Styling ---
st.markdown("""
<style>
.hero {
    background: linear-gradient(135deg, #002B5C 0%, #00509E 60%, #00A8E8 100%);
    padding: 2.5rem 2rem;
    border-radius: 16px;
    color: white;
    margin-bottom: 1.5rem;
}
.hero h1 { margin: 0; font-size: 2.4rem; color: white; }
.hero p { margin: 0.5rem 0 0; font-size: 1.1rem; opacity: 0.92; }
.tag {
    display: inline-block;
    background: #E8F1FA;
    color: #002B5C;
    padding: 2px 10px;
    border-radius: 999px;
    font-size: 0.8rem;
    font-weight: 600;
    margin-right: 4px;
}
</style>
""", unsafe_allow_html=True)

# --- Hero Banner ---
st.markdown("""
<div class="hero">
    <h1>🚀 Προγραμματίζοντας το Αύριο — Student Showcase</h1>
    <p>Hellenic American Union × John S. Latsis Public Benefit Foundation | Python, Machine Learning &amp; GenAI</p>
</div>
""", unsafe_allow_html=True)

# --- Sample Data (replace with your real student projects) ---
PROJECTS = [
    {
        "id": "p1",
        "title": "EcoSort Vision",
        "student": "Maria K.",
        "track": "Python & ML (14-16)",
        "category": "Computer Vision",
        "summary": "Classifies recyclable items in real time using a webcam and a custom CNN.",
        "tags": ["Python", "PyTorch", "OpenCV"],
        "demo_url": "https://example.com",
    },
    {
        "id": "p2",
        "title": "Mythos AI Storyteller",
        "student": "Nikos P.",
        "track": "GenAI & Expression (18-25)",
        "category": "GenAI & Storytelling",
        "summary": "Interactive Greek mythology adventure with dynamic illustrations and narration.",
        "tags": ["GenAI", "Prompting", "Storytelling"],
        "demo_url": "https://example.com",
    },
    {
        "id": "p3",
        "title": "StudyBuddy Predictor",
        "student": "Elena D.",
        "track": "Python & ML (14-16)",
        "category": "Machine Learning",
        "summary": "Predicts optimal revision schedules from past quiz performance.",
        "tags": ["scikit-learn", "Pandas", "Streamlit"],
        "demo_url": "https://example.com",
    },
]

if "cheers" not in st.session_state:
    st.session_state.cheers = {p["id"]: 0 for p in PROJECTS}

# --- Modal for Project Deep Dive ---
@st.dialog("Project Spotlight", width="large")
def show_project_modal(project):
    st.subheader(project["title"])
    st.caption(f"By **{project['student']}** · {project['track']}")
    st.write(project["summary"])
    st.markdown(" ".join(f'<span class="tag">{t}</span>' for t in project["tags"]), unsafe_allow_html=True)
    st.divider()
    st.link_button("🔗 Open Live Demo / Repo", project["demo_url"], use_container_width=True)

# --- Impact Metrics ---
m1, m2, m3, m4 = st.columns(4)
m1.metric("Student Projects", len(PROJECTS))
m2.metric("Tracks", "2")
m3.metric("Program Year", "2nd")
m4.metric("Total Cheers 👏", sum(st.session_state.cheers.values()))

st.divider()

# --- Filter Bar + Random Spotlight ---
col_filter, col_btn = st.columns([4, 1], vertical_alignment="bottom")
with col_filter:
    categories = ["All"] + sorted({p["category"] for p in PROJECTS})
    selected = st.pills("Filter by topic", categories, default="All")
with col_btn:
    if st.button("🎲 Surprise Me", use_container_width=True):
        pick = random.choice(PROJECTS)
        st.toast(f"Spotlighting {pick['title']}!", icon="✨")
        show_project_modal(pick)

filtered = PROJECTS if selected in (None, "All") else [p for p in PROJECTS if p["category"] == selected]

# --- Project Card Grid ---
cols = st.columns(3)
for idx, proj in enumerate(filtered):
    with cols[idx % 3]:
        with st.container(border=True):
            st.subheader(proj["title"])
            st.caption(f"👤 {proj['student']} · {proj['track']}")
            st.write(proj["summary"])
            st.markdown(" ".join(f'<span class="tag">{t}</span>' for t in proj["tags"]), unsafe_allow_html=True)
            st.write("")
            b1, b2 = st.columns(2)
            if b1.button("Explore", key=f"open_{proj['id']}", use_container_width=True):
                show_project_modal(proj)
            if b2.button(f"👏 {st.session_state.cheers[proj['id']]}", key=f"cheer_{proj['id']}", use_container_width=True):
                st.session_state.cheers[proj["id"]] += 1
                st.toast(f"Cheered for {proj['student']}!", icon="🎉")
                st.rerun()
