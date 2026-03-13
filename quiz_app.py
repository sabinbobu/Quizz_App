import streamlit as st
import json
import random
import html as html_module
from pathlib import Path

# ─────────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────────
st.set_page_config(
    page_title="GenAI Quiz",
    page_icon="🧠",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ─────────────────────────────────────────────────
# CUSTOM CSS — dark modern theme
# ─────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

/* ── Global ── */
:root {
    --bg-primary: #0a0a0f;
    --bg-card: #12121a;
    --bg-card-hover: #1a1a26;
    --border: #1e1e2e;
    --text-primary: #e8e8ed;
    --text-secondary: #8888a0;
    --accent: #6c5ce7;
    --accent-glow: rgba(108, 92, 231, 0.25);
    --correct: #00b894;
    --correct-bg: rgba(0, 184, 148, 0.12);
    --wrong: #e17055;
    --wrong-bg: rgba(225, 112, 85, 0.12);
    --gold: #ffd32a;
}

.stApp {
    background: var(--bg-primary) !important;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
}

/* Reduce top whitespace */
.block-container {
    padding-top: 1rem !important;
}

/* Hide Streamlit defaults */
#MainMenu, footer, header, .stDeployButton {display: none !important;}
div[data-testid="stToolbar"] {display: none !important;}

/* ── Typography ── */
h1, h2, h3, h4 {
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    color: var(--text-primary) !important;
}

p, span, li, label, div {
    color: var(--text-secondary) !important;
}

/* ── Hero header ── */
.hero {
    text-align: center;
    padding: 1rem 1rem 0.8rem;
}

.hero-icon {
    font-size: 2.2rem;
    margin-bottom: 0.3rem;
    filter: drop-shadow(0 0 24px var(--accent-glow));
}

.hero h1 {
    font-size: 1.8rem !important;
    font-weight: 800 !important;
    background: linear-gradient(135deg, #6c5ce7, #a29bfe, #74b9ff);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin: 0 !important;
    line-height: 1.2 !important;
}

.hero-sub {
    color: var(--text-secondary) !important;
    font-size: 0.88rem;
    margin-top: 0.2rem;
    font-weight: 400;
}

/* ── Stats bar ── */
.stats-bar {
    display: flex;
    justify-content: center;
    gap: 1.5rem;
    padding: 0.6rem 0;
    margin: 0.5rem 0 1rem;
    border-top: 1px solid var(--border);
    border-bottom: 1px solid var(--border);
}

.stat-item {
    text-align: center;
}

.stat-value {
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 1.3rem;
    font-weight: 700;
    color: var(--accent) !important;
}

.stat-label {
    font-size: 0.7rem;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--text-secondary) !important;
    margin-top: 2px;
}

/* ── Cards ── */
.q-card {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 1.8rem;
    margin-bottom: 1.2rem;
    transition: border-color 0.2s;
}

.q-card:hover {
    border-color: #2a2a3e;
}

.q-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 1rem;
}

.q-number {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.8rem;
    color: var(--accent) !important;
    background: var(--accent-glow);
    padding: 4px 12px;
    border-radius: 20px;
    font-weight: 600;
}

.q-difficulty {
    font-size: 0.7rem;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    padding: 4px 10px;
    border-radius: 20px;
    font-weight: 600;
}

.diff-beginner { background: rgba(0, 184, 148, 0.15); color: #00b894 !important; }
.diff-intermediate { background: rgba(253, 203, 110, 0.15); color: #fdcb6e !important; }
.diff-advanced { background: rgba(225, 112, 85, 0.15); color: #e17055 !important; }

.q-category {
    font-size: 0.72rem;
    color: var(--text-secondary) !important;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    margin-bottom: 0.6rem;
}

.q-text {
    font-size: 1.05rem;
    color: var(--text-primary) !important;
    font-weight: 600;
    line-height: 1.55;
}

/* ── Radio buttons ── */
div[role="radiogroup"] {
    gap: 0.5rem !important;
}

div[role="radiogroup"] label {
    background: var(--bg-card) !important;
    border: 1px solid var(--border) !important;
    border-radius: 12px !important;
    padding: 0.85rem 1.1rem !important;
    transition: all 0.2s !important;
    cursor: pointer !important;
}

div[role="radiogroup"] label:hover {
    border-color: var(--accent) !important;
    background: var(--bg-card-hover) !important;
}

div[role="radiogroup"] label[data-checked="true"],
div[role="radiogroup"] label[aria-checked="true"] {
    border-color: var(--accent) !important;
    background: var(--accent-glow) !important;
}

div[role="radiogroup"] label p {
    color: var(--text-primary) !important;
    font-size: 0.92rem !important;
}

/* ── Buttons ── */
.stButton > button {
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    font-weight: 700 !important;
    border-radius: 12px !important;
    padding: 0.7rem 2rem !important;
    font-size: 0.95rem !important;
    transition: all 0.25s !important;
    border: none !important;
}

/* Primary */
.start-btn .stButton > button,
.submit-btn .stButton > button {
    background: linear-gradient(135deg, #6c5ce7, #a29bfe) !important;
    color: #fff !important;
    width: 100%;
    box-shadow: 0 4px 20px var(--accent-glow) !important;
}

.start-btn .stButton > button:hover,
.submit-btn .stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 30px var(--accent-glow) !important;
}

/* Secondary */
.new-quiz-btn .stButton > button {
    background: transparent !important;
    border: 1px solid var(--border) !important;
    color: var(--text-primary) !important;
}

.new-quiz-btn .stButton > button:hover {
    border-color: var(--accent) !important;
    background: var(--accent-glow) !important;
}

/* ── Progress bar ── */
.progress-container {
    background: var(--bg-card);
    border-radius: 10px;
    height: 8px;
    margin: 1rem 0 1.5rem;
    overflow: hidden;
}

.progress-fill {
    height: 100%;
    border-radius: 10px;
    background: linear-gradient(90deg, #6c5ce7, #a29bfe);
    transition: width 0.4s ease;
}

/* ── Results ── */
.result-hero {
    text-align: center;
    padding: 2.5rem 1rem;
}

.result-score {
    font-family: 'JetBrains Mono', monospace;
    font-size: 4.5rem;
    font-weight: 700;
    line-height: 1;
    margin: 0.5rem 0;
}

.score-great { background: linear-gradient(135deg, #00b894, #55efc4); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }
.score-good  { background: linear-gradient(135deg, #fdcb6e, #ffeaa7); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }
.score-low   { background: linear-gradient(135deg, #e17055, #fab1a0); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }

.result-label {
    font-size: 1.1rem;
    color: var(--text-secondary) !important;
}

.result-message {
    font-size: 1.15rem;
    color: var(--text-primary) !important;
    font-weight: 600;
    margin-top: 0.5rem;
}

/* ── Review cards ── */
.review-card {
    border-radius: 16px;
    padding: 1.5rem;
    margin-bottom: 1rem;
    border: 1px solid;
}

.review-correct {
    background: var(--correct-bg);
    border-color: rgba(0, 184, 148, 0.25);
}

.review-wrong {
    background: var(--wrong-bg);
    border-color: rgba(225, 112, 85, 0.25);
}

.review-icon {
    font-size: 1.3rem;
    margin-right: 0.5rem;
}

.review-q {
    font-size: 0.95rem;
    color: var(--text-primary) !important;
    font-weight: 600;
    margin-bottom: 0.8rem;
    line-height: 1.5;
}

.review-answer {
    font-size: 0.85rem;
    padding: 0.4rem 0;
    line-height: 1.4;
}

.answer-correct { color: var(--correct) !important; font-weight: 600; }
.answer-wrong { color: var(--wrong) !important; }
.answer-right-was { color: var(--correct) !important; font-weight: 500; }

/* ── Divider ── */
.divider {
    height: 1px;
    background: var(--border);
    margin: 2rem 0;
}

/* ── Sidebar ── */
section[data-testid="stSidebar"] {
    background: var(--bg-card) !important;
    border-right: 1px solid var(--border) !important;
}

section[data-testid="stSidebar"] .stMarkdown p {
    color: var(--text-secondary) !important;
}

/* ── Expander ── */
.streamlit-expanderHeader,
div[data-testid="stExpander"] summary {
    background: var(--bg-card) !important;
    border: 1px solid var(--border) !important;
    border-radius: 12px !important;
    color: var(--text-primary) !important;
    font-weight: 600 !important;
    padding: 0.7rem 1rem !important;
}

div[data-testid="stExpander"] summary p,
div[data-testid="stExpander"] summary span {
    color: var(--text-primary) !important;
}

div[data-testid="stExpander"] {
    border: none !important;
}

/* ── Upload area ── */
.upload-section {
    background: var(--bg-card);
    border: 2px dashed var(--border);
    border-radius: 16px;
    padding: 1.5rem;
    margin: 1rem 0;
    transition: border-color 0.2s;
}

.upload-section:hover {
    border-color: var(--accent);
}

div[data-testid="stFileUploader"] {
    background: transparent !important;
}

div[data-testid="stFileUploader"] section {
    background: var(--bg-card) !important;
    border: 1px solid var(--border) !important;
    border-radius: 12px !important;
    color: var(--text-primary) !important;
}

div[data-testid="stFileUploader"] button {
    background: linear-gradient(135deg, #6c5ce7, #a29bfe) !important;
    color: #fff !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
}

.upload-success {
    background: var(--correct-bg);
    border: 1px solid rgba(0, 184, 148, 0.3);
    border-radius: 12px;
    padding: 1rem 1.2rem;
    margin-top: 0.8rem;
    color: var(--correct) !important;
    font-weight: 600;
}

.upload-error {
    background: var(--wrong-bg);
    border: 1px solid rgba(225, 112, 85, 0.3);
    border-radius: 12px;
    padding: 1rem 1.2rem;
    margin-top: 0.8rem;
    color: var(--wrong) !important;
    font-weight: 600;
}

/* ── Misc ── */
.stRadio > label { display: none !important; }

hr {
    border-color: var(--border) !important;
}
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────
# LOAD QUESTIONS (all JSON files in root folder)
# ─────────────────────────────────────────────────
ROOT_DIR = Path(__file__).parent
MEMORY_FILE = ROOT_DIR / "quiz_memory.json"


@st.cache_data
def discover_question_files() -> list[Path]:
    """Return sorted list of question JSON files (excluding memory)."""
    return sorted(
        f for f in ROOT_DIR.glob("*.json") if f.name != "quiz_memory.json"
    )


@st.cache_data
def load_questions_from_file(filepath: str) -> list[dict]:
    """Load and deduplicate questions from a single JSON file."""
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)
            if isinstance(data, list):
                return data
    except (json.JSONDecodeError, Exception):
        pass
    return []


@st.cache_data
def load_all_questions() -> list[dict]:
    questions = []
    for json_file in discover_question_files():
        questions.extend(load_questions_from_file(str(json_file)))
    # Deduplicate by question_content
    seen = set()
    unique = []
    for q in questions:
        key = q.get("question_content", "")
        if key not in seen:
            seen.add(key)
            unique.append(q)
    return unique


def pretty_file_label(filepath: Path) -> str:
    """Turn 'mcp_questions_30.json' into 'MCP Questions 30'."""
    name = filepath.stem  # e.g. mcp_questions_30
    return name.replace("_", " ").title()


REQUIRED_FIELDS = {"question_content", "category", "difficulty", "response_options", "correct_response"}


def validate_questions(data: list) -> tuple[bool, str]:
    """Validate that uploaded JSON has the correct question format."""
    if not isinstance(data, list) or len(data) == 0:
        return False, "File must contain a non-empty JSON array."
    for i, q in enumerate(data):
        if not isinstance(q, dict):
            return False, f"Item {i + 1} is not a JSON object."
        missing = REQUIRED_FIELDS - set(q.keys())
        if missing:
            return False, f"Item {i + 1} is missing fields: {', '.join(sorted(missing))}"
        if not isinstance(q["response_options"], dict) or len(q["response_options"]) < 2:
            return False, f"Item {i + 1}: 'response_options' must be an object with at least 2 options."
        if q["correct_response"] not in q["response_options"]:
            return False, f"Item {i + 1}: 'correct_response' \"{q['correct_response']}\" not found in response_options."
    return True, f"{len(data)} valid questions found."


def save_uploaded_file(uploaded_file) -> tuple[bool, str]:
    """Validate and save an uploaded JSON file. Returns (success, message)."""
    try:
        content = uploaded_file.read().decode("utf-8")
        data = json.loads(content)
    except (UnicodeDecodeError, json.JSONDecodeError) as e:
        return False, f"Invalid JSON file: {e}"

    valid, msg = validate_questions(data)
    if not valid:
        return False, msg

    dest = ROOT_DIR / uploaded_file.name
    if dest.exists():
        return False, f"A file named '{uploaded_file.name}' already exists. Rename your file and try again."

    with open(dest, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    # Clear caches so the new file is picked up immediately
    discover_question_files.clear()
    load_questions_from_file.clear()
    load_all_questions.clear()

    return True, f"Saved '{uploaded_file.name}' with {len(data)} questions."


def get_question_files() -> list[Path]:
    return discover_question_files()


def get_all_questions() -> list[dict]:
    return load_all_questions()


# ─────────────────────────────────────────────────
# PERSISTENT MEMORY
# ─────────────────────────────────────────────────
def load_memory() -> dict:
    if MEMORY_FILE.exists():
        try:
            with open(MEMORY_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, Exception):
            pass
    return {
        "used_questions": [],
        "stats": {"quiz_count": 0, "total_correct": 0, "total_answered": 0},
    }


def save_memory(memory: dict):
    with open(MEMORY_FILE, "w", encoding="utf-8") as f:
        json.dump(memory, f, indent=2, ensure_ascii=False)


def get_available_questions(memory: dict) -> list[dict]:
    used = set(memory.get("used_questions", []))
    available = [q for q in get_all_questions() if q["question_content"] not in used]
    if not available:
        # All questions used — reset
        memory["used_questions"] = []
        save_memory(memory)
        available = list(get_all_questions())
    return available


CATEGORY_EMOJIS = {
    "Transformer Architecture": "🏗️",
    "Attention Mechanisms": "🔍",
    "Tokenization": "✂️",
    "Embeddings": "📐",
    "Fine-tuning & RLHF": "🎯",
    "RAG": "📚",
    "Prompt Engineering": "💬",
    "LLM Inference & Optimization": "⚡",
    "MLOps": "🚀",
    "Evaluation Metrics": "📊",
    "Data Pipelines": "🔧",
}

DIFFICULTY_ORDER = {"beginner": 0, "intermediate": 1, "advanced": 2}

QUIZ_SIZE = 10


# ─────────────────────────────────────────────────
# SESSION STATE
# ─────────────────────────────────────────────────
def init_state():
    memory = load_memory()
    stats = memory.get("stats", {})
    defaults = {
        "screen": "home",       # home | quiz | results
        "quiz_questions": [],
        "answers": {},
        "current_q": 0,
        "quiz_count": stats.get("quiz_count", 0),
        "total_correct": stats.get("total_correct", 0),
        "total_answered": stats.get("total_answered", 0),
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v


init_state()


def start_new_quiz(source: str = "all"):
    """Start a new quiz. source is 'all' or a filepath string."""
    memory = load_memory()
    if source == "all":
        pool = get_all_questions()
    else:
        pool = load_questions_from_file(source)
    # Filter out already-used questions
    used = set(memory.get("used_questions", []))
    available = [q for q in pool if q["question_content"] not in used]
    if not available:
        # Reset used questions for this pool and try again
        if source == "all":
            memory["used_questions"] = []
        else:
            # Only clear used questions that belong to this file
            pool_contents = {q["question_content"] for q in pool}
            memory["used_questions"] = [
                u for u in memory["used_questions"] if u not in pool_contents
            ]
        save_memory(memory)
        available = list(pool)
    pick_count = min(QUIZ_SIZE, len(available))
    selected = random.sample(available, pick_count)
    selected.sort(key=lambda q: DIFFICULTY_ORDER.get(q["difficulty"], 1))
    # Mark selected questions as used
    for q in selected:
        memory["used_questions"].append(q["question_content"])
    save_memory(memory)
    st.session_state.quiz_questions = selected
    st.session_state.answers = {}
    st.session_state.current_q = 0
    st.session_state.screen = "quiz"
    st.session_state.quiz_count += 1


def submit_quiz():
    correct = 0
    for i, q in enumerate(st.session_state.quiz_questions):
        user_ans = st.session_state.answers.get(i)
        if user_ans and user_ans.startswith(q["correct_response"].upper()):
            correct += 1
    st.session_state.last_score = correct
    st.session_state.total_correct += correct
    st.session_state.total_answered += len(st.session_state.quiz_questions)
    st.session_state.screen = "results"
    # Persist stats to memory
    memory = load_memory()
    memory["stats"] = {
        "quiz_count": st.session_state.quiz_count,
        "total_correct": st.session_state.total_correct,
        "total_answered": st.session_state.total_answered,
    }
    save_memory(memory)


def go_home():
    st.session_state.screen = "home"


def reset_stats():
    save_memory({
        "used_questions": [],
        "stats": {"quiz_count": 0, "total_correct": 0, "total_answered": 0},
    })
    st.session_state.quiz_count = 0
    st.session_state.total_correct = 0
    st.session_state.total_answered = 0


# ─────────────────────────────────────────────────
# SCREENS
# ─────────────────────────────────────────────────

def render_home():
    st.markdown("""
    <div class="hero">
        <div class="hero-icon">🧠</div>
        <h1>GenAI Interview Quiz</h1>
        <p class="hero-sub">BMW TechWorks Romania · Generative AI Engineer</p>
    </div>
    """, unsafe_allow_html=True)

    # Stats
    quizzes_taken = st.session_state.quiz_count
    total_q = st.session_state.total_answered
    total_c = st.session_state.total_correct
    accuracy = f"{(total_c / total_q * 100):.0f}%" if total_q > 0 else "—"

    st.markdown(f"""
    <div class="stats-bar">
        <div class="stat-item">
            <div class="stat-value">{quizzes_taken}</div>
            <div class="stat-label">Quizzes Taken</div>
        </div>
        <div class="stat-item">
            <div class="stat-value">{total_q}</div>
            <div class="stat-label">Questions Answered</div>
        </div>
        <div class="stat-item">
            <div class="stat-value">{accuracy}</div>
            <div class="stat-label">Accuracy</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Categories overview
    cats = {}
    for q in get_all_questions():
        cats[q["category"]] = cats.get(q["category"], 0) + 1

    # Show remaining unused questions
    memory = load_memory()
    available = get_available_questions(memory)
    total_bank = len(get_all_questions())
    remaining_q = len(available)

    with st.expander(f"Question Bank — {remaining_q}/{total_bank} remaining", expanded=False):
        cols = st.columns(3)
        for idx, (cat, count) in enumerate(sorted(cats.items(), key=lambda x: -x[1])):
            emoji = CATEGORY_EMOJIS.get(cat, "📝")
            cat_escaped = html_module.escape(cat)
            cols[idx % 3].markdown(
                f"""<div style="background:var(--bg-card);border:1px solid var(--border);
                border-radius:12px;padding:0.6rem 0.8rem;margin-bottom:0.5rem;text-align:center">
                <div style="font-size:1.2rem">{emoji}</div>
                <div style="color:var(--text-primary)!important;font-weight:600;font-size:0.8rem;margin-top:0.2rem">{cat_escaped}</div>
                <div style="font-family:'JetBrains Mono',monospace;color:var(--accent)!important;font-size:0.75rem">{count} Qs</div>
                </div>""",
                unsafe_allow_html=True,
            )

    # Quiz source selector
    st.markdown("#### Choose Quiz Source")
    source_options = {"📋  All Questions": "all"}
    for f in get_question_files():
        qs = load_questions_from_file(str(f))
        label = f"📁  {pretty_file_label(f)} ({len(qs)} Qs)"
        source_options[label] = str(f)

    selected_source_label = st.radio(
        "quiz_source",
        list(source_options.keys()),
        index=0,
        label_visibility="collapsed",
    )
    selected_source = source_options[selected_source_label]

    # Compute remaining for selected source
    if selected_source == "all":
        source_pool = get_all_questions()
    else:
        source_pool = load_questions_from_file(selected_source)
    used = set(memory.get("used_questions", []))
    source_remaining = len([q for q in source_pool if q["question_content"] not in used])
    if source_remaining == 0:
        source_remaining = len(source_pool)  # will reset on start

    st.markdown("<br>", unsafe_allow_html=True)

    # Start button
    st.markdown('<div class="start-btn">', unsafe_allow_html=True)
    if st.button(f"🚀  Start New Quiz  ({min(QUIZ_SIZE, source_remaining)} Random Questions)", use_container_width=True):
        start_new_quiz(selected_source)
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

    # Reset stats button
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="new-quiz-btn">', unsafe_allow_html=True)
    if st.button("🗑️  Reset Stats", use_container_width=True):
        reset_stats()
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

    # ── Upload new question file ──
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    st.markdown("#### Upload Question Bank")
    st.markdown(
        '<p style="font-size:0.85rem;color:var(--text-secondary)!important;margin-bottom:0.8rem">'
        'Upload a JSON file with quiz questions. Each question needs: '
        '<code style="color:var(--accent)!important">question_content</code>, '
        '<code style="color:var(--accent)!important">category</code>, '
        '<code style="color:var(--accent)!important">difficulty</code>, '
        '<code style="color:var(--accent)!important">response_options</code>, '
        '<code style="color:var(--accent)!important">correct_response</code>.</p>',
        unsafe_allow_html=True,
    )

    st.markdown('<div class="upload-section">', unsafe_allow_html=True)
    uploaded = st.file_uploader(
        "Upload questions JSON",
        type=["json"],
        label_visibility="collapsed",
        key="question_uploader",
    )
    st.markdown("</div>", unsafe_allow_html=True)

    if uploaded is not None:
        success, msg = save_uploaded_file(uploaded)
        if success:
            st.markdown(f'<div class="upload-success">✅ {html_module.escape(msg)}</div>', unsafe_allow_html=True)
            st.rerun()
        else:
            st.markdown(f'<div class="upload-error">❌ {html_module.escape(msg)}</div>', unsafe_allow_html=True)


def render_quiz():
    questions = st.session_state.quiz_questions
    answered_count = len(st.session_state.answers)

    # Progress header
    st.markdown(f"""
    <div style="display:flex;justify-content:space-between;align-items:center;margin-top:1rem">
        <span style="font-family:'JetBrains Mono',monospace;color:var(--accent)!important;font-size:0.9rem;font-weight:600">
            Quiz #{st.session_state.quiz_count}
        </span>
        <span style="color:var(--text-secondary)!important;font-size:0.85rem">
            {answered_count}/{len(questions)} answered
        </span>
    </div>
    <div class="progress-container">
        <div class="progress-fill" style="width:{answered_count / len(questions) * 100}%"></div>
    </div>
    """, unsafe_allow_html=True)

    # Render questions
    for i, q in enumerate(questions):
        diff_class = f"diff-{q['difficulty']}"
        emoji = CATEGORY_EMOJIS.get(q["category"], "📝")

        q_text = html_module.escape(q['question_content'])
        q_cat = html_module.escape(q['category'])
        q_diff = html_module.escape(q['difficulty'])

        st.markdown(f"""
        <div class="q-card">
            <div class="q-header">
                <span class="q-number">Q{i + 1}</span>
                <span class="q-difficulty {diff_class}">{q_diff}</span>
            </div>
            <div class="q-category">{emoji} {q_cat}</div>
            <div class="q-text">{q_text}</div>
        </div>
        """, unsafe_allow_html=True)

        opts = q["response_options"]
        choices = [f"{k.upper()}) {v}" for k, v in opts.items()]

        selected = st.radio(
            f"q_{i}",
            choices,
            index=None,
            key=f"radio_{st.session_state.quiz_count}_{i}",
            label_visibility="collapsed",
        )

        if selected:
            st.session_state.answers[i] = selected

        st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

    # Submit
    quiz_total = len(questions)
    all_answered = len(st.session_state.answers) == quiz_total

    if not all_answered:
        remaining = quiz_total - len(st.session_state.answers)
        st.markdown(
            f'<p style="text-align:center;color:var(--text-secondary)!important;font-size:0.85rem">'
            f'Answer all questions to submit · <strong style="color:var(--accent)!important">{remaining}</strong> remaining</p>',
            unsafe_allow_html=True,
        )

    st.markdown('<div class="submit-btn">', unsafe_allow_html=True)
    if st.button(
        "✅  Submit Quiz" if all_answered else "⏳  Answer All Questions",
        use_container_width=True,
        disabled=not all_answered,
    ):
        submit_quiz()
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)


def render_results():
    questions = st.session_state.quiz_questions
    score = st.session_state.last_score

    # Score class
    if score >= 8:
        score_class = "score-great"
        msg = "Outstanding! You're interview-ready. 🔥"
    elif score >= 5:
        score_class = "score-good"
        msg = "Solid foundation — review the misses below. 💪"
    else:
        score_class = "score-low"
        msg = "Keep studying — focus on the categories you missed. 📖"

    st.markdown(f"""
    <div class="result-hero">
        <div class="result-label">Your Score</div>
        <div class="result-score {score_class}">{score}/{len(questions)}</div>
        <div class="result-message">{msg}</div>
    </div>
    """, unsafe_allow_html=True)

    # Category breakdown
    cat_stats = {}
    for i, q in enumerate(questions):
        cat = q["category"]
        user_ans = st.session_state.answers.get(i, "")
        is_correct = user_ans.startswith(q["correct_response"].upper())
        if cat not in cat_stats:
            cat_stats[cat] = {"correct": 0, "total": 0}
        cat_stats[cat]["total"] += 1
        if is_correct:
            cat_stats[cat]["correct"] += 1

    st.markdown("#### Performance by Category")
    for cat, stats in sorted(cat_stats.items()):
        emoji = CATEGORY_EMOJIS.get(cat, "📝")
        pct = stats["correct"] / stats["total"] * 100
        bar_color = "var(--correct)" if pct >= 50 else "var(--wrong)"

        st.markdown(f"""
        <div style="background:var(--bg-card);border:1px solid var(--border);border-radius:12px;
            padding:0.8rem 1rem;margin-bottom:0.5rem;display:flex;justify-content:space-between;align-items:center">
            <span style="color:var(--text-primary)!important;font-size:0.88rem;font-weight:500">{emoji} {cat}</span>
            <span style="font-family:'JetBrains Mono',monospace;color:{bar_color}!important;font-weight:700;font-size:0.88rem">
                {stats['correct']}/{stats['total']}
            </span>
        </div>
        """, unsafe_allow_html=True)

    # Detailed review
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    st.markdown("#### Detailed Review")

    for i, q in enumerate(questions):
        user_ans = st.session_state.answers.get(i, "")
        correct_key = q["correct_response"]
        correct_text = html_module.escape(q["response_options"][correct_key])
        question_text = html_module.escape(q["question_content"])
        is_correct = user_ans.startswith(correct_key.upper())

        card_class = "review-correct" if is_correct else "review-wrong"
        icon = "✅" if is_correct else "❌"

        your_answer_html = ""
        if not is_correct:
            user_ans_escaped = html_module.escape(user_ans)
            your_answer_html = f'<div class="review-answer answer-wrong">Your answer: {user_ans_escaped}</div>'

        review_html = (
            f'<div class="review-card {card_class}">'
            f'<div class="review-q"><span class="review-icon">{icon}</span> Q{i + 1}: {question_text}</div>'
            f'{your_answer_html}'
            f'<div class="review-answer answer-correct">Correct: {correct_key.upper()}) {correct_text}</div>'
            f'</div>'
        )
        st.markdown(review_html, unsafe_allow_html=True)

    # Actions
    st.markdown("<br>", unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        st.markdown('<div class="start-btn">', unsafe_allow_html=True)
        if st.button("🔄  New Quiz", use_container_width=True):
            start_new_quiz()
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)
    with col2:
        st.markdown('<div class="new-quiz-btn">', unsafe_allow_html=True)
        if st.button("🏠  Home", use_container_width=True):
            go_home()
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)


# ─────────────────────────────────────────────────
# ROUTER
# ─────────────────────────────────────────────────
screen = st.session_state.screen

if screen == "home":
    render_home()
elif screen == "quiz":
    render_quiz()
elif screen == "results":
    render_results()
