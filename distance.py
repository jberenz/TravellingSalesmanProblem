import math

def haversine(c1, c2):
    """
    Berechnet die reale Entfernung zwischen zwei geografischen Punkten
    mithilfe der Haversine-Formel.

    Nutzen:
    - Realistische Distanzberechnung auf der Erdoberfläche
    - Wichtig für reale Städte (keine euklidische Näherung)
    """
    R = 6371  # Erdradius in Kilometern

    lat1, lon1 = map(math.radians, c1)
    lat2, lon2 = map(math.radians, c2)

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = math.sin(dlat / 2) ** 2 + \
        math.cos(lat1) * math.cos(lat2) * math.sin(dlon / 2) ** 2

    return 2 * R * math.asin(math.sqrt(a))


def route_length(route, coords):
    """
    Berechnet die Gesamtdistanz einer Rundreise.

    Nutzen:
    - Zielfunktion des Travelling Salesman Problems
    - Grundlage für Fitnessbewertung im Genetic Algorithm
    """
    distance = 0

    for i in range(len(route)):
        city_a = coords[route[i]]
        city_b = coords[route[(i + 1) % len(route)]]
        distance += haversine(city_a, city_b)

    return distance
