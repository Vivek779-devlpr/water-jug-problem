from collections import deque


def get_next_states(state, capacity_a, capacity_b):
    """Return all valid states reachable in one operation."""
    a, b = state
    return [
        (capacity_a, b),                 # Fill jug A
        (a, capacity_b),                 # Fill jug B
        (0, b),                          # Empty jug A
        (a, 0),                          # Empty jug B
        (a - min(a, capacity_b - b), b + min(a, capacity_b - b)),  # A -> B
        (a + min(b, capacity_a - a), b - min(b, capacity_a - a)),  # B -> A
    ]


def search(capacity_a, capacity_b, target, algorithm="bfs"):
    """
    Search the state space using BFS or DFS.
    Returns a list of states from the initial state to a goal state,
    or None if the target cannot be reached.
    """
    if capacity_a < 0 or capacity_b < 0 or target < 0:
        raise ValueError("Capacities and target must be non-negative.")
    if target > max(capacity_a, capacity_b):
        return None
    if target == 0:
        return [(0, 0)]
    if algorithm not in ("bfs", "dfs"):
        raise ValueError("Algorithm must be 'bfs' or 'dfs'.")

    start = (0, 0)
    frontier = deque([start])
    parent = {start: None}

    while frontier:
        current = frontier.popleft() if algorithm == "bfs" else frontier.pop()

        if current[0] == target or current[1] == target:
            path = []
            node = current
            while node is not None:
                path.append(node)
                node = parent[node]
            return list(reversed(path))

        for next_state in get_next_states(current, capacity_a, capacity_b):
            if next_state not in parent:
                parent[next_state] = current
                frontier.append(next_state)

    return None


def describe_transition(previous, current):
    """Describe the operation responsible for a state transition."""
    a1, b1 = previous
    a2, b2 = current

    if a2 > a1 and b2 == b1:
        return "Fill Jug A"
    if b2 > b1 and a2 == a1:
        return "Fill Jug B"
    if a2 < a1 and b2 == b1:
        return "Empty Jug A"
    if b2 < b1 and a2 == a1:
        return "Empty Jug B"
    if a2 < a1 and b2 > b1:
        return "Pour water from Jug A to Jug B"
    if a2 > a1 and b2 < b1:
        return "Pour water from Jug B to Jug A"
    return "No operation"


def display_solution(path):
    if path is None:
        print(f"\nNo solution exists for the given capacities and target.")
        return

    print("\nSolution path:")
    print(f"Step 0: Start                 -> Jug A = {path[0][0]}, Jug B = {path[0][1]}")
    for step, (previous, current) in enumerate(zip(path, path[1:]), start=1):
        operation = describe_transition(previous, current)
        print(
            f"Step {step}: {operation:<28} -> "
            f"Jug A = {current[0]}, Jug B = {current[1]}"
        )

    print(f"\nTotal transitions: {len(path) - 1}")
    print(f"Goal reached: {path[-1]}")


def main():
    print("WATER JUG PROBLEM - STATE SPACE SEARCH")
    try:
        capacity_a = int(input("Enter capacity of Jug A: "))
        capacity_b = int(input("Enter capacity of Jug B: "))
        target = int(input("Enter target quantity: "))
        algorithm = input("Choose search algorithm (BFS/DFS) [BFS]: ").strip().lower() or "bfs"

        path = search(capacity_a, capacity_b, target, algorithm)
        print(f"\nSearch algorithm: {algorithm.upper()}")
        display_solution(path)
    except ValueError as error:
        print(f"Invalid input: {error}")


if __name__ == "__main__":
    main()
