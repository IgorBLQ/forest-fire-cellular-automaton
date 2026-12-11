import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from forest_fire.model import ForestFireModel
from forest_fire.paths import DATA_DIR, FIGURES_DIR

SEED = 42
HUMIDITY_LEVELS = [0.2, 0.5, 0.8]
RUNS_PER_LEVEL = 200

def run_multiple_simulations(humidity, runs=30, size=100):

    final_burned = []

    for i in range(runs):
        model = ForestFireModel(size=size, wind=(0, 1), fixed_humidity=humidity)

        while True:
            burning = np.sum(model.grid == 2)
            if burning == 0:
                break
            model.step()

        burned = np.sum(model.grid == 3)
        final_burned.append(burned)

    return np.mean(final_burned), np.std(final_burned)


def main():

    np.random.seed(SEED)
    results = []

    for h in HUMIDITY_LEVELS:
        mean, std = run_multiple_simulations(h, runs=RUNS_PER_LEVEL)
        results.append([h, mean, std])
        print(f"H={h} → mean={mean:.2f}, std={std:.2f}")

    df = pd.DataFrame(results, columns=["humidity", "mean_burned", "std_burned"])
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    df.to_csv(DATA_DIR / "humidity_summary.csv", index=False)

    # Plot
    plt.figure()
    plt.errorbar(df["humidity"], df["mean_burned"],
                 yerr=df["std_burned"], marker='o')
    plt.xlabel("Humidity")
    plt.ylabel("Final Burned Area")
    plt.title("Effect of Humidity on Fire Spread")
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    plt.savefig(FIGURES_DIR / "humidity_analysis.png")
    plt.show()


if __name__ == "__main__":
    main()
