import pathlib

import pytest


@pytest.fixture
def export_path() -> pathlib.Path:
    return (pathlib.Path(__file__) / '..' / 'fixtures' / 'export').resolve()
