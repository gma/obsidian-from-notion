import pytest

from ..conftest import dir_for, page_md
from ..context import notion


db_csv = dir_for(page_md) / 'Database 2 b1ac5bfe257f4987ad375533e669863e.csv'
record1_md = dir_for(db_csv) / 'Record 1 946a3b487e9a43219b9bf3b65d37bc43.md'


@pytest.fixture
def database() -> notion.Database:
    return notion.Database(db_csv)


@pytest.fixture
def database_record() -> notion.Page:
    return notion.Page(record1_md)
