import random

cities = ['A', 'B', 'C', 'D', 'E']
row0 = [0, 10, 25, 30, 20]
row1 = [10, 0, 15, 35, 25]
row2 = [25, 15, 0, 20, 30]
row3 = [30, 35, 20, 0, 10]
row4 = [20, 25, 30, 10, 0]

dist_matrix = [row0, row1, row2, row3, row4]


num_ants = 10
iterations = 50
alpha = 1
beta = 3
rho = 0.5
n = len(cities)

pheromone = [[0.1 for _ in range(n)] for _ in range(n)]

def route_distance(route):
    dist = 0
    for i in range(len(route) - 1):
        dist += dist_matrix[route[i]][route[i + 1]]
    return dist

best_route = None
best_distance = float('inf')

for _ in range(iterations):
    all_routes = []
    for _ in range(num_ants):
        visited = [0]  # Start at City A (index 0)
        while len(visited) < n:
            curr = visited[-1]
            unvisited = [c for c in range(n) if c not in visited]
            probs = []
            for nxt in unvisited:
                tau = pheromone[curr][nxt] ** alpha
                eta = (1.0 / dist_matrix[curr][nxt]) ** beta
                probs.append(tau * eta)
            total = sum(probs)
            probs = [p / total for p in probs]
            next_city = random.choices(unvisited, weights=probs, k=1)[0]
            visited.append(next_city)
        visited.append(0)  # Return to A
        d = route_distance(visited)
        all_routes.append((visited, d))
        if d < best_distance:
            best_distance = d
            best_route = visited[:]

    # Evaporate and deposit pheromones
    for i in range(n):
        for j in range(n):
            pheromone[i][j] *= (1 - rho)
    for route, d in all_routes:
        deposit = 1.0 / d
        for i in range(len(route) - 1):
            u, v = route[i], route[i + 1]
            pheromone[u][v] += deposit
            pheromone[v][u] += deposit

named_route = " -> ".join(cities[i] for i in best_route)
print(f"Best Route : {named_route}")
print(f"L = {best_distance}")
print(f"Fitness = {1 / best_distance:.5f}")
