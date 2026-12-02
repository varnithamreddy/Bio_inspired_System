
import math
import random
import matplotlib.pyplot as plt

# Step 1: Define cities using coordinates
cities = {
    "C1": (0, 0),
    "C2": (4, 0),
    "C3": (5, 3),
    "C4": (1, 4)
}

names = list(cities.keys())
n = len(names)

# Step 2: Initialize ACO parameters
num_ants = 4
iterations = 10
alpha = 1.0       # Importance of pheromone
beta = 2.0        # Importance of distance
rho = 0.5         # Evaporation rate
Q = 100           # Pheromone deposit constant

random.seed(42)

# Calculate distance between every pair of cities
distance = [[0] * n for _ in range(n)]

for i in range(n):
    for j in range(n):
        x1, y1 = cities[names[i]]
        x2, y2 = cities[names[j]]
        distance[i][j] = math.sqrt(
            (x2 - x1)**2 + (y2 - y1)**2
        )

# Initial pheromone on every edge
pheromone = [[1.0] * n for _ in range(n)]

best_route = None
best_distance = float("inf")

# Step 3: Construct routes using ants
for iteration in range(iterations):
    all_routes = []

    for ant in range(num_ants):
        start = random.randrange(n)
        route = [start]
        unvisited = list(range(n))
        unvisited.remove(start)

        while unvisited:
            current = route[-1]
            weights = []

            for city in unvisited:
                p = pheromone[current][city] ** alpha
                h = (1 / distance[current][city]) ** beta
                weights.append(p * h)

            total = sum(weights)
            probabilities = [w / total for w in weights]

            next_city = random.choices(
                unvisited, weights=probabilities, k=1
            )[0]

            route.append(next_city)
            unvisited.remove(next_city)

        # Return to the starting city
        route.append(start)

        # Calculate total tour distance
        length = 0
        for i in range(len(route) - 1):
            length += distance[route[i]][route[i + 1]]

        all_routes.append((route, length))

        if length < best_distance:
            best_distance = length
            best_route = route[:]

    # Step 4: Evaporate pheromones
    for i in range(n):
        for j in range(n):
            pheromone[i][j] *= (1 - rho)

    # Deposit pheromones based on route quality
    for route, length in all_routes:
        deposit = Q / length

        for i in range(len(route) - 1):
            a = route[i]
            b = route[i + 1]

            pheromone[a][b] += deposit
            pheromone[b][a] += deposit

    print("Iteration", iteration + 1,
          "- Best distance:", round(best_distance, 2))

# Step 5: Display the best solution
best_names = [names[i] for i in best_route]

print("\nBest route:", " -> ".join(best_names))
print("Shortest distance:", round(best_distance, 2),
      "coordinate units")

# Step 6: Plot the best route
for name, (x, y) in cities.items():
    plt.scatter(x, y, s=100)
    plt.text(x + 0.1, y + 0.1, name)

for i in range(len(best_route) - 1):
    a = cities[names[best_route[i]]]
    b = cities[names[best_route[i + 1]]]

    plt.plot([a[0], b[0]], [a[1], b[1]], "b-")

plt.title("ACO - Best Traveling Salesman Route")
plt.xlabel("X Coordinate")
plt.ylabel("Y Coordinate")
plt.grid(True)
plt.show()
