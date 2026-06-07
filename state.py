class State:

    def __init__(
        self,
        pos,
        path,
        visited,
        reached
    ):
        self.pos = pos
        self.path = path
        self.visited = visited
        self.reached = reached

    def __repr__(self):
        return (
            f"State("
            f"pos={self.pos}, "
            f"reached={self.reached}, "
            f"visited={len(self.visited)})"
        )