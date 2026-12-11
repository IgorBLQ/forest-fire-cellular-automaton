import numpy as np

from forest_fire.model import BURNING, EMPTY, TREE, ForestFireModel


def test_grid_has_requested_size():
    model = ForestFireModel(size=20)

    assert model.grid.shape == (20, 20)


def test_fire_starts_only_at_the_center():
    model = ForestFireModel(size=21)

    assert model.grid[10, 10] == BURNING
    assert np.sum(model.grid == BURNING) == 1


def test_other_cells_are_empty_or_tree():
    model = ForestFireModel(size=20)
    model.grid[10, 10] = TREE  # ignora a célula central, que começa em chamas

    assert set(np.unique(model.grid)) <= {EMPTY, TREE}


def test_density_zero_creates_no_trees():
    model = ForestFireModel(size=20, tree_density=0.0)

    assert np.sum(model.grid == TREE) == 0


def test_density_one_fills_the_grid_with_trees():
    model = ForestFireModel(size=20, tree_density=1.0)

    # todas as células são árvores, exceto a central, que está em chamas
    assert np.sum(model.grid == TREE) == 20 * 20 - 1


def test_tree_density_is_close_to_the_requested_value():
    np.random.seed(0)
    model = ForestFireModel(size=100, tree_density=0.7)

    fraction_of_trees = np.mean(model.grid == TREE)

    assert abs(fraction_of_trees - 0.7) < 0.02


def test_wind_vector_is_normalized():
    model = ForestFireModel(size=10, wind=(3, 4))

    assert np.allclose(model.wind, [0.6, 0.8])


def test_zero_wind_stays_zero():
    model = ForestFireModel(size=10, wind=(0, 0))

    assert np.allclose(model.wind, [0, 0])
