from collections import deque

start = (1, 2, 3,
         4, 0, 6,
         7, 5, 8)

goal = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)

def solve(start):
    queue = deque([start])
    visited = {start: None}

    while queue:
        state = queue.popleft()

        if state == goal:
            path = []
            while state is not None:
                path.append(state)
                state = visited[state]
            return path[::-1]

        zero = state.index(0)
        row, col = divmod(zero, 3)

        for dr, dc in [(-1,0), (1,0), (0,-1), (0,1)]:
            r, c = row + dr, col + dc

            if 0 <= r < 3 and 0 <= c < 3:
                pos = r * 3 + c
                new_state = list(state)
                new_state[zero], new_state[pos] = new_state[pos], new_state[zero]
                new_state = tuple(new_state)

                if new_state not in visited:
                    visited[new_state] = state
                    queue.append(new_state)

    return None

result = solve(start)

if result:
    print("Solution Found:")
    for state in result:
        for i in range(0, 9, 3):
            print(state[i:i+3])
        print()
else:
    print("No solution found")
