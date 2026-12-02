
import random
import matplotlib.pyplot as plt

# Objective function
def fitness(x):
    return x * x

# Convert binary genes into numerical value
def express(chromosome):
    value = int("".join(map(str, chromosome)), 2)
    return -10 + (value / 255) * 20

# Parameters
population_size = 10
generations = 20
mutation_rate = 0.02
crossover_rate = 0.8
gene_length = 8

# Generate random population
population = [
    [random.randint(0, 1) for j in range(gene_length)]
    for i in range(population_size)
]

best_fitness = float('inf')
best_solution = 0
fitness_history = []

# Main algorithm
for gen in range(generations):

    # Gene expression and fitness calculation
    values = [express(ch) for ch in population]
    scores = [fitness(x) for x in values]

    # Find best solution
    index = scores.index(min(scores))

    if scores[index] < best_fitness:
        best_fitness = scores[index]
        best_solution = values[index]

    fitness_history.append(best_fitness)

    # Selection, crossover and mutation
    new_population = []

    # Elitism: keep the best chromosome
    new_population.append(population[index][:])

    while len(new_population) < population_size:

        # Select two parents
        p1 = random.choice(population)
        p2 = random.choice(population)

        # Crossover
        child1 = p1[:]
        child2 = p2[:]

        if random.random() < crossover_rate:
            point = random.randint(1, gene_length - 1)
            child1 = p1[:point] + p2[point:]
            child2 = p2[:point] + p1[point:]

        # Mutation
        for child in [child1, child2]:
            for j in range(gene_length):
                if random.random() < mutation_rate:
                    child[j] = 1 - child[j]

        new_population.append(child1)

        if len(new_population) < population_size:
            new_population.append(child2)

    population = new_population

    if (gen + 1) % 5 == 0:
        print("Generation:", gen + 1,
              "Best Fitness:", round(best_fitness, 4))

# Final result
print("\nBest Solution:", round(best_solution, 4))
print("Minimum Fitness:", round(best_fitness, 4))

# Convergence graph
plt.plot(range(1, generations + 1),
         fitness_history, marker='o')

plt.xlabel("Generations")
plt.ylabel("Best Fitness Value")
plt.title("Gene Expression Algorithm")
plt.grid(True)
plt.show()
