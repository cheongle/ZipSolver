import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from config import (ROWS, COLS, NUMBERS)

def animate(history):

    fig, ax = plt.subplots(
        figsize=(6, 6)
    )

    def update(frame):

        ax.clear()

        ax.set_xlim(
            -0.5,
            COLS - 0.5
        )

        ax.set_ylim(
            ROWS - 0.5,
            -0.5
        )

        ax.grid(True)

        path = history[frame]

        xs = [
            c
            for r, c in path
        ]

        ys = [
            r
            for r, c in path
        ]

        ax.plot(
            xs,
            ys,
            linewidth=4,
            marker="o"
        )

        for num, pos in NUMBERS.items():

            r, c = pos

            ax.text(
                c,
                r,
                str(num),
                ha="center",
                va="center",
                fontsize=16
            )

    ani = FuncAnimation(
        fig,
        update,
        frames=len(history),
        interval=5,
        repeat=False
    )

    plt.show()