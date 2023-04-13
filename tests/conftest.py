import pathlib

import pytest

from .context import notion
from .context import obsidian


def dir_for(path: pathlib.Path) -> pathlib.Path:
    return path.with_suffix('')


export_root = (pathlib.Path(__file__) / '..' / 'fixtures' / 'export').resolve()
page_md = export_root / 'Page 1 aa8df3c1387f410ba216327bb03849b2.md'
level1_md = export_root / 'Level 1 5c6f5372c5bc4be5a18970a62067d4ff.md'
level2_md = dir_for(level1_md) / 'Level 2 929190a747eb476884d11bb2982fa294.md'


@pytest.fixture
def export() -> notion.Export:
    return notion.Export(export_root)


@pytest.fixture
def page() -> notion.Page:
    return notion.Page(page_md)


@pytest.fixture
def level1() -> notion.Page:
    return notion.Page(level1_md)


@pytest.fixture
def level2() -> notion.Page:
    return notion.Page(level2_md)


@pytest.fixture
def vault(tmp_path: pathlib.Path) -> obsidian.Vault:
    return obsidian.Vault(tmp_path)
