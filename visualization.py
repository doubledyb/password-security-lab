import csv
import matplotlib.pyplot as plt
from pathlib import Path
import numpy as np

project_root = Path(__file__).parent
csv_file = project_root / "results" / "hashing_benchmark.csv"

def plot_hashing_performance():
    algorithms = []
    times = []

    with open(csv_file, 'r') as file:
        reader = csv.DictReader(file)

        for row in reader:

            if row['Operation'] == 'Hashing':
                algorithms.append(row['Algorithm'])
                times.append(float(row['Average time (ms)']))

    plt.bar(algorithms, times)
    plt.yscale("log")
    plt.title("Hashing Performance")
    plt.xlabel("Hashing Algorithm")
    plt.ylabel("Average Time (ms)")
    plt.tight_layout()

    graph_file = project_root / "results" / "graphs" / "hashing_performance.png"
    plt.savefig(graph_file, dpi = 300)

    plt.show()

def plot_verification_performance():
    algorithms = []
    correct_times = []
    incorrect_times = []

    with open(csv_file, 'r') as file:
        reader = csv.DictReader(file)

        for row in reader:

            if row['Operation'] == 'Correct verification':

                if row['Algorithm'] not in algorithms:
                    algorithms.append(row['Algorithm'])
                    
                correct_times.append(float(row['Average time (ms)']))

            if row['Operation'] == 'Incorrect verification':

                if row['Algorithm'] not in algorithms:
                    algorithms.append(row['Algorithm'])

                incorrect_times.append(float(row['Average time (ms)']))

    x = np.arange(len(algorithms))
    width = 0.35
    plt.close()
    plt.bar(x - width / 2, correct_times, width=width, label='Correct verification')
    plt.bar(x + width / 2, incorrect_times, width=width, label='Incorrect verification')
    plt.xticks(x, algorithms)
    plt.yscale("log")
    plt.title("Password Verification Performance")
    plt.xlabel("Hashing Algorithm")
    plt.ylabel("Average Time (ms)")
    plt.legend()
    plt.tight_layout()

    graph_file = project_root / "results" / "graphs" / "verification_performance.png"
    plt.savefig(graph_file, dpi=300)
    
    plt.show()

plot_hashing_performance()
plot_verification_performance()