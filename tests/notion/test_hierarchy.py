from pathlib import Path

from ..context import notion


def test_page_path_top_level(export: notion.Export, page: notion.Page) -> None:
    hierarchy = notion.HierarchyNode(export, page)

    assert hierarchy.page_path == page.path.relative_to(export.path)


def test_parent_path_top_level(
    export: notion.Export, page: notion.Page
) -> None:
    hierarchy = notion.HierarchyNode(export, page)

    assert hierarchy.parent_path == Path('.')


def test_parent_path_of_child(
    export: notion.Export, level1: notion.Page, level2: notion.Page
) -> None:
    hierarchy = notion.HierarchyNode(export, level2)

    assert hierarchy.parent_path == level1.path.relative_to(export.path)


def test_parent_path_of_database_record(
    export: notion.Export,
    database: notion.Page,
    database_record: notion.Database,
) -> None:
    hierarchy = notion.HierarchyNode(export, database_record)

    assert hierarchy.parent_path == database.path.relative_to(export.path)
