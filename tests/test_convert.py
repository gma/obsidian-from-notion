from pathlib import Path

import pytest

from .context import convert
from .context import notion
from .context import obsidian


@pytest.fixture
def path_map(export: notion.Export) -> convert.PathMap:
    return convert.PathMap(export)


class TestPathMap:
    def test_vault_path_at_top_level(
        self, page: notion.Page, path_map: convert.PathMap
    ) -> None:
        obsidian_page = obsidian.Page('Title', {}, 'Body')

        vault_path = path_map.vault_path(page, obsidian_page.basename)

        assert vault_path == Path(obsidian_page.basename)

    def test_vault_path_of_child_page(
        self,
        path_map: convert.PathMap,
        level1: notion.Page,
        level2: notion.Page,
    ) -> None:
        obsidian_page = obsidian.Page(level2.title, {}, 'Body')

        path_map.vault_path(level1, 'Level 1.md')
        vault_path = path_map.vault_path(level2, obsidian_page.basename)

        assert vault_path == Path(level1.title) / obsidian_page.basename


def test_import_page(export: notion.Export, vault: obsidian.Vault) -> None:
    conversion = convert.Conversion(export, vault)

    conversion.migrate_from_notion()

    assert (vault.path / 'Page 1.md').exists(), 'top level page not imported'


def test_import_child_page(
    export: notion.Export, vault: obsidian.Vault
) -> None:
    conversion = convert.Conversion(export, vault)

    conversion.migrate_from_notion()

    expected_path = vault.path / 'Level 1' / 'Level 2.md'
    assert expected_path.exists(), 'child page not imported'


def test_import_database_directory(
    export: notion.Export, vault: obsidian.Vault
) -> None:
    conversion = convert.Conversion(export, vault)

    conversion.migrate_from_notion()

    dir_path = vault.path / 'Database 1'
    assert dir_path.exists(), 'database directory not created'
    file_path = dir_path.with_suffix('.md')
    assert not file_path.exists(), "shouldn't create file for database"


def test_import_database_record(
    export: notion.Export, vault: obsidian.Vault
) -> None:
    conversion = convert.Conversion(export, vault)

    conversion.migrate_from_notion()

    expected_path = vault.path / 'Database 1' / 'Record 1.md'
    assert expected_path.exists(), 'database record not imported'
