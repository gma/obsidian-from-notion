from ..context import notion


def test_iterate_over_files_in_export(export: notion.Export) -> None:
    page_path = next(export.files())

    assert page_path.exists()


def test_iterates_over_all_page_files(export: notion.Export) -> None:
    files = export.files()

    assert all(file.suffix in ('.csv', '.md') for file in files)


def test_returns_page_for_markdown_file(export: notion.Export) -> None:
    file = next(f for f in export.files() if f.suffix == '.md')

    reader = export.page_reader(file)

    assert isinstance(reader, notion.Page)


def test_returns_database_for_csv_file(export: notion.Export) -> None:
    file = next(f for f in export.files() if f.suffix == '.csv')

    reader = export.page_reader(file)

    assert isinstance(reader, notion.Database)
