# Pokretanje:  streamlit run app.py
# (ako komanda nije pronađena:  python -m streamlit run app.py)

# Pokretanje:  streamlit run app.py
# (ako komanda nije pronađena:  python -m streamlit run app.py)

import os
import time
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI

import diary
import rag
import styles
from translations import TRANSLATIONS

ROOT = Path(__file__).resolve().parent
MAX_QUESTION_CHARS = 500
MAX_QUESTIONS = 20

# ---------------------------------------------------------------- konfiguracija stranice
st.set_page_config(
    page_title="EpiPomoć | Klinički AI vodič i dnevnik za epilepsiju",
    page_icon="🟣",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------------------------- inicijalizacija stanja
if "lang" not in st.session_state:
    st.session_state.lang = "BHS"

if "onboarded" not in st.session_state:
    st.session_state.onboarded = False

if "selected_persona_key" not in st.session_state:
    st.session_state.selected_persona_key = "patient"

if "messages" not in st.session_state:
    st.session_state.messages = []

if "timer_start" not in st.session_state:
    st.session_state.timer_start = None

if "diary_entries" not in st.session_state:
    st.session_state.diary_entries = diary.load_diary()

t = TRANSLATIONS[st.session_state.lang]
styles.apply_styles_and_header(t)

# ---------------------------------------------------------------- klijent i indeks
load_dotenv(ROOT / ".env")
if not os.getenv("OPENAI_API_KEY"):
    st.error(t["api_missing"])
    st.stop()


@st.cache_resource
def get_client():
    return OpenAI()


@st.cache_resource(show_spinner=t["index_spinner"])
def get_index():
    return rag.load_or_build_index(get_client(), ROOT / "data", ROOT / "index.npz")


client = get_client()
index = get_index()

# ---------------------------------------------------------------- sidebar
with st.sidebar:
    lang = st.segmented_control(
        "Jezik / Language",
        options=["BHS", "EN"],
        default=st.session_state.lang,
        key="lang_selector",
    )
    if lang and lang != st.session_state.lang:
        st.session_state.lang = lang
        st.rerun()

    st.markdown(f"### {t['emergency_title']}")
    emergency_list_html = "".join(f"<li>{item}</li>" for item in t["emergency_items"])
    st.markdown(
        f"""
        <div class="emergency-card">
            <strong>{t["emergency_desc"]}</strong>
            <ul>{emergency_list_html}</ul>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(f"#### {t['timer_title']}")
    t_col1, t_col2 = st.columns(2)
    with t_col1:
        if st.button(t["timer_start"], use_container_width=True, disabled=st.session_state.timer_start is not None):
            st.session_state.timer_start = time.time()
            st.rerun()
    with t_col2:
        if st.button(t["timer_stop"], use_container_width=True, disabled=st.session_state.timer_start is None):
            st.session_state.timer_start = None
            st.rerun()

    @st.fragment(run_every=1)
    def render_timer():
        curr_t = TRANSLATIONS[st.session_state.lang]
        if st.session_state.timer_start is not None:
            elapsed = int(time.time() - st.session_state.timer_start)
            mins, secs = divmod(elapsed, 60)
            if elapsed >= 300:
                st.error(curr_t["timer_alert"].format(mins=mins, secs=secs))
            else:
                st.info(curr_t["timer_running"].format(mins=mins, secs=secs))

    render_timer()

    st.divider()

    st.markdown(f"#### {t['method_title']}")
    st.caption(t["method_desc"])

    if st.session_state.onboarded:
        broj_pitanja = sum(m["role"] == "user" for m in st.session_state.messages)
        st.caption(t["session_queries"].format(count=broj_pitanja, max=MAX_QUESTIONS))
        st.progress(min(broj_pitanja / MAX_QUESTIONS, 1.0))

        col1, col2 = st.columns(2)
        with col1:
            if st.button(t["new_chat"], use_container_width=True):
                st.session_state.messages = []
                st.rerun()
        with col2:
            if st.button(t["home_screen"], use_container_width=True):
                st.session_state.onboarded = False
                st.rerun()

# ================================================================ EKRAN 1: WELCOME / ONBOARDING
persona_keys = list(t["personas"].keys())

if not st.session_state.onboarded:
    st.markdown(
        f"""
        <div class="welcome-card">
            <h2>{t["welcome_title"]}</h2>
            <p>{t["welcome_desc"]}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    cols = st.columns(3)
    for i, p_key in enumerate(persona_keys):
        role_data = t["personas"][p_key]
        with cols[i]:
            is_selected = st.session_state.selected_persona_key == p_key
            border_style = "2px solid #8B5CF6" if is_selected else "1px solid #1E293B"
            bg_style = "#1A2540" if is_selected else "#131C31"
            st.markdown(
                f"""
                <div style="background:{bg_style}; border:{border_style}; border-radius:12px; padding:1.2rem; min-height:155px; margin-bottom:0.75rem;">
                    <div style="font-weight:700; font-size:1.02rem; color:#F8FAFC; margin-bottom:0.5rem;">{role_data["label"]}</div>
                    <div style="font-size:0.86rem; color:#94A3B8; line-height:1.5;">{role_data["desc"]}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            btn_label = t["selected_btn"] if is_selected else t["select_btn"]
            if st.button(btn_label, key=f"select_role_{i}", use_container_width=True):
                st.session_state.selected_persona_key = p_key
                st.rerun()

    st.markdown("<br>", unsafe_allow_html=True)
    _, center_col, _ = st.columns([1, 2, 1])
    with center_col:
        active_role_label = t["personas"][st.session_state.selected_persona_key]["label"]
        if st.button(
            t["continue_btn"].format(role=active_role_label),
            type="primary",
            use_container_width=True,
        ):
            st.session_state.onboarded = True
            st.rerun()

# ================================================================ EKRAN 2: GLAVNA APLIKACIJA
else:
    nav_col1, nav_col2 = st.columns([2, 2])
    with nav_col1:
        active_view = st.segmented_control(
            "Section",
            options=[t["nav_chat"], t["nav_diary"]],
            default=t["nav_chat"],
            label_visibility="collapsed",
        )
        if not active_view:
            active_view = t["nav_chat"]

    with nav_col2:
        persona_labels = [t["personas"][k]["label"] for k in persona_keys]
        current_idx = persona_keys.index(st.session_state.selected_persona_key)
        selected_label = st.selectbox(
            "Active profile",
            options=persona_labels,
            index=current_idx,
            label_visibility="collapsed",
        )
        chosen_key = persona_keys[persona_labels.index(selected_label)]
        if chosen_key != st.session_state.selected_persona_key:
            st.session_state.selected_persona_key = chosen_key
            st.rerun()

    st.divider()

    # ------------------------------------------------------------ PRIKAZ 1: AI SAVJETNIK
    if active_view == t["nav_chat"]:
        current_persona = t["personas"][st.session_state.selected_persona_key]
        starter_questions = current_persona["starters"]

        selected_starter = None
        if not st.session_state.messages:
            st.caption(t["active_profile_hint"].format(role=current_persona["label"]))
            cols = st.columns(2)
            for i, q in enumerate(starter_questions):
                if cols[i % 2].button(q, key=f"starter_{st.session_state.lang}_{i}", use_container_width=True):
                    selected_starter = q

        for m in st.session_state.messages:
            avatar_icon = ":material/person:" if m["role"] == "user" else ":material/neurology:"
            with st.chat_message(m["role"], avatar=avatar_icon):
                st.markdown(m["content"])
                if m.get("sources"):
                    clean_names = [s.replace(".md", "").replace("_", " ") for s in m["sources"]]
                    st.caption(t["sources_label"] + " | ".join(clean_names))

        typed_question = st.chat_input(t["chat_placeholder"])
        question = selected_starter or typed_question

        if question:
            broj_pitanja = sum(m["role"] == "user" for m in st.session_state.messages)
            if len(question) > MAX_QUESTION_CHARS:
                st.warning(t["len_warning"].format(max=MAX_QUESTION_CHARS))
            elif broj_pitanja >= MAX_QUESTIONS:
                st.warning(t["limit_warning"])
            else:
                st.session_state.messages.append({"role": "user", "content": question})
                with st.chat_message("user", avatar=":material/person:"):
                    st.markdown(question)

                persona_instruction = current_persona["prompt"]
                enriched_question = (
                    f"[Jezik: {st.session_state.lang}] "
                    f"[Uloga korisnika: {persona_instruction}]\n"
                    f"Pitanje korisnika: {question}"
                )

                history = [{"role": m["role"], "content": m["content"]} for m in st.session_state.messages[:-1]]
                with st.chat_message("assistant", avatar=":material/neurology:"):
                    try:
                        with st.spinner(t["search_spinner"]):
                            stream, sources = rag.answer(
                                client, index, enriched_question, history=history, stream=True
                            )
                        odgovor = st.write_stream(stream)
                    except Exception as e:
                        st.error(t["comm_error"].format(err=e))
                        st.stop()

                    no_source_phrases = (
                        "nemam tu informaciju",
                        "i don't have that information",
                        "i do not have that information",
                        "zdravo",
                        "pozdrav",
                        "ćao",
                        "bok",
                        "dobar dan",
                        "dobro jutro",
                        "dobro veče",
                        "hello",
                        "hi!",
                        "hi,",
                        "hi ",
                        "hey",
                        "good morning",
                        "good evening",
                        "hvala",
                        "thank you",
                        "thanks",
                        "tu sam",
                        "ja sam epipomoć",
                        "i am epipomoć",
                        "i'm epipomoć",
                    )
                    reply_lower = odgovor.strip().lower()
                    valid_sources = [] if reply_lower.startswith(no_source_phrases) or reply_lower in ("hi", "hello", "hey") else sources

                    if valid_sources:
                        clean_names = [s.replace(".md", "").replace("_", " ") for s in valid_sources]
                        st.caption(t["sources_label"] + " | ".join(clean_names))

                st.session_state.messages.append(
                    {"role": "assistant", "content": odgovor, "sources": valid_sources}
                )
                if selected_starter:
                    st.rerun()

    # ------------------------------------------------------------ PRIKAZ 2: DNEVNIK NAPADA
    else:
        diary.render_diary(t)