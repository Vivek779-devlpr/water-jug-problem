# Water Jug Problem using BFS and DFS

A Python implementation of the classic Water Jug Problem using **state-space search**. The program supports both Breadth-First Search (BFS) and Depth-First Search (DFS), and prints the exact sequence of operations and states leading to the target quantity.

## Problem statement

Given two jugs with fixed capacities, measure a required target quantity of water. The available operations are:

1. Fill either jug completely.
2. Empty either jug completely.
3. Pour water from one jug into the other until the source is empty or the destination is full.

## State-space representation

A state is represented as `(x, y)`, where:

- `x` is the amount of water in Jug A.
- `y` is the amount of water in Jug B.

The initial state is `(0, 0)`. A goal state is any state where `x == target` or `y == target`.

## Search algorithms

- **BFS:** explores states level by level. It finds a solution with the fewest transitions when every operation has equal cost.
- **DFS:** explores one path deeply before backtracking. It can find a solution, but it does not guarantee the shortest path.

A visited-state collection prevents the algorithm from repeatedly exploring the same states.

## Requirements

- Python 3.8 or later
- No external libraries required

## How to run

1. Clone or download this repository.
2. Open a terminal in the project folder.
3. Run:

```bash
python main.py
```

4. Enter the capacities of Jug A and Jug B, the target quantity, and select BFS or DFS.

## Example

Input:

```text
Enter capacity of Jug A: 4
Enter capacity of Jug B: 3
Enter target quantity: 2
Choose search algorithm (BFS/DFS) [BFS]: BFS
```

One valid BFS output:

```text
Search algorithm: BFS

Solution path:
Step 0: Start                         -> Jug A = 0, Jug B = 0
Step 1: Fill Jug B                    -> Jug A = 0, Jug B = 3
Step 2: Pour water from Jug B to Jug A -> Jug A = 3, Jug B = 0
Step 3: Fill Jug B                    -> Jug A = 3, Jug B = 3
Step 4: Pour water from Jug B to Jug A -> Jug A = 4, Jug B = 2

Total transitions: 4
Goal reached: (4, 2)
```

The exact path can vary with the order in which valid actions are explored. The program reports the path found by the selected algorithm.

## Project structure

```text
water-jug-problem/
├── main.py
├── README.md
└── tests/
    └── test_water_jug.py
```

## Algorithm complexity

Let `A` and `B` be the capacities of the two jugs. There are at most `(A + 1) * (B + 1)` distinct states. Each state has at most six possible actions.

- **Time complexity:** `O(A * B)` for this fixed number of actions per state.
- **Space complexity:** `O(A * B)` for the visited/parent map and search frontier.

## Author

Add your name and course details here before submitting.
