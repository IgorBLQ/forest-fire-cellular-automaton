import numpy as np

from forest_fire.model import ForestFireModel


def run_with_seed(seed, steps=20):
    np.random.seed(seed)
    model = ForestFireModel(size=50, fixed_humidity=0.2)
    for _ in range(steps):
        model.step()
    return model.grid


def test_same_seed_gives_same_result():
    assert np.array_equal(run_with_seed(7), run_with_seed(7))


def test_different_seeds_give_different_forests():
    assert not np.array_equal(run_with_seed(7), run_with_seed(8))
