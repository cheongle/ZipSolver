from collections import deque
from config import (ROWS, COLS, NUMBERS, FINAL_NUMBER)

def manhattan(a, b):
    return abs(a[0]-b[0]) + abs(a[1]-b[1])

def get_next_target(reached):

    if reached >= FINAL_NUMBER:
        return None

    return NUMBERS[reached + 1]

def count_regions(visited):

    free = []

    for r in range(ROWS):
        for c in range(COLS):

            if (r, c) not in visited:
                free.append((r, c))

    if not free:
        return 0

    remaining = set(free)

    regions = 0

    while remaining:

        start = next(iter(remaining))

        q = deque([start])

        remaining.remove(start)

        while q:

            r, c = q.popleft()

            for dr, dc in [
                (-1,0),
                (1,0),
                (0,-1),
                (0,1)
            ]:

                nr = r + dr
                nc = c + dc

                if (
                    0 <= nr < ROWS and
                    0 <= nc < COLS and
                    (nr, nc) in remaining
                ):
                    remaining.remove((nr, nc))
                    q.append((nr, nc))

        regions += 1

    return regions

def trapped_cells(visited):

    trapped = 0

    for r in range(ROWS):
        for c in range(COLS):

            if (r, c) in visited:
                continue

            degree = 0

            for dr, dc in [
                (-1,0),
                (1,0),
                (0,-1),
                (0,1)
            ]:

                nr = r + dr
                nc = c + dc

                if (
                    0 <= nr < ROWS and
                    0 <= nc < COLS and
                    (nr, nc) not in visited
                ):
                    degree += 1

            if degree == 0:
                trapped += 1

    return trapped

def heuristic(
    pos,
    reached,
    visited
):

    target = get_next_target(reached)

    if target is None:
        distance = 0
    else:
        distance = manhattan(pos, target)

    regions = max(
        0,
        count_regions(visited) - 1
    )

    trapped = trapped_cells(
        visited
    )

    return (
        distance
        + 100 * regions
        + 100 * trapped
    )