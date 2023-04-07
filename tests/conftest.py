import pathlib

import pytest

from .context import notion


@pytest.fixture
def export() -> notion.Export:
    path = (pathlib.Path(__file__) / '..' / 'fixtures' / 'export').resolve()
    return notion.Export(path)
