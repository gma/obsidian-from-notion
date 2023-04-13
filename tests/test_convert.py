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
    conversion = convert.Conversion(vault)

    conversion.migrate_from_notion(export)

    assert (vault.path / 'Page 1.md').exists(), 'top level page not imported'
