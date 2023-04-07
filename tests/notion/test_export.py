from ..context import notion


def test_iterate_over_files_in_export(export: notion.Export) -> None:
    page_path = next(export.files())

    assert page_path.exists()


def test_only_iterates_over_markdown_files(export: notion.Export) -> None:
    files = export.files()

    assert all(file.suffix == '.md' for file in files)


def test_returns_page_for_markdown_file(export: notion.Export) -> None:
    page = next(export.pages())

    assert isinstance(page, notion.Page)
