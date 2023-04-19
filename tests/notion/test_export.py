from pathlib import Path

from ..context import notion


def test_iterate_over_pages_in_export(export: notion.Export) -> None:
    page = next(export.pages())

    assert isinstance(page, (notion.Page, notion.Database))
    assert page.path.exists()


def test_iterates_over_pages_and_databases(export: notion.Export) -> None:
    pages = export.pages()

    assert set(page.path.suffix for page in pages) == {'.csv', '.md'}


def test_returns_page_for_markdown_file(export: notion.Export) -> None:
    page = next(p for p in export.pages() if p.path.suffix == '.md')

    assert isinstance(page, notion.Page)


def test_returns_database_for_csv_file(export: notion.Export) -> None:
    database = next(db for db in export.pages() if db.path.suffix == '.csv')

    assert isinstance(database, notion.Database)


class TestPaths:
    def test_path_to_gives_relative_path_to_reader(
        self, export: notion.Export
    ) -> None:
        page = next(export.pages())

        relative_path = export.relative_path(page)

        assert not str(relative_path).startswith('/')

    def test_path_to_parent_at_root(
        self, export: notion.Export, page: notion.Page
    ) -> None:
        assert export.relative_path_to_parent(page) == Path('.')

    def test_path_to_parent_of_child(
        self, export: notion.Export, level1: notion.Page, level2: notion.Page
    ) -> None:
        parent_path = export.relative_path(level1)

        assert export.relative_path_to_parent(level2) == parent_path

    def test_parent_path_of_database_record(
        self,
        export: notion.Export,
        database: notion.Page,
        database_record: notion.Database,
    ) -> None:
        parent_path = export.relative_path(database)

        assert export.relative_path_to_parent(database_record) == parent_path
