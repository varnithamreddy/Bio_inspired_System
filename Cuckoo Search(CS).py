
import numpy as np
import math
import matplotlib.pyplot as plt

# 1. Define the objective function
def objective(x):
    return x * x

# 2. Initialize parameters
n = 25
iterations = 100
pa = 0.25
lower = -10
upper = 10
alpha = 0.01
beta = 1.5

# 3. Initialize nests
np.random.seed(42)
nests = np.random.uniform(lower, upper, n)
fitness = np.array([objective(x) for x in nests])

best_index = np.argmin(fitness)
best_nest = nests[best_index]
best_fitness = fitness[best_index]
history = []

# 4. Generate Levy flight step
def levy_flight():
    sigma = (
        math.gamma(1 + beta) * math.sin(math.pi * beta / 2)
        / (
            math.gamma((1 + beta) / 2)
            * beta * 2 ** ((beta - 1) / 2)
        )
    ) ** (1 / beta)

    u = np.random.normal(0, sigma)
    v = np.random.normal(0, 1)

    return u / (abs(v) ** (1 / beta) + 1e-10)

# 5. Cuckoo Search iterations
for t in range(iterations):

    for i in range(n):
        step = levy_flight()

        new_nest = nests[i] + alpha * step * (
            nests[i] - best_nest
        )
        new_nest = np.clip(new_nest, lower, upper)
        new_fitness = objective(new_nest)

        j = np.random.randint(n)

        if new_fitness < fitness[j]:
            nests[j] = new_nest
            fitness[j] = new_fitness

    # 6. Abandon worst nests
    count = int(pa * n)
    worst = np.argsort(fitness)[-count:]

    for i in worst:
        nests[i] = np.random.uniform(lower, upper)
        fitness[i] = objective(nests[i])

    # 7. Update best solution
    best_index = np.argmin(fitness)

    if fitness[best_index] < best_fitness:
        best_nest = nests[best_index]
        best_fitness = fitness[best_index]

    history.append(best_fitness)

    if (t + 1) % 10 == 0:
        print("Iteration:", t + 1,
              "Best x:", round(best_nest, 6),
              "Fitness:", round(best_fitness, 8))

# 8. Display final result
print("\nBest Solution:", best_nest)
print("Minimum Function Value:", best_fitness)

# 9. Plot convergence
plt.plot(range(1, iterations + 1), history)
plt.xlabel("Iteration")
plt.ylabel("Best Fitness")
plt.title("Cuckoo Search Optimization")
plt.grid(True)
plt.show()
