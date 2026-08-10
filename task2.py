distance = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]
def calculate_cost(path):
    cost = 0

    for i in range(len(path) - 1):
        cost += distance[path[i]][path[i + 1]]

    # Return to starting city
    cost += distance[path[-1]][path[0]]

    return cost
def get_neighbors(path):
    neighbors = []

    for i in range(1, len(path)):
        for j in range(i + 1, len(path)):
            new_path = path.copy()
            new_path[i], new_path[j] = new_path[j], new_path[i]

            neighbors.append(new_path)

    return neighbors
def hill_climbing(initial_path):

    current_path = initial_path
    current_cost = calculate_cost(current_path)

    print("Initial path:", current_path)
    print("Initial cost:", current_cost)

    while True:

        neighbors = get_neighbors(current_path)

        best_path = current_path
        best_cost = current_cost

        for path in neighbors:
            cost = calculate_cost(path)

            if cost < best_cost:
                best_path = path
                best_cost = cost
        if best_cost >= current_cost:
            break

        current_path = best_path
        current_cost = best_cost

    return current_path, current_cost
initial_path = [2, 0, 1, 3]
optimal_path, minimum_cost = hill_climbing(initial_path)

print("Optimal path:", optimal_path)
print("Minimum cost:", minimum_cost)