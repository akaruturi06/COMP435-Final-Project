import matplotlib.pyplot as plt
from hashes import COLORS


def plot_avalanche(ax, differences, algorithm):
    ax.scatter(differences, range(len(differences)), s=12, alpha=0.7, color=COLORS.get(algorithm), label=algorithm)

"""def plot_avalanche_ind(diffs, name, style_type):
    fig, ax = plt.subplots(figsize=(6, 6))
    plot_avalanching_cum(ax, diffs, name)
    style_type(ax, f"Avalanche effect: {name}")
    return fig
"""

def style_avalanche_index(ax, title, password):
    ax.axvline(0.5, color="k", linestyle="--", linewidth=1, label="ideal (0.5)")
    ax.set_xlim(0, 1)
    ax.set_xlabel("Fraction of output bits changed")
    ax.set_ylabel("Index of flipped input bit")
    ax.set_title(f'{title}\nPassword: "{password}"')
    ax.legend()
    ax.grid(True, alpha=0.3)

def style_avalanche_cum(ax, title, password):
    ax.axvline(0.5, color="k", linestyle="--", linewidth=1, label="ideal (0.5)")
    ax.set_xlim(0, 1)
    ax.set_xlabel("Fraction of output bits changed")
    ax.set_ylabel("Number of flipped input bits")
    ax.set_title(f'{title}\nPassword: "{password}"')
    ax.legend()
    ax.grid(True, alpha=0.3)

"""def plot_time_vs_iterations(iterations, times, label, filename, plot):
    plt.figure()
    plt.plot(iterations, times, marker="o", label=label)
    plt.xscale("log")
    plt.yscale("log")
    plt.xlabel("Number of iterations")
    plt.ylabel("Hashing time (in seconds)")
    plt.title(f"{label}: Iterations vs. time taken")
    plt.legend()
    plt.grid(True, which="both", alpha=0.3)
    plt.savefig(filename, dpi=150)
    plt.show()"""

def plot_time(ax, iterations, times, algorithm):
    ax.plot(iterations, times, marker="o", label=algorithm, color=COLORS.get(algorithm))
    
def style_time(ax, title, password):
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("No. of iterations")
    ax.set_ylabel("Time taken (seconds)")
    ax.set_title(f'{title}\nPassword: "{password}"')
    ax.legend()
    ax.grid(True, which="both", alpha=0.3)