import itertools
from distance import route_length

def exact_tsp(cities, coords):
    """
    Berechnet die exakte optimale Lösung durch vollständige Enumeration.

    Nutzen:
    - Referenzlösung
    - Ermöglicht Laufzeitvergleich mit heuristischer Methode
    """
    if len(cities) > 10:
        raise ValueError("Exact TSP is only feasible for up to 10 cities")

    best_route = None
    best_distance = float("inf")

    for perm in itertools.permutations(cities):
        dist = route_length(list(perm), coords)
        if dist < best_distance:
            best_distance = dist
            best_route = list(perm)

    return best_route, best_distance
