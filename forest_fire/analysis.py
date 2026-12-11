import pandas as pd
import numpy as np
from forest_fire.model import ForestFireModel
from forest_fire.paths import DATA_DIR, FIGURES_DIR

def run_simulation(steps=150, wind=(0, 1), humidity=None, filename="results.csv"):
    
    model = ForestFireModel(size=100, wind=wind, fixed_humidity=humidity)
    
    data = []
    
    for t in range(steps):
        burning = np.sum(model.grid == 2)
        burned = np.sum(model.grid == 3)
        trees = np.sum(model.grid == 1)
        
        data.append([t, burning, burned, trees])
        
        model.step()
        
        if burning == 0:
            break
    
    df = pd.DataFrame(data, columns=["time", "burning", "burned", "trees"])
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    output = DATA_DIR / filename
    df.to_csv(output, index=False)
    
    print(f"Saved results to {output}")


import matplotlib.pyplot as plt

def plot_comparison(file1, file2, label1="No Wind", label2="Wind"):
    df1 = pd.read_csv(DATA_DIR / file1)
    df2 = pd.read_csv(DATA_DIR / file2)

    plt.figure(figsize=(8,6))
    plt.yscale("log")
    
    plt.plot(df1["time"], df1["burned"], label=label1)
    plt.plot(df2["time"], df2["burned"], label=label2)
    
    plt.xlabel("Time Step")
    plt.ylabel("Burned Area (cells)")
    plt.title("Comparison of Burned Area Over Time")
    plt.legend()
    
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    plt.savefig(FIGURES_DIR / "comparison_plot.png", dpi=300)
    plt.show()


def main():
    """Regenerate every time series in results/data and the comparison plot."""
    np.random.seed(42)

    run_simulation(wind=(0, 0), filename="no_wind.csv")
    run_simulation(wind=(0, 1), filename="wind_right.csv")
    run_simulation(humidity=0.2, filename="low_humidity.csv")
    run_simulation(humidity=0.5, filename="intermediate.csv")
    run_simulation(humidity=0.8, filename="high_humidity.csv")

    plot_comparison("no_wind.csv", "wind_right.csv")


if __name__ == "__main__":
    main()
