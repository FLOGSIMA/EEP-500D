"""Streamlit demo of the original CrossDB agent and baseline."""
import os
import hmac
from pathlib import Path

import streamlit as st
from openai import OpenAI
from app_support import MAX_QUESTION_CHARS, RequestBudget, conversation_history

st.set_page_config(page_title="CrossDB", page_icon="✈️", layout="centered")


def setting(name, default=""):
    value = os.getenv(name)
    if value is not None:
        return value
    try:
        return st.secrets.get(name, default)
    except FileNotFoundError:
        return default


@st.cache_resource
def load_runner():
    import crossdb
    return crossdb


@st.cache_resource
def shared_budget(limit):
    return RequestBudget(limit)


st.title("CrossDB")
st.write("Aviation Database Assistant")
st.caption("September 2024 flight data · Read-only SQL · Up to 100 result rows")

# Require a course-demo password before allowing use of the server's API key.
password = str(setting("APP_PASSWORD"))
if not password:
    st.info("Setup required: configure APP_PASSWORD and OPENAI_API_KEY in the server secrets.")
    st.stop()

if not st.session_state.get("authenticated", False):
    with st.form("sign_in"):
        entered = st.text_input("Demo access password", type="password")
        submitted = st.form_submit_button("Enter demo")
    if submitted:
        if hmac.compare_digest(entered.encode("utf-8"), password.encode("utf-8")):
            st.session_state.authenticated = True
            st.rerun()
        else:
            st.error("Incorrect password.")
    st.stop()

key = str(setting("OPENAI_API_KEY"))
if not key:
    st.error("Setup required: configure OPENAI_API_KEY in the server secrets.")
    st.stop()

# Fail clearly if the original databases have not been provided.
root = Path(os.getenv("CROSSDB_DATA_DIR", str(Path(__file__).resolve().parent)))
missing = [name for name in ("flights.db", "reference.db") if not (root / name).is_file()]
if missing:
    st.error("Original database files missing: " + ", ".join(missing))
    st.info("Place the original September 2024 databases beside app.py. See README.md.")
    st.stop()
try:
    runner = load_runner()
except Exception:
    st.error("Database initialization failed. Check the original file schemas and September 2024 coverage.")
    st.stop()

try:
    limit = int(setting("MAX_REQUESTS_PER_PROCESS", "100"))
    if limit < 1:
        raise ValueError
except (ValueError, TypeError):
    st.error("MAX_REQUESTS_PER_PROCESS must be a positive integer.")
    st.stop()

if "chat" not in st.session_state:
    st.session_state.chat = []
if "request_count" not in st.session_state:
    st.session_state.request_count = 0

with st.sidebar:
    st.header("Query settings")
    method = st.radio("Method", ["agent", "baseline"], format_func=str.capitalize)
    st.caption("Agent: iterative SQL feedback. Baseline: one model call.")
    if st.button("Clear conversation", use_container_width=True):
        st.session_state.chat = []
        st.rerun()
    if st.button("Sign out", use_container_width=True):
        st.session_state.authenticated = False
        st.session_state.chat = []
        st.rerun()
    st.caption(f"Session requests: {st.session_state.request_count}/20")


def show_answer(turn):
    result = turn["result"]
    answer = result["answer"]
    if result.get("infrastructure_error"):
        st.error("The model request failed. Check server configuration or try again later.")
    else:
        st.json(answer)
    st.caption(
        f"{turn['method'].capitalize()} · Model calls: {result['llm_calls']} · "
        f"SQL calls: {result['tool_calls']} · {result['latency_s']:.2f}s"
    )
    with st.expander("SQL trace"):
        for event in result["trace"]:
            if event["event"] == "sql":
                st.code(str(event["sql"]), language="sql")


if not st.session_state.chat:
    st.markdown("**Try asking:**")
    st.markdown("- How many flights departed SEA in September 2024?\n"
                "- Which carriers operated the most flights from SEA?\n"
                "- Follow up: What about LAX?")

for turn in st.session_state.chat:
    with st.chat_message("user"):
        st.text(turn["question"])
    with st.chat_message("assistant"):
        show_answer(turn)

quota_reached = st.session_state.request_count >= 20
if quota_reached:
    st.info("This browser session has reached its 20-request demo limit.")
question = st.chat_input("Ask about flights or aircraft", disabled=quota_reached, max_chars=MAX_QUESTION_CHARS)
if question and question.strip():
    question = question.strip()
    with st.chat_message("user"):
        st.text(question)
    with st.chat_message("assistant"):
        if not shared_budget(limit).take():
            st.warning("The shared demo request budget is exhausted. Contact the project owner.")
            st.stop()
        st.session_state.request_count += 1
        history = conversation_history(st.session_state.chat)
        with st.spinner("Querying database..."):
            result = runner.run_task(
                {"id": "interactive", "category": "interactive", "question": question},
                method,
                OpenAI(api_key=key, timeout=90, max_retries=2),
                history,
            )
        # Do not retain or display provider exception details.
        if result.get("infrastructure_error"):
            result["answer"] = {"status": "infrastructure_error", "reason": "Model request failed."}
        turn = {"question": question, "result": result, "method": method}
        st.session_state.chat.append(turn)
        show_answer(turn)
