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
