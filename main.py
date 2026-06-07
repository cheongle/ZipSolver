from search import solve
from visualiser import animate

def main():

    solution, history = solve()

    if solution:

        print(
            "Solution found!"
        )

        print(solution)

    else:

        print(
            "No solution found."
        )

    animate(history)

if __name__ == "__main__":
    main()