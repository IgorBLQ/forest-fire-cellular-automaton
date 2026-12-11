import numpy as np

from forest_fire.model import BURNED, BURNING, EMPTY, TREE

E, T, F, B = EMPTY, TREE, BURNING, BURNED


def test_burning_cell_becomes_burned(make_model):
    model = make_model([
        [E, E, E],
        [E, F, E],
        [E, E, E],
    ])

    model.step()

    assert model.grid[1, 1] == BURNED


def test_burned_cell_stays_burned(make_model):
    model = make_model([
        [E, E, E],
        [E, B, E],
        [E, E, E],
    ])

    model.step()

    assert model.grid[1, 1] == BURNED


def test_empty_cell_never_catches_fire(make_model):
    model = make_model(
        [
            [F, F, F],
            [F, E, F],
            [F, F, F],
        ],
        base_prob=1.0,
        fixed_humidity=0.0,
    )

    model.step()

    assert model.grid[1, 1] == EMPTY


def test_tree_without_burning_neighbors_stays_tree(make_model):
    model = make_model(
        [
            [T, T, T],
            [T, T, T],
            [T, T, T],
        ],
        base_prob=1.0,
        fixed_humidity=0.0,
    )

    model.step()

    assert np.all(model.grid == TREE)
