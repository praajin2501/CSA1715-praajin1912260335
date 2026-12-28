from collections import deque

start = (3, 3, 0)
goal = (0, 0, 1)

moves = [
    (1, 0),
    (2, 0),
    (0, 1),
    (0, 2),
    (1, 1)
]

def valid(m, c):
    if m < 0 or c < 0 or m > 3 or c > 3:
        return False

    if m > 0 and c > m:
        return False

    rm = 3 - m
    rc = 3 - c

    if rm > 0 and rc > rm:
        return False

    return True

def solve():
    queue = deque([start])
    visited = {start: None}

    while queue:
        state = queue.popleft()
        m, c, boat = state

        if state == goal:
            path = []

            while state is not None:
                path.append(state)
                state = visited[state]

            return path[::-1]

        for x, y in moves:
            if boat == 0:
                new_state = (m-x, c-y, 1)
            else:
                new_state = (m+x, c+y, 0)

            if valid(new_state[0], new_state[1]):
                if new_state not in visited:
                    visited[new_state] = state
                    queue.append(new_state)

    return None

result = solve()

if result:
    print("Solution Found:")
    for state in result:
        print(state)
else:
    print("No solution")
