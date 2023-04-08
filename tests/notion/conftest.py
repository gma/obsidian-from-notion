import pytest

from pathlib import Path

from ..conftest import export_root
from ..context import notion


def directory(path: Path) -> Path:
    return path.with_suffix('')


page_md = export_root / 'Page 1 aa8df3c1387f410ba216327bb03849b2.md'
db_csv = directory(page_md) / 'Database 2 b1ac5bfe257f4987ad375533e669863e.csv'
record1_md = directory(db_csv) / 'Record 1 946a3b487e9a43219b9bf3b65d37bc43.md'


@pytest.fixture
def page() -> notion.Page:
    return notion.Page(page_md)


@pytest.fixture
def database() -> notion.Database:
    return notion.Database(db_csv)


@pytest.fixture
def database_record() -> notion.Page:
    return notion.Page(record1_md)
