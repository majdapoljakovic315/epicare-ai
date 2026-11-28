# diary.py
import csv
import io
import json
from datetime import date, datetime
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parent
DIARY_FILE = ROOT / "diary_log.json"


def load_diary() -> list[dict]:
    if DIARY_FILE.exists():
        try:
            return json.loads(DIARY_FILE.read_text(encoding="utf-8"))
        except Exception:
            return []
    return []


def save_diary(entries: list[dict]) -> None:
    DIARY_FILE.write_text(json.dumps(entries, ensure_ascii=False, indent=2), encoding="utf-8")


def render_diary(t: dict) -> None:
    st.markdown(f"### {t['diary_title']}")
    st.caption(t["diary_subtitle"])

    with st.form("seizure_diary_form", clear_on_submit=True):
        c1, c2 = st.columns(2)
        with c1:
            entry_date = st.date_input(t["diary_date"], value=date.today())
            seizure_type = st.selectbox(t["diary_type"], t["diary_types"])
        with c2:
            duration_min = st.number_input(t["diary_duration"], min_value=0.5, max_value=60.0, value=1.5, step=0.5)
            sleep_hours = st.slider(t["diary_sleep"], min_value=0, max_value=12, value=7)

        triggers = st.multiselect(t["diary_triggers"], t["diary_trigger_options"])
        notes = st.text_input(t["diary_notes"])
        submitted = st.form_submit_button(t["diary_submit"], use_container_width=True)

        if submitted:
            st.session_state.diary_entries.append(
                {
                    "Datum": entry_date.strftime("%d.%m.%Y."),
                    "Vrsta napada": seizure_type,
                    "Trajanje (min)": duration_min,
                    "San (h)": sleep_hours,
                    "Okidači": ", ".join(triggers) if triggers else t["diary_not_specified"],
                    "Bilješke": notes or "—",
                }
            )
            save_diary(st.session_state.diary_entries)
            if duration_min > 5.0:
                st.warning(t["diary_warn_5min"])
            else:
                st.success(t["diary_saved"])

    if st.session_state.diary_entries:
        st.divider()
        entries = st.session_state.diary_entries
        avg_duration = sum(e["Trajanje (min)"] for e in entries) / len(entries)
        avg_sleep = sum(e["San (h)"] for e in entries) / len(entries)

        m1, m2, m3 = st.columns(3)
        m1.metric(t["diary_total"], len(entries))
        m2.metric(t["diary_avg_dur"], f"{avg_duration:.1f} min")
        m3.metric(t["diary_avg_sleep"], f"{avg_sleep:.1f} h")

        st.dataframe(entries, use_container_width=True, hide_index=True)

        csv_buffer = io.StringIO()
        writer = csv.DictWriter(csv_buffer, fieldnames=entries[0].keys())
        writer.writeheader()
        writer.writerows(entries)

        d_col1, d_col2 = st.columns([3, 1])
        with d_col1:
            st.download_button(
                t["diary_download"],
                data=csv_buffer.getvalue().encode("utf-8-sig"),
                file_name=f"epipomoc_izvjestaj_{datetime.now().strftime('%Y%m%d')}.csv",
                mime="text/csv",
                use_container_width=True,
            )
        with d_col2:
            if st.button(t["diary_clear"], use_container_width=True):
                st.session_state.diary_entries = []
                save_diary([])
                st.rerun()
    else:
        st.info(t["diary_empty"])