# 🔥 Forest Fire Cellular Automaton  
### Probabilistic Modeling of Wildfire Propagation with Humidity and Wind

[![Tests](https://github.com/IgorBLQ/forest-fire-cellular-automaton/actions/workflows/tests.yml/badge.svg)](https://github.com/IgorBLQ/forest-fire-cellular-automaton/actions/workflows/tests.yml)

---

## 📌 Overview

This project implements a **probabilistic two-dimensional Cellular Automaton (CA)** to model wildfire propagation under varying environmental conditions.

The model incorporates:

- 🌬 Fixed directional wind (vector-based influence)  
- 💧 Variable humidity levels (probabilistic damping factor)  
- 🌲 Stochastic fire spread dynamics  
- 📊 Ensemble simulations with statistical analysis  

The objective is to investigate how **humidity affects wildfire propagation**, using a computational framework grounded in cellular automata theory.

The project culminates in a scientific-style article supported by reproducible simulations and statistical analysis.

---

## 🎯 Objectives

- Implement wildfire propagation using Cellular Automata  
- Introduce probabilistic ignition rules  
- Incorporate environmental factors (humidity and wind)  
- Perform ensemble simulations (200 runs per condition)  
- Compute statistical metrics (mean and standard deviation)  
- Generate publication-style figures  
- Ensure full reproducibility  

---

## 🧠 Theoretical Foundation

### Cellular Automaton Components

1. **Lattice**  
   A 2D grid (100 × 100) representing a forest.

2. **Cell States**
   - `0` → Empty  
   - `1` → Tree (unburned)  
   - `2` → Burning  
   - `3` → Burned  

3. **Neighborhood**  
   Moore neighborhood (8 adjacent cells).

4. **Transition Rule**  
   Probabilistic ignition influenced by:
   - Number of burning neighbors  
   - Humidity level  
   - Wind direction  

---

## 🔬 Mathematical Model

The ignition probability of a tree cell is modeled as:

P(i, t+1) = P_base × (1 − H) × (1 + α (V · d_ij))

Where:

- `P_base` → intrinsic propagation probability  
- `H ∈ [0,1]` → humidity level  
- `V` → wind vector  
- `d_ij` → direction from burning neighbor to cell  
- `α` → wind influence coefficient  

Interpretation:

- Higher humidity reduces ignition probability.  
- Wind aligned with propagation increases ignition probability.  
- Opposing wind reduces ignition probability.  

---

## 📊 Experimental Setup

- Grid size: `100 × 100`
- Initial tree density: `0.7`
- Wind vector: `(0, 1)` (constant wind blowing to the right; vectors use `(row, column)` coordinates)
- 200 independent simulations per humidity level
- Fixed random seed for reproducibility

### Humidity Levels Tested

- `H = 0.2` (Low humidity)
- `H = 0.5` (Intermediate humidity)
- `H = 0.8` (High humidity)

---

## 📈 Results

| Humidity | Mean Burned Area (cells) | Standard Deviation |
|----------|--------------------------|--------------------|
| 0.2      | 11.38                    | 15.87              |
| 0.5      | 3.30                     | 3.52               |
| 0.8      | 1.42                     | 0.76               |

![Effect of humidity on burned area](results/figures/humidity_analysis.png)

### Observations

- Monotonic decrease in burned area as humidity increases.
- Higher stochastic variance at low humidity: the standard deviation is larger than the mean.
- Indication of near-critical behavior in low moisture regime.
- With these parameters the fire usually dies out after a few steps, out of roughly 7,000 trees,
  which suggests the model operates below the percolation threshold.

> **Note:** the article in `docs/` was written before two bugs were fixed (the wind pushed the fire
> backwards, and the grid border never burned) and before the number of runs was raised from 30
> to 200. Its numbers differ from the table above; the conclusion that humidity reduces the burned
> area still holds.

---

## 📁 Project Structure

```
forest-fire-cellular-automaton/
├── forest_fire/            # Python package
├── tests/                  # Automated tests (pytest)
├── scripts/                # Development tools (commit message linter)
│   ├── model.py            # Core cellular automaton implementation
│   ├── experiments.py      # Ensemble simulations (200 runs per humidity level)
│   ├── analysis.py         # Time series of a single run and comparison plots
│   ├── animation.py        # Animated visualization of the fire spread
│   └── paths.py            # Output folders
├── results/
│   ├── data/               # Generated CSV files
│   └── figures/            # Generated figures
├── docs/
│   └── wildfire-propagation-article.pdf   # Scientific article
├── pyproject.toml          # Dependencies and project configuration
├── CONTRIBUTING.md         # Development setup and commit convention
├── LICENSE
└── README.md
```

## 🚀 How to Run

**1. Create a virtual environment and install the project**

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
```

**2. Run the experiments**

```bash
python -m forest_fire.experiments
```

This will automatically:

- run 200 simulations per humidity level;
- compute the mean and standard deviation of the burned area;
- save `results/data/humidity_summary.csv`;
- save `results/figures/humidity_analysis.png`.

**3. Regenerate the time series and the comparison plot**

```bash
python -m forest_fire.analysis
```

**4. Watch the animation**

```bash
python -m forest_fire.animation
```

## 🧪 Tests

The model is covered by automated tests written with [pytest](https://pytest.org), which run on every push and pull request through GitHub Actions.

```bash
pytest
```

| File | What it checks |
|---|---|
| `tests/test_initialization.py` | Grid size, initial fire at the center, tree density, wind normalization |
| `tests/test_transitions.py` | State transitions: burning → burned, empty cells never burn |
| `tests/test_ignition.py` | Fire spread to the 8 neighbors and the effect of humidity |
| `tests/test_reproducibility.py` | Same seed → same simulation |

## 🔁 Reproducibility

The experiments use a fixed random seed:

```python
np.random.seed(42)
```

Running the scripts again produces the same files in `results/`.

## 🤝 Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for the development setup and the commit message convention.

# 🤖 LLM-Assisted Research Workflow
## An important aspect of this project was the structured use of a Large Language Model (LLM) as an intellectual assistant during development.

The LLM was used to:

Deepen theoretical understanding of Cellular Automata.

Refine probabilistic modeling strategies.

Formalize mathematical expressions.

Improve LaTeX scientific writing.

Validate statistical reasoning.

Structure the article and documentation.

The LLM acted as a research assistant — supporting conceptual clarity, not replacing critical reasoning. This reflects a modern hybrid human–AI research workflow.