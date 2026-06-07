from heapq import heappush
from heapq import heappop
from state import State
from heuristics import heuristic
from config import (ROWS, COLS, NUMBERS, FINAL_NUMBER)

def expand(
    state,
    pq,
    counter
):

    r, c = state.pos

    for dr, dc in [
        (-1,0),
        (1,0),
        (0,-1),
        (0,1)
    ]:

        nr = r + dr
        nc = c + dc

        nxt = (nr, nc)

        if not (
            0 <= nr < ROWS
            and
            0 <= nc < COLS
        ):
            continue

        if nxt in state.visited:
            continue

        reached = state.reached

        valid = True

        for k, loc in NUMBERS.items():

            if loc == nxt:

                if k == reached + 1:
                    reached = k

                elif k > reached + 1:
                    valid = False

        if not valid:
            continue

        visited = set(
            state.visited
        )

        visited.add(nxt)

        path = (
            state.path
            + [nxt]
        )

        child = State(
            pos=nxt,
            path=path,
            visited=visited,
            reached=reached
        )

        h = heuristic(
            nxt,
            reached,
            visited
        )

        heappush(
            pq,
            (
                h,
                counter,
                child
            )
        )

        counter += 1

def solve():

    start = NUMBERS[1]

    start_state = State(
        pos=start,
        path=[start],
        visited={start},
        reached=1
    )

    pq = []

    counter = 0

    heappush(
        pq,
        (
            heuristic(
                start,
                1,
                {start}
            ),
            counter,
            start_state
        )
    )

    history = []

    while pq:

        _, _, state = heappop(pq)

        history.append(
            state.path.copy()
        )

        if (
            len(state.visited)
            == ROWS * COLS
            and
            state.reached
            == FINAL_NUMBER
            and
            state.pos
            == NUMBERS[FINAL_NUMBER]
        ):
            return (
                state.path,
                history
            )

        expand(
            state,
            pq,
            counter
        )

        counter += 100

    return None, history