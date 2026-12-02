
import random

# Objective function
def fitness(x):
    return x * x

# Parameters
n = 10
iterations = 20

# Initialize cells with random solutions
cells = [random.uniform(-10, 10) for i in range(n)]

# Store best solution
best = min(cells, key=fitness)

print("Initial Best Solution:", round(best, 4))
print("Initial Fitness:", round(fitness(best), 4))

# Main algorithm
for iteration in range(iterations):

    new_cells = []

    for i in range(n):

        # Find left and right neighbors
        left = cells[(i - 1) % n]
        right = cells[(i + 1) % n]

        # Select the best neighbor
        neighbors = [cells[i], left, right]
        best_neighbor = min(neighbors, key=fitness)

        # Update cell using its best neighbor
        new_value = (cells[i] + best_neighbor) / 2

        # Add small random change
        new_value += random.uniform(-0.5, 0.5)

        new_cells.append(new_value)

    # Update all cells together
    cells = new_cells

    # Update global best
    current_best = min(cells, key=fitness)

    if fitness(current_best) < fitness(best):
        best = current_best

    if (iteration + 1) % 5 == 0:
        print("Iteration:", iteration + 1,
              "Best Fitness:", round(fitness(best), 4))

# Final result
print("\nFinal Best Solution:", round(best, 4))
print("Minimum Fitness Value:", round(fitness(best), 4))
