from __future__ import annotations

from typing import Dict, List, Tuple

TRAINING_DATA: Dict[str, Dict[str, Tuple[str, str, str, str]]] = {
    "Block 1: Fokus Breakdance": {
        "Montag": ("Breakdance (Power) + Mobility", "Fokus", "Typ A", "Erwerb neuer Power Moves. Viele Versuche, lange Pausen. RPE 7.5."),
        "Dienstag": ("Kraft Unterkörper", "Erhaltung", "Typ A", "Kniebeugen, RDLs, Waden. Weit weg vom Muskelversagen."),
        "Mittwoch": ("Aktive Erholung / Play", "Erholung", "Typ C", "Spielen draußen (Spikeball/Beachvolleyball) aus reinem Spaß."),
        "Donnerstag": ("Breakdance (Style)", "Fokus", "Typ B", "Volumen an Toprocks, Footwork & Go-Downs. Musikalität & Flow."),
        "Freitag": ("Kraft Oberkörper", "Erhaltung", "Typ B", "Klimmzüge, Overhead Press, Face Pulls. Core-Fokus."),
        "Samstag": ("Athletics ODER Cardio", "Erhaltung", "Typ B", "Sprint-Technik. FLEX: Durch Hike/Bike ersetzbar."),
        "Sonntag": ("Absoluter Rest Day", "Erholung", "Typ C", "FLEX: Optionale, komplett entspannte Genuss-Wanderung."),
    },
    "Block 2: Fokus Kraft & Power": {
        "Montag": ("Kraft Unterkörper", "Fokus", "Typ A", "Schwere Kniebeugen, Kreuzheben, Box Jumps. Keine Dehnübungen!"),
        "Dienstag": ("Breakdance (Style)", "Erhaltung", "Typ B", "Lockerer Flow & Übergänge. Wegen Leg Day keine harten Impacts."),
        "Mittwoch": ("Aktive Erholung / Play", "Erholung", "Typ C", "Lockere Runde Spikeball im Sand zur Gelenkentlastung."),
        "Donnerstag": ("Kraft Oberkörper", "Fokus", "Typ A", "Weighted Pull-ups, Bankdrücken, Langhantel-Rudern."),
        "Freitag": ("Athletics (Sprints)", "Zusatz", "Typ A", "Startbeschleunigung aus Drei-Punkt-Stand (85% Intensität)."),
        "Samstag": ("Breakdance (Power)", "Erhaltung", "Typ B", "Kontrolliertes Wiederholen sicherer Power Moves. Keine Experimente."),
        "Sonntag": ("Absoluter Rest Day", "Erholung", "Typ C", "FLEX: Lange, entspannte Wanderung gleicht das Ausdauerkonto aus."),
    },
    "Block 3: Fokus Athletics & Engine": {
        "Montag": ("Athletics (Sprints)", "Fokus", "Typ A", "Max-Effort Sprints bei 85-90% Intensität. Hohes Gesamtvolumen."),
        "Dienstag": ("Breakdance (Power/Style)", "Erhaltung", "Typ B", "Ausgewogene Session (Power Moves Basics & Style/Footwork)."),
        "Mittwoch": ("Aktive Erholung / Play", "Erholung", "Typ C", "Spikeball/Beachvolleyball. RPE < 7 zur aeroben Regeneration."),
        "Donnerstag": ("Kraft Ganzkörper", "Erhaltung", "Typ B", "Kompakt: Kniebeugen, Bankdrücken, Klimmzüge. Reiner Reizerhalt."),
        "Freitag": ("Breakdance (Style)", "Erhaltung", "Typ B", "Musikalität, Freezes, kreative Übergänge. Niedriger Impact."),
        "Samstag": ("Cardio (Trailrun / Bike)", "Fokus", "Typ B", "Grundlagenausdauer (Zone 2). FLEX: Durch Bergwanderung ersetzbar."),
        "Sonntag": ("Absoluter Rest Day", "Erholung", "Typ C", "FLEX: Wandern am Wochenende deckt das Ausdauersoll ab."),
    },
}

WEEK_DAYS: List[str] = ["Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag", "Sonntag"]
START_DATE = "2026-07-13"
