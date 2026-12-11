import numpy as np

from forest_fire.model import BURNED, BURNING, EMPTY, TREE

E, T, F, B = EMPTY, TREE, BURNING, BURNED


def test_tree_on_the_border_can_catch_fire(make_model):
    model = make_model(
        [
            [T, T, T],
            [T, F, T],
            [T, T, T],
        ],
        base_prob=1.0,
        fixed_humidity=0.0,
        wind_strength=0.0,
    )

    model.step()

    border = np.ones((3, 3), dtype=bool)
    border[1, 1] = False
    assert np.all(model.grid[border] == BURNING)


def test_burning_cell_on_the_border_becomes_burned(make_model):
    model = make_model([
        [F, E, E],
        [E, E, E],
        [E, E, E],
    ])

    model.step()

    assert model.grid[0, 0] == BURNED
