import numpy as np

from forest_fire.model import BURNED, BURNING, TREE


def forest_with_fire_at_center(size=7):
    grid = np.full((size, size), TREE)
    grid[size // 2, size // 2] = BURNING
    return grid


def test_certain_ignition_reaches_all_eight_neighbors(make_model):
    model = make_model(
        forest_with_fire_at_center(),
        base_prob=1.0,
        fixed_humidity=0.0,
        wind_strength=0.0,
    )

    model.step()

    neighbors = model.grid[2:5, 2:5].copy()
    neighbors[1, 1] = BURNING  # o centro já virou queimado; aqui olhamos só os vizinhos
    assert np.all(neighbors == BURNING)
    assert model.grid[3, 3] == BURNED


def test_fire_spreads_only_one_cell_per_step(make_model):
    model = make_model(
        forest_with_fire_at_center(),
        base_prob=1.0,
        fixed_humidity=0.0,
        wind_strength=0.0,
    )

    model.step()

    # o anel a duas células do centro ainda não pode ter pegado fogo
    ring = model.grid[1:6, 1:6].copy()
    ring[1:4, 1:4] = TREE
    assert np.all(ring == TREE)


def test_full_humidity_prevents_any_ignition(make_model):
    model = make_model(
        forest_with_fire_at_center(),
        base_prob=1.0,
        fixed_humidity=1.0,
    )

    for _ in range(5):
        model.step()

    assert np.sum(model.grid == BURNED) == 1
    assert np.sum(model.grid == TREE) == 7 * 7 - 1


def test_higher_humidity_burns_less_on_average():
    from forest_fire.experiments import run_multiple_simulations

    np.random.seed(42)
    dry, _ = run_multiple_simulations(humidity=0.2, runs=10, size=50)
    humid, _ = run_multiple_simulations(humidity=0.8, runs=10, size=50)

    assert dry > humid
