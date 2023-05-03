from ..context import notion


def test_title_removes_notion_id(database: notion.Database) -> None:
    assert database.title == 'Database 2'
