import streamlit as st
import pandas as pd
import datetime

# Seiteneinstellungen für mobile Geräte optimieren
st.set_page_config(page_title="Athletic Logbook", page_icon="🏋️‍♂️", layout="centered")

st.title("🏋️‍♂️ Mein Autoregulierter Trainingsplan")
st.caption("3-Monats-Blockperiodisierung & ZNS-Management")

# --- DATENSTRUKTUR (DEINE 3 BLÖCKE) ---
@st.cache_data
def get_training_data():
    # Komprimierte Repräsentation für den Code
    blocks = {
        "Block 1: Fokus Breakdance (Monat 1)": {
            "Montag": ("Breakdance (Power) + Mobility", "Fokus", "Typ A", "90 Min. Erwerb neuer Power Moves. Viele Versuche, lange Pausen. RPE 7.5."),
            "Dienstag": ("Kraft Unterkörper", "Erhaltung", "Typ A", "3x10 Kniebeugen (RPE 7), 3x10 RDLs, 2x12 Wadenheben. Weit weg vom Muskelversagen."),
            "Mittwoch": ("Aktive Erholung / Play", "Erholung", "Typ C", "60-90 Min. Lockeres Spielen draußen (Spikeball/Beachvolleyball) aus reinem Spaß."),
            "Donnerstag": ("Breakdance (Style) + Mobility", "Fokus", "Typ B", "90 Min. Volumen an Toprocks, Footwork & Go-Downs. Musikalität & Flow."),
            "Freitag": ("Kraft Oberkörper", "Erhaltung", "Typ B", "3x10 Klimmzüge, 3x10 Overhead Press (RPE 7), 3x12 Face Pulls. Core-Fokus."),
            "Samstag": ("Athletics ODER Cardio", "Erhaltung", "Typ B", "Sprint-Technik: Lauf-ABC, 4x60m Steigerungläufe (80% Speed). FLEX: Durch Hike/Bike ersetzbar."),
            "Sonntag": ("Absoluter Rest Day", "Erholung", "Typ C", "Passiver Erholungstag. FLEX: Optionale, komplett entspannte Genuss-Wanderung.")
        },
        "Block 2: Fokus Kraft & Power (Monat 2)": {
            "Montag": ("Kraft Unterkörper", "Fokus", "Typ A", "4x8 Kniebeugen (RPE 8), 4x8 Kreuzheben, 3x5 Plyo Box Jumps. Keine Dehnübungen danach!"),
            "Dienstag": ("Breakdance (Style) + Mobility", "Erhaltung", "Typ B", "75 Min. Lockerer Flow & Übergänge. Wegen Leg Day keine harten Impacts."),
            "Mittwoch": ("Aktive Erholung / Play", "Erholung", "Typ C", "60-90 Min. Lockere Runde Spikeball oder Volleyball im Sand zur Gelenkentlastung."),
            "Donnerstag": ("Kraft Oberkörper", "Fokus", "Typ A", "4x8 Weighted Pull-ups (RPE 8), 4x8 Bankdrücken, 3x10 Langhantel-Rudern."),
            "Freitag": ("Athletics (Sprints)", "Zusatz", "Typ A", "Sprint-Drills, danach 5x30m Startbeschleunigung aus Drei-Punkt-Stand (85% Intensität)."),
            "Samstag": ("Breakdance (Power) + Mobility", "Erhaltung", "Typ B", "60 Min. Kontrolliertes Wiederholen sicherer Power Moves. Keine Experimente."),
            "Sonntag": ("Absoluter Rest Day", "Erholung", "Typ C", "FLEX: Lange, entspannte Wanderung gleicht das Ausdauerkonto flexibel aus.")
        },
        "Block 3: Fokus Athletics & Engine (Monat 3)": {
            "Montag": ("Athletics (Sprints)", "Fokus", "Typ A", "Sprint-Drills. 6x50m Max-Effort Sprints bei 85-90% Intensität. Hohes Gesamtvolumen."),
            "Dienstag": ("Breakdance (Power & Style)", "Erhaltung", "Typ B", "75 Min. Ausgewogene Session (30 Min Power Moves Basics, 45 Min Style/Footwork)."),
            "Mittwoch": ("Aktive Erholung / Play", "Erholung", "Typ C", "60-90 Min. Spikeball oder Beachvolleyball. RPE < 7 zur aeroben Regeneration."),
            "Donnerstag": ("Kraft Ganzkörper (Kompakt)", "Erhaltung", "Typ B", "2x8 Kniebeugen (RPE 7), 2x8 Bankdrücken, 2x8 Klimmzüge. Reiner Reizerhalt."),
            "Freitag": ("Breakdance (Style) + Mobility", "Erhaltung", "Typ B", "75 Min. Fokus auf Musikalität, Freezes und kreative Übergänge. Niedriger Impact."),
            "Samstag": ("Cardio (Trailrun / Bike)", "Fokus", "Typ B", "120 Min. Grundlagenausdauer (Zone 2). FLEX: Durch Bergwanderung ersetzbar."),
            "Sonntag": ("Absoluter Rest Day", "Erholung", "Typ C", "FLEXIBEL: Wandern am Wochenende deckt das Ausdauersoll perfekt ab.")
        }
    }
    return blocks

data = get_training_data()

# --- APP NAVIGATION & FILTER ---
st.header("🎛️ Setup wählen")
selected_block = st.selectbox("Aktueller Trainings-Block:", list(data.keys()))

col1, col2 = st.columns(2)
with col1:
    woche = st.slider("Trainingswoche:", min_value=1, max_value=4, value=1)
with col2:
    wochentage = list(data[selected_block].keys())
    # Standardmäßig den heutigen Wochentag auswählen
    heute_idx = datetime.datetime.now().weekday()
    heute_idx = heute_idx if heute_idx < len(wochentage) else 0
    selected_day = st.selectbox("Wochentag:", wochentage, index=heute_idx)

# --- ANZEIGE DER VORGABE ---
st.divider()
disziplin, status, typ, basis_vorgabe = data[selected_block][selected_day]

st.header(f"📅 Vorgabe für {selected_day}")
st.subheader(disziplin)

# Visuelle Badges für Status und ZNS-Typ
c_stat, c_typ = st.columns(2)
with c_stat:
    if status == "Fokus":
        st.success(f"Status: {status}")
    elif status == "Erhaltung":
        st.warning(f"Status: {status}")
    else:
        st.info(f"Status: {status}")
        
with c_typ:
    if typ == "Typ A":
        st.error(f"ZNS-Belastung: {typ} (Heavy)")
    elif typ == "Typ B":
        st.warning(f"ZNS-Belastung: {typ} (Moderat)")
    else:
        st.success(f"ZNS-Belastung: {typ} (Light / Recovery)")

# Progressions-Anpassung basierend auf der Woche
st.write("**Deine heutige Trainings-Instruktion:**")
if woche == 1:
    st.info(f"**Woche 1 (Akkumulation):** {basis_vorgabe} Fahre hohes Volumen, bleibe aber kontrolliert weit weg vom Versagen.")
elif woche == 2:
    st.info(f"**Woche 2 (Intensivierung):** Gewicht/Intensität leicht steigern. Reduziere die Sätze minimal, erhöhe die RPE auf ca. 8-9.")
elif woche == 3:
    st.info(f"🔥 **Woche 3 (Peak Performance):** Maximaler Einsatz! Kompakte Session, höchste Lasten/Speeds, lange Erholungspausen. RPE 9.5.")
elif woche == 4:
    st.success(f"🧘 **Woche 4 (Strategischer Deload):** Halbierte Satzzahlen, leichte Gewichte (RPE 5-6). Reine Regeneration für dein ZNS!")

# --- INTERAKTIVES TRACKING ---
st.header("📝 Training loggen")

erledigt = st.radio("Erledigt?", ["Ja, wie vorgegeben", "Nein, Rest Day genommen", "Verschoben / Flex-Tausch"], horizontal=True)
qualitaet = st.slider("Wie war die Qualität / das Körpergefühl? (1-5)", 1, 5, 3, 
                      help="5 = Top Flow & Kraftvoll, 3 = Solide/Normal, 1 = Extrem Müde/Abgebrochen")

notizen = st.text_area("Persönliche Notizen (z.B. Gewicht eingetragen, Wanderung statt Cardio, ZNS-Gefühl):", 
                       placeholder="Hier kannst du festhalten, ob du die Flex-Regeln genutzt hast...")

if st.button("Speichern & Log eintragen"):
    st.balloons()
    st.success(f"Erfolgreich gespeichert! Qualität: {qualitaet}/5. Mach weiter so, Sportwissenschaftler!")

# --- ARCHITEKTUR-HINWEIS ---
st.divider()
st.caption("💡 **Flex-Tipp:** Wenn du am Wochenende eine lange Bergwanderung machst, logge den Tag als Cardio (Typ B/C erfüllt) und nimm dir unter der Woche dafür einen Tag komplette Ruhe!")

import os

# --- LOGIK ZUM SPEICHERN ---
log_datei = "mein_logbuch.csv"

# Speichern-Button Logik anpassen
if st.button("Speichern & Log eintragen"):
    # Neue Daten als Wörterbuch vorbereiten
    neuer_eintrag = pd.DataFrame([{
        "Datum": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
        "Block": selected_block,
        "Woche": woche,
        "Tag": selected_day,
        "Disziplin": disziplin,
        "Erledigt": erledigt,
        "Qualitaet_1_bis_5": qualitaet,
        "Notizen": notizen
    }])
    
    # In CSV-Datei schreiben (anhängen)
    if not os.path.isfile(log_datei):
        neuer_eintrag.to_csv(log_datei, index=False)
    else:
        neuer_eintrag.to_csv(log_datei, mode='a', header=False, index=False)
        
    st.balloons()
    st.success("Erfolgreich in der Datenbank gespeichert!")

# --- DATEN ANALYSIEREN & HERUNTERLADEN ---
st.divider()
st.header("📊 Daten-Analyse & Export")

if os.path.isfile(log_datei):
    # Lade die gespeicherten Daten
    df_logs = pd.read_csv(log_datei)
    
    # Zeige eine kleine Vorschau in der App
    st.write("Deine letzten Einträge:")
    st.dataframe(df_logs.tail(3))
    
    # Download Button für die Excel-Auswertung
    csv = df_logs.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📥 Komplettes Logbuch als CSV herunterladen (Für Excel)",
        data=csv,
        file_name='trainings_analyse.csv',
        mime='text/csv',
    )
else:
    st.info("Noch keine Trainingsdaten gespeichert.")