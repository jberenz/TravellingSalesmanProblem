import csv

def load_cities(path=None):
    """
    Lädt Städte und deren Koordinaten.

    Aktueller Modus:
    - Nutzung lokal gehardcodeter Beispieldaten (reale Gemeindedaten)

    Späterer Modus:
    - CSV-Import durch Einkommentieren des CSV-Blocks

    Nutzen:
    - Saubere Trennung von Datenquelle und Algorithmus
    - Einfacher Wechsel zwischen Testdaten und Produktivdaten
    """

    # =========================
    # TEMPORÄRE TESTDATEN
    # =========================
    # Reale Gemeindedaten (Auszug Destatis)
    cities = [
        "Flensburg, Stadt",
        "Kiel, Landeshauptstadt",
        "Lübeck, Hansestadt",
        "Neumünster, Stadt",
        "Norderstedt, Stadt"
    ]

    coords = {
        "Flensburg, Stadt": (54.78252, 9.43751),
        "Kiel, Landeshauptstadt": (54.321775, 10.13727),
        "Lübeck, Hansestadt": (53.866269, 10.683932),
        "Neumünster, Stadt": (54.072153, 9.987844),
        "Norderstedt, Stadt": (53.704968, 9.996517)
    }

    # =========================
    # CSV-IMPORT (SPÄTER)
    # =========================
    """
    cities = []
    coords = {}

    if path is None:
        raise ValueError("CSV path must be provided")

    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            city = row["name"]
            lat = float(row["breitengrad"])
            lon = float(row["laengengrad"])

            cities.append(city)
            coords[city] = (lat, lon)
    """

    # =========================
    # Fehlerbehandlung
    # =========================
    if len(cities) < 3:
        raise ValueError("At least 3 cities are required for TSP")

    return cities, coords
