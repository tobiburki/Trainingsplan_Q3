from __future__ import annotations

import datetime as dt
from pathlib import Path
from typing import Dict, List, Tuple

import pandas as pd
import streamlit as st

from src.data import START_DATE, TRAINING_DATA, WEEK_DAYS
from src.storage import DEFAULT_CSV, append_entry, load_entries


def render_header() -> None:
    st.set_page_config(page_title="Athletic Logbook", page_icon="⚡", layout="wide")
    st.markdown(
        """
        <style>
        .main { padding-top: 1rem; }
        .block-container { padding-top: 1rem; }
        .hero-card {
            background: linear-gradient(135deg, #111827 0%, #1f2937 100%);
            border-radius: 18px;
            padding: 1.25rem 1.3rem;
            margin-bottom: 1rem;
            box-shadow: 0 10px 20px rgba(0,0,0,0.18);
        }
        .pill {
            display: inline-block;
            padding: 0.28rem 0.6rem;
            border-radius: 999px;
            font-size: 0.8rem;
            font-weight: 700;
            margin-right: 0.4rem;
            margin-bottom: 0.4rem;
        }
        .pill-a { background: #ef4444; color: white; }
        .pill-b { background: #f59e0b; color: white; }
        .pill-c { background: #10b981; color: white; }
        .card { background: #0f172a; border: 1px solid #334155; border-radius: 14px; padding: 1rem; }
        </style>
        """,
        unsafe_allow_html=True,
    )
    st.markdown(
        """
        <div class="hero-card">
            <h1 style="margin:0; color:#f8fafc;">⚡ Trainingsplan Q3</h1>
            <p style="margin:0.25rem 0 0; color:#cbd5e1;">Ein klarer Wochenplan, ein Kalenderblick und lokale Speicherung deiner Einträge.</p>
            <p style="margin:0.35rem 0 0; color:#93c5fd;">Start der Trainingswoche: Montag, 13.07.2026</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


@st.cache_data(show_spinner=False)
def get_plan_data() -> Dict[str, Dict[str, Tuple[str, str, str, str]]]:
    return TRAINING_DATA


@st.cache_data(show_spinner=False)
def get_saved_entries() -> List[Dict[str, str]]:
    return load_entries(DEFAULT_CSV)


def render_controls(data: Dict[str, Dict[str, Tuple[str, str, str, str]]]) -> Tuple[str, int, str]:
    left, right = st.columns([1.2, 1])
    with left:
        selected_block = st.selectbox("📌 Zyklus", list(data.keys()))
    with right:
        selected_week = st.selectbox("📆 Woche", [1, 2, 3, 4], format_func=lambda x: f"Woche {x}")

    today = dt.datetime.now().date()
    start_date = dt.datetime.strptime(START_DATE, "%Y-%m-%d").date()
    day_index = (today - start_date).days % 7
    selected_day = st.selectbox("📍 Wochentag", WEEK_DAYS, index=day_index)
    return selected_block, selected_week, selected_day


def render_plan_card(selected_block: str, selected_week: int, selected_day: str, data: Dict[str, Dict[str, Tuple[str, str, str, str]]]) -> None:
    disziplin, status, typ, vorgabe = data[selected_block][selected_day]

    badge_class = "pill pill-a" if typ == "Typ A" else "pill pill-b" if typ == "Typ B" else "pill pill-c"
    st.markdown(f"<div class='card'><h3 style='margin-top:0;'>🏋️‍♂️ {disziplin}</h3><p><span class='{badge_class}'>🧠 ZNS: {typ}</span><span class='pill pill-c'>🎯 Status: {status}</span></p><p style='color:#e2e8f0;'>{vorgabe}</p></div>", unsafe_allow_html=True)

    if selected_week == 1:
        st.info("💡 Akkumulation: Hohes Volumen, moderate Intensität. Finde deinen Groove für den neuen Block.")
    elif selected_week == 2:
        st.info("💡 Intensivierung: Gewicht oder Tempo leicht erhöhen. RPE geht hoch auf 8-9.")
    elif selected_week == 3:
        st.error("🔥 Peak Performance: Die Last ist am höchsten. Achte auf Erholung und Form.")
    else:
        st.success("🧘 Deload: Weniger Volumen, mehr Regeneration und Qualität.")


def render_calendar(data: Dict[str, Dict[str, Tuple[str, str, str, str]]]) -> None:
    st.subheader("🗓️ Kalenderansicht")
    weeks = []
    for week in range(1, 5):
        week_days = []
        for day in WEEK_DAYS:
            disziplin, status, typ, _ = data[list(data.keys())[0]][day]
            week_days.append((day, disziplin, status, typ))
        weeks.append((week, week_days))

    for week, week_days in weeks:
        st.markdown(f"### Woche {week}")
        cols = st.columns(7)
        for idx, (day, disziplin, status, typ) in enumerate(week_days):
            with cols[idx]:
                badge = "🟥" if typ == "Typ A" else "🟧" if typ == "Typ B" else "🟩"
                st.markdown(f"<div class='card'><strong>{badge} {day}</strong><br/>{disziplin}<br><small>{status}</small></div>", unsafe_allow_html=True)


def render_log_form(selected_block: str, selected_week: int, selected_day: str, disziplin: str) -> None:
    st.subheader("📝 Session eintragen")
    with st.form("log_form"):
        status = st.radio("Erledigt?", ["✅ Ja", "🔄 Verschoben / Flex", "❌ Nein / Rest Day"], horizontal=True)
        quality = st.slider("Körpergefühl & Qualität", 1, 5, 3)
        notes = st.text_area("Notizen", placeholder="Lief heute extrem gut...")
        submitted = st.form_submit_button("💾 Lokal speichern", use_container_width=True)

        if submitted:
            entry = {
                "date": dt.datetime.now().strftime("%Y-%m-%d"),
                "week": selected_week,
                "day": selected_day,
                "plan": disziplin,
                "status": status,
                "quality": quality,
                "notes": notes,
            }
            append_entry(entry)
            st.success("✅ Eintrag wurde lokal in der CSV-Datei gespeichert.")
            st.cache_data.clear()
            st.rerun()


def render_history() -> None:
    st.subheader("📜 Verlauf")
    entries = get_saved_entries()
    if not entries:
        st.info("Noch keine Einträge gespeichert. Nutze das Formular, um deinen ersten Eintrag zu erfassen.")
        return

    df = pd.DataFrame(entries)
    st.dataframe(df, use_container_width=True, hide_index=True)


def main() -> None:
    render_header()
    data = get_plan_data()
    selected_block, selected_week, selected_day = render_controls(data)
    disziplin, _, _, _ = data[selected_block][selected_day]

    left, right = st.columns([1.5, 1])
    with left:
        render_plan_card(selected_block, selected_week, selected_day, data)
    with right:
        render_log_form(selected_block, selected_week, selected_day, disziplin)

    render_calendar(data)
    render_history()


if __name__ == "__main__":
    main()
