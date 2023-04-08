from ..context import notion


def test_title_is_read_from_file(page: notion.Page) -> None:
    assert page.title == 'Page 1'


def test_body_is_read_from_file(page: notion.Page) -> None:
    lines = page.body.split('\n')

    assert 'Page 1 links to' in lines[0]


def test_metadata_is_empty_for_non_db_page(page: notion.Page) -> None:
    metadata = page.metadata

    assert isinstance(metadata, dict)
    assert len(metadata) == 0


def test_metadata_returned_for_database_pages(
    database: notion.Database, database_record: notion.Page
) -> None:
    metadata = database_record.metadata

    assert metadata == database.record_for_page(database_record.title)


def test_metadata_not_included_in_body(database_record: notion.Page) -> None:
    assert database_record.body == 'Body of record 1'
