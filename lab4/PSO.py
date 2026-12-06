import random

processes = ['P1', 'P2', 'P3', 'P4', 'P5']
burst_times = {'P1': 8, 'P2': 3, 'P3': 6, 'P4': 2, 'P5': 4}
n = len(processes)

def calculate_awt(sequence):
    waiting_time = 0
    total_waiting_time = 0
    for i in range(len(sequence) - 1):
        waiting_time += burst_times[sequence[i]]
        total_waiting_time += waiting_time
    return total_waiting_time / len(sequence)

# Initial particles from your handwritten example
particles = [
    ['P1', 'P2', 'P3', 'P4', 'P5'],  # AWT = 11.0
    ['P4', 'P2', 'P5', 'P3', 'P1'],  # AWT = 6.2
    ['P3', 'P1', 'P5', 'P2', 'P4']   # AWT = 11.8
]

pbest = [p[:] for p in particles]
pbest_scores = [calculate_awt(p) for p in particles]

gbest_idx = pbest_scores.index(min(pbest_scores))
gbest = pbest[gbest_idx][:]
gbest_score = pbest_scores[gbest_idx]

max_iter = 10
w_max, w_min = 0.9, 0.4
c1 = c2 = 1.5
r1 = r2 = 0.5

for t in range(1, max_iter + 1):
    w = w_max - ((w_max - w_min) / max_iter) * t
    for i in range(len(particles)):
        # Discrete swap-based velocity update toward pbest and gbest
        curr = particles[i][:]
        if random.random() < c1 * r1:
            idx = random.randint(0, n - 1)
            target_val = pbest[i][idx]
            swap_idx = curr.index(target_val)
            curr[idx], curr[swap_idx] = curr[swap_idx], curr[idx]
        if random.random() < c2 * r2:
            idx = random.randint(0, n - 1)
            target_val = gbest[idx]
            swap_idx = curr.index(target_val)
            curr[idx], curr[swap_idx] = curr[swap_idx], curr[idx]
        
        particles[i] = curr
        score = calculate_awt(curr)
        if score < pbest_scores[i]:
            pbest_scores[i] = score
            pbest[i] = curr[:]
            if score < gbest_score:
                gbest_score = score
                gbest = curr[:]

print("Final sequence =", " -> ".join(gbest))
print(f"Minimum Average Waiting Time (AWT) = {gbest_score:.1f} ms")
