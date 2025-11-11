import sys
from pathlib import Path

# ensure repo root is on sys.path so "utils" package is importable
REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

import streamlit as st  # type: ignore
import tempfile
import subprocess
import traceback

from utils.content import get_content
from utils.language_handler import language_selector, get_current_language

# set_page_config must be the first Streamlit command (ignore if already set)
try:
    st.set_page_config(page_title="Genetic Programming Playground", page_icon="🧬", layout="wide")
except Exception:
    pass

# CSS for dark blocks
st.markdown(
    """
    <style>
    .gp-block {
        background: #000000 !important;
        color: #32d74b !important;
        border: 2px solid #ffffff !important;
        border-radius: 10px;
        padding: 16px;
        margin-bottom: 16px;
    }
    .gp-block h1, .gp-block h2, .gp-block h3, .gp-block p, .gp-block pre, .gp-block code {
        color: #32d74b !important;
    }
    textarea, .stTextArea, .stTextInput, .stCodeBlock, pre {
        background: #000000 !important;
        color: #32d74b !important;
        border: 1px solid #ffffff !important;
    }
    div.stButton > button {
        background: #000000 !important;
        color: #32d74b !important;
        border: 1px solid #ffffff !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# init language
language_selector()
lang = get_current_language()

# Header
st.title("🧬 Genetic Programming Playground")
st.markdown(get_content('nav_gp_framework', lang))

st.markdown("""
Use the editor below to experiment with short Python scripts illustrating genetic programming concepts.
When you press "Run", your code is executed in a temporary subprocess and output is shown below.
(You're running code locally — be careful with untrusted code.)
""")

# starter example (simple genetic algorithm: evolve bitstrings to all 1s)
starter_code = '''\
# Simple genetic algorithm example (educational)
import random

POP_SIZE = 30
GENOME_LEN = 20
MUTATION_RATE = 0.02
GENERATIONS = 40

def random_genome():
    return [random.choice([0,1]) for _ in range(GENOME_LEN)]

def fitness(g):
    return sum(g)  # maximize number of 1s

def crossover(a,b):
    i = random.randrange(1, GENOME_LEN-1)
    return a[:i]+b[i:]

def mutate(g):
    return [bit if random.random() > MUTATION_RATE else 1-bit for bit in g]

population = [random_genome() for _ in range(POP_SIZE)]

for gen in range(GENERATIONS):
    population.sort(key=fitness, reverse=True)
    best = population[0]
    print(f"Gen {gen:03d}  Best fitness: {fitness(best)}/{GENOME_LEN}")
    # elitism: keep top 2
    next_pop = population[:2]
    while len(next_pop) < POP_SIZE:
        a, b = random.choices(population[:10], k=2)
        child = mutate(crossover(a,b))
        next_pop.append(child)
    population = next_pop

print("Best genome:", ''.join(map(str, population[0])))
'''

# Editor
st.markdown('<div class="gp-block">', unsafe_allow_html=True)
code = st.text_area("Python script", value=starter_code, height=360, key="gp_editor")
st.markdown('</div>', unsafe_allow_html=True)

# Controls + Output
col1, col2 = st.columns([1, 3])

with col1:
    st.markdown('<div class="gp-block">', unsafe_allow_html=True)
    if st.button("Run", key="gp_run"):
        with tempfile.NamedTemporaryFile(mode="w", suffix=".py", delete=False) as f:
            f.write(code)
            tmp_path = f.name
        st.session_state["_gp_last_script"] = tmp_path

        try:
            completed = subprocess.run(
                ["python3", tmp_path],
                capture_output=True,
                text=True,
                timeout=10
            )
            st.session_state["_gp_last_stdout"] = completed.stdout
            st.session_state["_gp_last_stderr"] = completed.stderr
            st.session_state["_gp_last_returncode"] = completed.returncode
        except subprocess.TimeoutExpired:
            st.session_state["_gp_last_stdout"] = ""
            st.session_state["_gp_last_stderr"] = "Execution timed out (10s)."
            st.session_state["_gp_last_returncode"] = -1

    if st.button("Save script", key="gp_save"):
        save_dir = Path("assets") / "gp_scripts"
        save_dir.mkdir(parents=True, exist_ok=True)
        idx = len(list(save_dir.glob("script_*.py"))) + 1
        path = save_dir / f"script_{idx}.py"
        path.write_text(code)
        st.success(f"Saved to {path}")
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="gp-block">', unsafe_allow_html=True)
    st.subheader("Output")
    stdout = st.session_state.get("_gp_last_stdout", "")
    stderr = st.session_state.get("_gp_last_stderr", "")
    rc = st.session_state.get("_gp_last_returncode", None)

    if rc is None:
        st.info("Run a script to see output here.")
    else:
        if stdout:
            st.markdown("**Stdout:**")
            st.code(stdout, language="text")
        if stderr:
            st.markdown("**Stderr / Errors:**")
            st.code(stderr, language="text")
        st.write(f"Return code: {rc}")
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("---")
st.markdown("Tips:\n- Keep scripts short (timeout 10s).\n- This runs code locally on your machine — avoid running untrusted code.\n- Use this page to prototype GP ideas, then move stable code into the repository under assets/gp or a notebook for deeper experiments.")