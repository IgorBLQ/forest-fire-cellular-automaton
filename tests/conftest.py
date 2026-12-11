import numpy as np
import pytest

from forest_fire.model import ForestFireModel


@pytest.fixture
def make_model():
    """Cria um modelo com uma grade escolhida pelo teste.

    A grade é sempre quadrada. Os demais argumentos vão direto para o
    ForestFireModel (por exemplo, base_prob ou fixed_humidity).
    """

    def _make_model(grid, **kwargs):
        grid = np.array(grid)
        model = ForestFireModel(size=grid.shape[0], **kwargs)
        model.grid = grid
        return model

    return _make_model
