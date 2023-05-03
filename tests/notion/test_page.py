from pathlib import Path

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


def test_metadata_read_for_database_pages(db2_row1: notion.Page) -> None:
    metadata = db2_row1.metadata

    path_to_file = (
        Path('..')
        / '..'
        / 'Database%201%2079a86fc9f2854192989251cab55b0d05'
        / 'Record%201%207ca9c60c93734e1fa1a66d5826a81703.md'
    )

    assert metadata['In Other DB'] == str(path_to_file)


def test_metadata_not_included_in_body(db2_row1: notion.Page) -> None:
    assert db2_row1.body == 'Body of record 1'
