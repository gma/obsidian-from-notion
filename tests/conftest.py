import pathlib

import pytest

from .context import notion
from .context import obsidian


def dir_for(path: pathlib.Path) -> pathlib.Path:
    return path.with_suffix('')


export_root = (pathlib.Path(__file__) / '..' / 'fixtures' / 'export').resolve()
page_md = export_root / 'Page 1 aa8df3c1387f410ba216327bb03849b2.md'
page2_md = export_root / 'Page 2 91e61e7995b449ab8e503bcd7c35d1cf.md'
level1_md = export_root / 'Level 1 5c6f5372c5bc4be5a18970a62067d4ff.md'
level2_md = dir_for(level1_md) / 'Level 2 929190a747eb476884d11bb2982fa294.md'
level3_md = dir_for(level2_md) / 'Level 3 8537bb486f7a467da4238eded948d068.md'
db_csv = dir_for(page_md) / 'Database 2 b1ac5bfe257f4987ad375533e669863e.csv'
record1_md = dir_for(db_csv) / 'Record 1 946a3b487e9a43219b9bf3b65d37bc43.md'


@pytest.fixture
def export() -> notion.Export:
    return notion.Export(export_root)


@pytest.fixture
def page() -> notion.Page:
    return notion.Page(page_md)


@pytest.fixture
def page2() -> notion.Page:
    return notion.Page(page2_md)


@pytest.fixture
def level1() -> notion.Page:
    return notion.Page(level1_md)


@pytest.fixture
def level2() -> notion.Page:
    return notion.Page(level2_md)


@pytest.fixture
def level3() -> notion.Page:
    return notion.Page(level3_md)


@pytest.fixture
def database() -> notion.Database:
    return notion.Database(db_csv)


@pytest.fixture
def database_record() -> notion.Page:
    return notion.Page(record1_md)


@pytest.fixture
def vault(tmp_path: pathlib.Path) -> obsidian.Vault:
    return obsidian.Vault(tmp_path)
