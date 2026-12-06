import random

graph = {
    'A': {'B': 2, 'C': 4, 'D': 3},
    'B': {'A': 2, 'C': 2, 'D': 3},
    'C': {'A': 4, 'B': 2, 'D': 2},
    'D': {'A': 3, 'B': 3, 'C': 2}
}

def fitness(route):
    return sum(graph[route[i]][route[i + 1]] for i in range(len(route) - 1))

# Initial population from your notes
nests = [
    ['A', 'B', 'C', 'D', 'A'],  # distance = 9
    ['A', 'C', 'B', 'D', 'A'],  # distance = 13
    ['A', 'B', 'D', 'C', 'A'],  # distance = 12
    ['A', 'C', 'D', 'B', 'A']   # distance = 12
]

pa = 0.25  # Discovery probability
iterations = 20

for _ in range(iterations):
    # Generate new solution via Levy flight (swap two intermediate cities)
    idx = random.randint(0, len(nests) - 1)
    new_nest = nests[idx][:]
    i, j = random.sample([1, 2, 3], 2)
    new_nest[i], new_nest[j] = new_nest[j], new_nest[i]

    # Compare with a random nest and replace if better
    rand_idx = random.randint(0, len(nests) - 1)
    if fitness(new_nest) < fitness(nests[rand_idx]):
        nests[rand_idx] = new_nest

    # Abandon worst nests and generate new routes
    nests.sort(key=fitness)
    num_abandon = max(1, int(pa * len(nests)))
    for k in range(len(nests) - num_abandon, len(nests)):
        mid = ['B', 'C', 'D']
        random.shuffle(mid)
        nests[k] = ['A'] + mid + ['A']

nests.sort(key=fitness)
best_nest = nests[0]
print("Results:")
print(" -> ".join(best_nest))
print(f"min distance = {fitness(best_nest)}")
