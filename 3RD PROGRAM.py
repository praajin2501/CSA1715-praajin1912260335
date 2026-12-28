from collections import deque

def water_jug():
    capacity_a = 4
    capacity_b = 3
    target = 2

    queue = deque([(0, 0)])
    visited = {(0, 0)}

    while queue:
        a, b = queue.popleft()

        print("Jug A:", a, "Jug B:", b)

        if a == target or b == target:
            print("Goal Reached!")
            return

        x = min(a, capacity_b - b)
        y = min(b, capacity_a - a)

        states = [
            (capacity_a, b),
            (a, capacity_b),
            (0, b),
            (a, 0),
            (a - x, b + x),
            (a + y, b - y)
        ]

        for state in states:
            if state not in visited:
                visited.add(state)
                queue.append(state)

    print("No solution")

water_jug()
