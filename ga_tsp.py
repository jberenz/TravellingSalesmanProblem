import random
from distance import route_length

def init_population(cities, population_size):
    """
    Erzeugt eine zufällige Startpopulation.

    Nutzen:
    - Startpunkt des Genetic Algorithm
    - Hohe Diversität verhindert frühe Konvergenz
    """
    return [random.sample(cities, len(cities)) for _ in range(population_size)]


def selection(population, scores, k=3):
    """
    Tournament Selection.

    Nutzen:
    - Gute Lösungen haben höhere Überlebenschance
    - Schlechte Lösungen werden nicht sofort ausgeschlossen
    """
    candidates = random.sample(list(zip(population, scores)), k)
    return min(candidates, key=lambda x: x[1])[0]


def crossover(parent1, parent2):
    """
    Order Crossover (OX).

    Nutzen:
    - Erzeugt gültige Permutationen
    - Bewahrt Teilstrukturen der Eltern
    """
    start, end = sorted(random.sample(range(len(parent1)), 2))

    child = [None] * len(parent1)
    child[start:end] = parent1[start:end]

    remaining = [c for c in parent2 if c not in child]

    index = 0
    for i in range(len(child)):
        if child[i] is None:
            child[i] = remaining[index]
            index += 1

    return child


def mutate(route, mutation_rate=0.02):
    """
    Swap-Mutation.

    Nutzen:
    - Verhindert lokale Optima
    - Erhält gültige Routen
    """
    if random.random() < mutation_rate:
        i, j = random.sample(range(len(route)), 2)
        route[i], route[j] = route[j], route[i]


def genetic_tsp(cities, coords, generations=600, population_size=300):
    """
    Hauptlogik des Genetic Algorithm für das TSP.

    Nutzen:
    - Iterative Verbesserung der Lösung
    - Liefert gute Näherung bei geringer Laufzeit
    """
    population = init_population(cities, population_size)
    best_route = None
    best_distance = float("inf")

    for _ in range(generations):
        scores = [route_length(route, coords) for route in population]

        for i, score in enumerate(scores):
            if score < best_distance:
                best_distance = score
                best_route = population[i][:]

        new_population = []
        while len(new_population) < population_size:
            p1 = selection(population, scores)
            p2 = selection(population, scores)

            child = crossover(p1, p2)
            mutate(child)

            new_population.append(child)

        population = new_population

    return best_route, best_distance
