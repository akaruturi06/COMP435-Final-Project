from tests import time_test
from tests import avalanche_index_test
from tests import avalanche_cum_test
from mpl import plot_avalanche
from mpl import style_avalanche_index
from mpl import style_avalanche_cum
from mpl import plot_time
from mpl import style_time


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

    index_avalanching = {}
    for name, fn in tested_algorithms.items():
        index_avalanching[name] = avalanche_index_test(fn, password)

    cumulative_avalanching = {}
    for name, fn in tested_algorithms.items():
        cumulative_avalanching[name] = avalanche_cum_test(fn, password)

    ###############
    # AVALANCHING #
    ###############

    # INDEX PLOT

    fig, ax = plt.subplots(figsize=(8, 6))
    for name, differences in index_avalanching.items():
        plot_avalanche(ax, differences, name)
    style_avalanche_index(ax, "Avalanche effect by index: all algorithms", password)
    fig.savefig("graphs/avalanche_index.png", dpi=150)
    plt.show() 

    # INDEX INDIVIDUAL PLOTS

    fig, axes = plt.subplots(1, len(tested_algorithms), figsize=(5 * len(tested_algorithms), 5),
                            sharex=True, sharey=True, squeeze=False)
    for ax, (name, differences) in zip(axes.flatten(), index_avalanching.items()):
        plot_avalanche(ax, differences, name)
        style_avalanche_index(ax, name, password)
    fig.tight_layout()
    fig.savefig("graphs/avalanche_index_individual.png", dpi=150)
    plt.show()

    # CUMULATIVE PLOT

    fig, ax = plt.subplots(figsize=(8, 6))
    for name, differences in cumulative_avalanching.items():
        plot_avalanche(ax, differences, name)
    style_avalanche_cum(ax, "Avalanche effect by number of bits changed: all algorithms", password)
    fig.savefig("graphs/avalanche_cumulative.png", dpi=150)
    plt.show() 

    # CUMULATIVE INDIVIDUAL PLOTS

    fig, axes = plt.subplots(1, len(tested_algorithms), figsize=(5 * len(tested_algorithms), 5),
                                sharex=True, sharey=True, squeeze=False)
    for ax, (name, differences) in zip(axes.flatten(), cumulative_avalanching.items()):
        plot_avalanche(ax, differences, name)
        style_avalanche_cum(ax, name, password)
    fig.tight_layout()
    fig.savefig("graphs/avalanche_cumulative_individual.png", dpi=150)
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
        plot_time(ax, iterations, times, name)
    style_time(ax, "Hashing time vs. iterations", password)
    fig.savefig("graphs/timing_test.png", dpi=150)
    plt.show()

if __name__ == "__main__":
    open_start_screen(list(ALGORITHMS), run)