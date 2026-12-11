from forest_fire.model import BURNING, EMPTY, TREE

E, T, F = EMPTY, TREE, BURNING

# With base_prob=0.5 and wind_strength=1.0, the wind factor is
# 1 + 1.0 * cos(angle): 2 downwind (probability 1) and 0 upwind
# (probability 0). This makes the outcome deterministic.
WIND_TO_THE_RIGHT = dict(
    wind=(0, 1), wind_strength=1.0, base_prob=0.5, fixed_humidity=0.0
)


def test_tree_downwind_always_catches_fire(make_model):
    model = make_model(
        [
            [E, E, E],
            [E, F, T],
            [E, E, E],
        ],
        **WIND_TO_THE_RIGHT,
    )

    model.step()

    assert model.grid[1, 2] == BURNING


def test_tree_upwind_never_catches_fire(make_model):
    model = make_model(
        [
            [E, E, E],
            [T, F, E],
            [E, E, E],
        ],
        **WIND_TO_THE_RIGHT,
    )

    model.step()

    assert model.grid[1, 0] == TREE


def test_default_wind_blows_to_the_right():
    from forest_fire.model import ForestFireModel

    model = ForestFireModel(size=5)

    # vectors use (row, column) coordinates: (0, 1) points to the right
    assert tuple(model.wind) == (0, 1)
