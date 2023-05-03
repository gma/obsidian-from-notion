from ..context import notion


def test_title_removes_notion_id(db2: notion.Database) -> None:
    assert db2.title == 'Database 2'
