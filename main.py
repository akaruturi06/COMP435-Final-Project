from tests import time_test
from tests import avalanche_test
from mpl import plot_time_cum
from mpl import style_time
from mpl import plot_avalanching_cum
from mpl import style_avalanche
from hashes import ALGORITHMS
import matplotlib.pyplot as plt
from gui import open_start_screen
import os

os.makedirs("graphs", exist_ok=True)

def run(password, iterations, tested_algorithms):

    tested_algorithms = {name: ALGORITHMS[name] for name in tested_algorithms}

    # USER-INPUT
    # password = input("Please enter a password to hash: ")
    # iterations = [int(x) for x in input("Enter the number of iterations you would like to try. Separate with a comma: ").split(",")]
    # tested_algorithms = 

    # TEST-INPUT
    # password = "hello123"
    # iterations = [1, 10, 100, 500, 1000, 10000, 100000]

    #########
    # TESTS #
    #########

    avalanching = {}
    for name, fn in tested_algorithms.items():
        avalanching[name] = avalanche_test(fn, password)

    ###############
    # AVALANCHING #
    ###############

    # CUMULATIVE PLOT

    fig, ax = plt.subplots(figsize=(8, 6))
    for name, diffs in avalanching.items():
        plot_avalanching_cum(ax, diffs, name)
    style_avalanche(ax, "Avalanche effect: all algorithms", password)
    fig.savefig("graphs/avalanche_combined.png", dpi=150)
    plt.show() 

    # INDIVIDUAL PLOTS

    fig, axes = plt.subplots(1, len(tested_algorithms), figsize=(5 * len(tested_algorithms), 5),
                            sharex=True, sharey=True, squeeze=False)
    for ax, (name, diffs) in zip(axes.flatten(), avalanching.items()):
        plot_avalanching_cum(ax, diffs, name)
        style_avalanche(ax, name, password)
    fig.tight_layout()
    fig.savefig("graphs/avalanche_individual.png", dpi=150)
    plt.show()

    ######################
    # ITERATIONS VS TIME #
    ######################

    timings = {}
    for name, fn in tested_algorithms.items():
        timings[name] = time_test(fn, password, iterations)

    # CUMULATIVE PLOT

    fig, ax = plt.subplots()
    for name, times in timings.items():
        plot_time_cum(ax, iterations, times, name)
    style_time(ax, "Hashing time vs. iterations", password)
    fig.savefig("graphs/timing_test.png", dpi=150)
    plt.show()

if __name__ == "__main__":
    open_start_screen(list(ALGORITHMS), run)