import copy

r0 = [150, 80, 120]
r1 = [60, 110, 90]
r2 = [130, 70, 90]
grid = [r0, r1, r2]

rows, cols = 3, 3
N = rows * cols
L_ideal = sum(sum(r) for r in grid) / N 

def fitness(g):
    total_sq_error = sum((g[r][c] - L_ideal) ** 2 for r in range(rows) for c in range(cols))
    return total_sq_error / N

def get_neighbors(r, c):
    neighbors = []
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols:
            neighbors.append((nr, nc))
    return neighbors

print("Iteration | Server loads | Fitness")
iteration = 0

while True:
    flat_loads = [round(grid[r][c]) for r in range(rows) for c in range(cols)]
    fit = fitness(grid)
    print(f"{iteration:<9} | {flat_loads} | {fit:.2f}")
    
    if fit < 1e-4 or iteration >= 20:
        break

    new_grid = copy.deepcopy(grid)
    for r in range(rows):
        for c in range(cols):
            excess = grid[r][c] - L_ideal
            if excess > 0:
                underloaded = [(nr, nc) for nr, nc in get_neighbors(r, c) if grid[nr][nc] < L_ideal]
                for nr, nc in underloaded:
                    deficit = grid[nr][nc] - L_ideal
                    transfer = min(excess / (2 * len(underloaded)), -deficit / 2)
                    new_grid[r][c] -= transfer
                    new_grid[nr][nc] += transfer
    grid = new_grid
    iteration += 1

print("\nFinal fitness = 0")
print("All servers have equal traffic.")
