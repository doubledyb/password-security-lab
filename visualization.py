import csv
import matplotlib.pyplot as plt
from pathlib import Path
import numpy as np
    
project_root = Path(__file__).parent
graphs_dir = project_root / "results" / "graphs" 
graphs_dir.mkdir(parents=True, exist_ok=True)
hashing_csv = project_root / "results" / "hashing_benchmark.csv"
dictionary_csv = project_root / "results" / "dictionary_attack.csv"
brute_csv = project_root / "results" / "brute_force_attack.csv"
argon2_csv = project_root / "results" / "argon2_benchmark.csv"

def plot_hashing_performance():
    algorithms = []
    times = []

    with open(hashing_csv, 'r') as file:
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

    plt.close()

def plot_verification_performance():
    algorithms = []
    correct_times = []
    incorrect_times = []

    with open(hashing_csv, 'r') as file:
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

    graph_file = graphs_dir / "verification_performance.png"
    plt.savefig(graph_file, dpi=300)
    plt.close()

def plot_dictionary_attack():

    with open(dictionary_csv, 'r') as file:

            scenarios = []
            argon_times = []
            sha_times = []

            reader = csv.DictReader(file)

            for row in reader: 

                if row["Scenario"] not in scenarios:

                    scenarios.append(row["Scenario"])

                if row["Algorithm"] == "Argon2":
                    argon_times.append(float(row["Average time (ms)"]))

                if row["Algorithm"] == "SHA-256":
                    sha_times.append(float(row["Average time (ms)"]))

    x = np.arange(len(scenarios))
    width = 0.35
    plt.bar(x - width / 2, sha_times, width=width, label="SHA-256")
    plt.bar(x + width / 2, argon_times, width=width, label="Argon2")
    plt.xticks(x, scenarios)
    plt.yscale("log")
    plt.title("Offline dictionary attack performance")
    plt.xlabel("Scenarios")
    plt.ylabel("Average time (ms)")
    plt.legend()
    plt.tight_layout()

    graph_file = graphs_dir / "dictionary_attack_performance.png"  
    plt.savefig(graph_file, dpi=300)

    plt.close()

def plot_argon2_benchmark():
    
    with open(argon2_csv, 'r') as file:   

        tc_x, tc_y = [], []
        mc_x, mc_y = [], []
        p_x, p_y = [], []

        reader = csv.DictReader(file)

        for row in reader: 

            if row["Varied Parameter"] == "time_cost":

                tc_x.append(int(row["Time Cost"])) 
                tc_y.append(float(row["Average time (ms)"]))

            if row["Varied Parameter"] == "parallelism":

                p_x.append(int(row["Parallelism"])) 
                p_y.append(float(row["Average time (ms)"]))


            if row["Varied Parameter"] == "memory_cost":

                mc_x.append(float(row["Memory Cost Mb"]))
                mc_y.append(float(row["Average time (ms)"]))

    fig, axes = plt.subplots(1, 3, figsize=(15, 5))

    axes[0].plot(tc_x, tc_y, marker="o")
    axes[0].set_title("Effect of time_cost")
    axes[0].set_xlabel("Time Cost (iterations)")
    axes[0].set_ylabel("Average Time (ms)")
    axes[0].grid(True, alpha=0.3)

    axes[1].plot(mc_x, mc_y, marker="o")
    axes[1].set_title("Effect of memory_cost")
    axes[1].set_xlabel("Memory cost (MB)")
    axes[1].set_ylabel("Average Time (ms)")
    axes[1].grid(True, alpha=0.3)

    axes[2].plot(p_x, p_y, marker="o")
    axes[2].set_title("Effect of parallelism")
    axes[2].set_xlabel("Parallelism (threads)")
    axes[2].set_ylabel("Average Time (ms)")
    axes[2].grid(True, alpha=0.3)

    fig.suptitle("Argon2 Parameter Sensitivity")
    fig.tight_layout()
    graphs_file = graphs_dir / "argon2_parameters.png"
    fig.savefig(graphs_file, dpi=300)

    plt.close(fig)


def plot_brute_force():

    lines = {"Argon2" : {}, "SHA-256": {}}

    with open(brute_csv, 'r') as file:   

        reader = csv.DictReader(file)

        for row in reader: 

            if row["Mode"] != "estimated":
                continue
            

            algo = row["Algorithm"]
            charset = row["Charset"]

            if charset not in lines[algo]:
                lines[algo][charset] = ([], [])

            lines[algo][charset][0].append(int(row["Password length"]))
            lines[algo][charset][1].append(float(row["Worst-case time (sec)"]))

    fig, axes = plt.subplots(1, 2, figsize=(14, 5), sharey=True)

    for ax, algo in zip(axes, ["SHA-256", "Argon2"]):

        for charset, (lengths, times) in lines[algo].items():

            ax.plot(lengths, times, marker="o", label=charset)

        ax.axhline(3600, color="gray", linestyle="--", alpha=0.6, label="1 hour")
        ax.axhline(31557600, color="black", linestyle=":", alpha=0.6, label="1 year")
        ax.set_yscale("log")
        ax.set_title(f"{algo} Brute-Force Scaling")
        ax.set_xlabel("Password Length")
        ax.set_ylabel("Worst-case Time (sec)")
        ax.grid(True, alpha=0.3)
        ax.legend()

    plt.tight_layout()
    graph_file = graphs_dir / "brute_force_performance.png"
    plt.savefig(graph_file, dpi=300)
    plt.close()



def main():

    plot_hashing_performance()
    plot_verification_performance()
    plot_dictionary_attack()
    plot_argon2_benchmark()
    plot_brute_force()

if __name__ == "__main__": main()