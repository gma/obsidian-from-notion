import pathlib

import pytest

from .context import notion


export_root = (pathlib.Path(__file__) / '..' / 'fixtures' / 'export').resolve()


@pytest.fixture
def export() -> notion.Export:
    return notion.Export(export_root)
