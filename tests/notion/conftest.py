import pytest

from ..conftest import export_root
from ..context import notion


@pytest.fixture
def page() -> notion.Page:
    return notion.Page(
        export_root / 'Page 1 aa8df3c1387f410ba216327bb03849b2.md'
    )
