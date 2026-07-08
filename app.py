import streamlit as st
import pandas as pd
import datetime
import os
from streamlit_gsheets import GSheetsConnection

# --- 1. PAGE CONFIG & DESIGN ---
st.set_page_config(page_title="Athletic Logbook", page_icon="⚡", layout="centered")

# Custom CSS für einen modernen, sportlichen Dark-Look
st.markdown("""
    <style>
    .main-header { font-size: 2.2rem; font-weight: 800; color: #E2E8F0; margin-bottom: 0px; }
    .sub-header { font-size: 1rem; color: #94A3B8; margin-bottom: 2rem; }
    .info-card {
        background-color: #1E293B; 
        padding: 20px; 
        border-radius: 12px; 
        margin-bottom: 20px;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
    }
    .badge-heavy { background-color: #EF4444; color: white; padding: 4px 10px; border-radius: 6px; font-weight: bold; font-size: 0.8rem; }
    .badge-mod { background-color: #F59E0B; color: white; padding: 4px 10px; border-radius: 6px; font-weight: bold; font-size: 0.8rem; }
    .badge-light { background-color: #10B981; color: white; padding: 4px 10px; border-radius: 6px; font-weight: bold; font-size: 0.8rem; }
    </style>
""", unsafe_allow_html=True)

st.markdown('<p class="main-header">⚡ Athletic Tracker</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">ZNS-Management & Blockperiodisierung</p>', unsafe_allow_html=True)

# --- 2. DATENSTRUKTUR ---
@st.cache_data
def get_training_data():
    return {
        "Block 1: Fokus Breakdance": {
            "Montag": ("Breakdance (Power) + Mobility", "Fokus", "Typ A", "Erwerb neuer Power Moves. Viele Versuche, lange Pausen. RPE 7.5."),
            "Dienstag": ("Kraft Unterkörper", "Erhaltung", "Typ A", "Kniebeugen, RDLs, Waden. Weit weg vom Muskelversagen."),
            "Mittwoch": ("Aktive Erholung / Play", "Erholung", "Typ C", "Spielen draußen (Spikeball/Beachvolleyball) aus reinem Spaß."),
            "Donnerstag": ("Breakdance (Style)", "Fokus", "Typ B", "Volumen an Toprocks, Footwork & Go-Downs. Musikalität & Flow."),
            "Freitag": ("Kraft Oberkörper", "Erhaltung", "Typ B", "Klimmzüge, Overhead Press, Face Pulls. Core-Fokus."),
            "Samstag": ("Athletics ODER Cardio", "Erhaltung", "Typ B", "Sprint-Technik. FLEX: Durch Hike/Bike ersetzbar."),
            "Sonntag": ("Absoluter Rest Day", "Erholung", "Typ C", "FLEX: Optionale, komplett entspannte Genuss-Wanderung.")
        },
        "Block 2: Fokus Kraft & Power": {
            "Montag": ("Kraft Unterkörper", "Fokus", "Typ A", "Schwere Kniebeugen, Kreuzheben, Box Jumps. Keine Dehnübungen!"),
            "Dienstag": ("Breakdance (Style)", "Erhaltung", "Typ B", "Lockerer Flow & Übergänge. Wegen Leg Day keine harten Impacts."),
            "Mittwoch": ("Aktive Erholung / Play", "Erholung", "Typ C", "Lockere Runde Spikeball im Sand zur Gelenkentlastung."),
            "Donnerstag": ("Kraft Oberkörper", "Fokus", "Typ A", "Weighted Pull-ups, Bankdrücken, Langhantel-Rudern."),
            "Freitag": ("Athletics (Sprints)", "Zusatz", "Typ A", "Startbeschleunigung aus Drei-Punkt-Stand (85% Intensität)."),
            "Samstag": ("Breakdance (Power)", "Erhaltung", "Typ B", "Kontrolliertes Wiederholen sicherer Power Moves. Keine Experimente."),
            "Sonntag": ("Absoluter Rest Day", "Erholung", "Typ C", "FLEX: Lange, entspannte Wanderung gleicht das Ausdauerkonto aus.")
        },
        "Block 3: Fokus Athletics & Engine": {
            "Montag": ("Athletics (Sprints)", "Fokus", "Typ A", "Max-Effort Sprints bei 85-90% Intensität. Hohes Gesamtvolumen."),
            "Dienstag": ("Breakdance (Power/Style)", "Erhaltung", "Typ B", "Ausgewogene Session (Power Moves Basics & Style/Footwork)."),
            "Mittwoch": ("Aktive Erholung / Play", "Erholung", "Typ C", "Spikeball/Beachvolleyball. RPE < 7 zur aeroben Regeneration."),
            "Donnerstag": ("Kraft Ganzkörper", "Erhaltung", "Typ B", "Kompakt: Kniebeugen, Bankdrücken, Klimmzüge. Reiner Reizerhalt."),
            "Freitag": ("Breakdance (Style)", "Erhaltung", "Typ B", "Musikalität, Freezes, kreative Übergänge. Niedriger Impact."),
            "Samstag": ("Cardio (Trailrun / Bike)", "Fokus", "Typ B", "Grundlagenausdauer (Zone 2). FLEX: Durch Bergwanderung ersetzbar."),
            "Sonntag": ("Absoluter Rest Day", "Erholung", "Typ C", "FLEX: Wandern am Wochenende deckt das Ausdauersoll ab.")
        }
    }

data = get_training_data()

# --- 3. UI NAVIGATION ---
col1, col2 = st.columns(2)
with col1:
    selected_block = st.selectbox("📌 Zyklus", list(data.keys()))
    woche = st.selectbox("📆 Woche", [1, 2, 3, 4], format_func=lambda x: f"Woche {x}")
with col2:
    heute_idx = datetime.datetime.now().weekday()
    selected_day = st.selectbox("📍 Wochentag", list(data[selected_block].keys()), index=heute_idx if heute_idx < 7 else 0)

# Daten abgreifen
disziplin, status, typ, vorgabe = data[selected_block][selected_day]

# --- 4. WORKOUT INFO CARD ---
st.markdown('<div class="info-card">', unsafe_allow_html=True)
st.subheader(f"🏋️‍♂️ {disziplin}")

# ZNS Badge Logik
badge_class = "badge-heavy" if typ == "Typ A" else "badge-mod" if typ == "Typ B" else "badge-light"
st.markdown(f'<span class="{badge_class}">🧠 ZNS: {typ}</span> &nbsp;&nbsp; 🎯 <b>Status:</b> {status}', unsafe_allow_html=True)

st.write("") # Spacer
st.write(f"📝 **Fokus:** {vorgabe}")

# Dynamische Progressions-Tipps je nach Woche
if woche == 1:
    st.info("💡 **Akkumulation:** Hohes Volumen, moderate Intensität. Finde deinen Groove für den neuen Block.")
elif woche == 2:
    st.info("💡 **Intensivierung:** Gewicht/Tempo leicht erhöhen. RPE geht hoch auf 8-9.")
elif woche == 3:
    st.error("🔥 **Peak Performance:** All out! Schwerste Lasten, meiste Power. ZNS ist am Limit.")
else:
    st.success("🧘 **Deload:** Halbiertes Volumen. Aktive Erholung. Tanke neue Kraft.")

st.markdown('</div>', unsafe_allow_html=True)

# --- 5. LOGGING FORMULAR (Das löst das Duplicate ID Problem) ---
# WICHTIG: Gib die URL zu deinem Sheet unten bei sheet_url ein!
sheet_url = "https://docs.google.com/spreadsheets/d/DEINE_SHEET_ID_HIER/edit"

with st.form(key="log_form"):
    st.subheader("📊 Session eintragen")
    
    erledigt = st.radio("Erledigt?", ["✅ Ja", "🔄 Verschoben / Flex", "❌ Nein / Rest Day"], horizontal=True)
    qualitaet = st.slider("Körpergefühl & Qualität (1=Schlecht, 5=Top Flow)", 1, 5, 3)
    notizen = st.text_area("Notizen (z.B. Gewichte, Schmerzen, RPE)", placeholder="Lief heute extrem gut...")
    
    # Der Submit Button gehört fest zur Form
    submit_btn = st.form_submit_button("💾 In Google Sheets speichern", use_container_width=True)
    
    if submit_btn:
        try:
            # Verbindung zu GSheets aufbauen
            conn = st.connection("gsheets", type=GSheetsConnection)
            
            # Bestehende Daten laden
            try:
                df_existing = conn.read(spreadsheet=sheet_url, worksheet="Log")
            except:
                df_existing = pd.DataFrame(columns=["Datum", "Block", "Woche", "Tag", "Disziplin", "Erledigt", "Qualitaet", "Notizen"])
            
            # Neuen Eintrag generieren
            neuer_eintrag = pd.DataFrame([{
                "Datum": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
                "Block": selected_block,
                "Woche": woche,
                "Tag": selected_day,
                "Disziplin": disziplin,
                "Erledigt": erledigt,
                "Qualitaet": qualitaet,
                "Notizen": notizen
            }])
            
            # Zusammenfügen und updaten
            df_updated = pd.concat([df_existing, neuer_eintrag], ignore_index=True)
            conn.update(spreadsheet=sheet_url, worksheet="Log", data=df_updated)
            st.cache_data.clear()
            
            st.success("✅ Training erfolgreich in der Datenbank geloggt!")
            st.balloons()
            
        except Exception as e:
            st.error(f"Fehler bei der Verbindung zu Google Sheets. Hast du die Secrets eingerichtet und die Sheet-URL im Code angepasst? Details: {e}")