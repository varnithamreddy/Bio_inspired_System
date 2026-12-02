
import numpy as np
import matplotlib.pyplot as plt

# 1. Define the objective function
def objective(x):
    return x ** 2

# 2. Initialize parameters
num_wolves = 20
iterations = 100
lower = -10
upper = 10
dimensions = 1

# 3. Initialize wolf positions
np.random.seed(42)
wolves = np.random.uniform(
    lower, upper, (num_wolves, dimensions)
)

best_history = []

# 4. Start optimization
for t in range(iterations):

    fitness = np.array([
        objective(wolf[0]) for wolf in wolves
    ])

    # Select alpha, beta and delta wolves
    order = np.argsort(fitness)

    alpha = wolves[order[0]].copy()
    beta = wolves[order[1]].copy()
    delta = wolves[order[2]].copy()

    alpha_fitness = fitness[order[0]]

    # Parameter decreases from 2 to 0
    a = 2 - 2 * t / iterations

    # 5. Update wolf positions
    for i in range(num_wolves):

        new_positions = []

        for leader in [alpha, beta, delta]:

            r1 = np.random.rand(dimensions)
            r2 = np.random.rand(dimensions)

            A = 2 * a * r1 - a
            C = 2 * r2

            D = abs(C * leader - wolves[i])
            X = leader - A * D

            new_positions.append(X)

        wolves[i] = np.mean(new_positions, axis=0)

        # Keep wolves within search limits
        wolves[i] = np.clip(wolves[i], lower, upper)

    best_history.append(alpha_fitness)

    if (t + 1) % 10 == 0:
        print("Iteration:", t + 1,
              "Best x:", round(alpha[0], 6),
              "Fitness:", round(alpha_fitness, 8))

# 6. Find and display the best solution
fitness = np.array([
    objective(wolf[0]) for wolf in wolves
])

best_index = np.argmin(fitness)
best_solution = wolves[best_index][0]
best_value = fitness[best_index]

print("\nBest Solution:", best_solution)
print("Minimum Function Value:", best_value)

# 7. Plot convergence graph
plt.plot(range(1, iterations + 1), best_history)
plt.xlabel("Iteration")
plt.ylabel("Best Fitness")
plt.title("Grey Wolf Optimizer Convergence")
plt.grid(True)
plt.show()
