import time
from data_loader import load_cities
from ga_tsp import genetic_tsp
from exact_tsp import exact_tsp
from visualization import plot_route

# Städte laden (derzeit Hardcoded-Daten)
cities, coords = load_cities()

# Genetic Algorithm
print("Running Genetic Algorithm...")
start = time.time()
ga_route, ga_distance = genetic_tsp(cities, coords)
ga_runtime = time.time() - start

print(f"GA distance: {ga_distance:.2f} km")
print(f"GA runtime: {ga_runtime:.2f} seconds")

plot_route(ga_route, coords, "Genetic Algorithm TSP")

# Exakte Lösung
print("\nRunning Exact TSP...")
start = time.time()
exact_route, exact_distance = exact_tsp(cities, coords)
exact_runtime = time.time() - start

print(f"Exact distance: {exact_distance:.2f} km")
print(f"Exact runtime: {exact_runtime:.2f} seconds")

plot_route(exact_route, coords, "Exact TSP Solution")
