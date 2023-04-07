from ..context import notion


def test_iterate_over_files_in_export(export: notion.Export) -> None:
    page_path = next(export.files())

    assert page_path.exists()
