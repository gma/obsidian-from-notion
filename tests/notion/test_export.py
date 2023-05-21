from pathlib import Path

from ..context import notion


def test_returns_page_for_markdown_file(export: notion.Export) -> None:
    page = next(p for p in export.files() if p.path.suffix == '.md')

    assert isinstance(page, notion.Page)
    assert page.path.exists()


def test_returns_database_for_csv_file(export: notion.Export) -> None:
    database = next(db for db in export.files() if db.path.suffix == '.csv')

    assert isinstance(database, notion.Database)
    assert database.path.exists()


def test_returns_media_file_for_images(export: notion.Export) -> None:
    image = next(img for img in export.files() if img.path.suffix == '.png')

    assert isinstance(image, notion.MediaFile)
    assert image.path.exists()


class TestPaths:
    def test_path_to_gives_relative_path_to_reader(
        self, export: notion.Export
    ) -> None:
        page = next(export.files())

        relative_path = export.relative_path(page)

        assert not str(relative_path).startswith('/')

    def test_path_to_parent_at_root(
        self, export: notion.Export, page: notion.Page
    ) -> None:
        assert export.relative_path_of_parent(page) == Path('.')

    def test_path_to_parent_of_child(
        self, export: notion.Export, level1: notion.Page, level2: notion.Page
    ) -> None:
        parent_path = export.relative_path(level1)

        assert export.relative_path_of_parent(level2) == parent_path

    def test_parent_path_of_database_record(
        self,
        export: notion.Export,
        db2: notion.Page,
        db2_row1: notion.Database,
    ) -> None:
        parent_path = export.relative_path(db2)

        assert export.relative_path_of_parent(db2_row1) == parent_path
