import matplotlib

matplotlib.use("Agg")  # draw figures without opening a window

import matplotlib.pyplot as plt
import pandas as pd
import pytest

from forest_fire import analysis


@pytest.fixture
def output_dirs(tmp_path, monkeypatch):
    """Send every file written by the analysis to a temporary folder."""
    data_dir = tmp_path / "data"
    figures_dir = tmp_path / "figures"
    monkeypatch.setattr(analysis, "DATA_DIR", data_dir)
    monkeypatch.setattr(analysis, "FIGURES_DIR", figures_dir)
    monkeypatch.setattr(plt, "show", lambda: None)
    return data_dir, figures_dir


def write_time_series(path, burned):
    path.parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame({"time": range(len(burned)), "burned": burned}).to_csv(path, index=False)


def test_comparison_plot_uses_log_scale(output_dirs):
    data_dir, figures_dir = output_dirs
    write_time_series(data_dir / "a.csv", [1, 3, 9])
    write_time_series(data_dir / "b.csv", [1, 2, 4])

    analysis.plot_comparison("a.csv", "b.csv")

    assert plt.gca().get_yscale() == "log"
    assert (figures_dir / "comparison_plot.png").exists()


def test_time_series_is_saved_until_the_fire_goes_out(output_dirs):
    data_dir, _ = output_dirs

    analysis.run_simulation(humidity=1.0, filename="series.csv")

    series = pd.read_csv(data_dir / "series.csv")
    assert list(series.columns) == ["time", "burning", "burned", "trees"]
    # with humidity 1 nothing ignites: one burning cell, then it burns out
    assert series["burning"].tolist() == [1, 0]
    assert series["burned"].tolist() == [0, 1]
