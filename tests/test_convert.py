from pathlib import Path

import pytest

from .context import convert, notion, obsidian


class TestLinkFilter:
    def test_convert_internal_links(
        self,
        conversion: convert.Conversion,
        page: notion.Page,
        page2: notion.Page,
    ) -> None:
        conversion.determine_filenames()
        root = conversion.export.path
        link_filter = convert.LinkFilter(conversion.paths, root)

        text = link_filter.convert_internal_links(page.path, page.body)

        assert f'Page 1 links to [[{page2.title}]].' in text

    def test_convert_internal_links_to_databases(
        self,
        conversion: convert.Conversion,
        page: notion.Page,
        database: notion.Database,
    ) -> None:
        conversion.determine_filenames()
        root = conversion.export.path
        link_filter = convert.LinkFilter(conversion.paths, root)

        text = link_filter.convert_internal_links(page.path, page.body)

        assert f'[[{database.title}]]' in text

    def test_convert_relative_links_via_parent_directory(
        self,
        conversion: convert.Conversion,
        level1: notion.Page,
        level2: notion.Page,
    ) -> None:
        conversion.determine_filenames()
        root = conversion.export.path
        link_filter = convert.LinkFilter(conversion.paths, root)

        text = link_filter.convert_internal_links(level2.path, level2.body)

        assert f'[[{level1.title}]]' in text

    def test_convert_relative_links_to_children(
        self,
        conversion: convert.Conversion,
        level2: notion.Page,
        level3: notion.Page,
    ) -> None:
        conversion.determine_filenames()
        root = conversion.export.path
        link_filter = convert.LinkFilter(conversion.paths, root)

        text = link_filter.convert_internal_links(level2.path, level2.body)

        assert f'[[{level3.title}]]' in text


@pytest.fixture
def conversion(
    export: notion.Export, vault: obsidian.Vault
) -> convert.Conversion:
    return convert.Conversion(export, vault)


def test_determine_filenames_for_new_notes(
    conversion: convert.Conversion, level1: notion.Page
) -> None:
    notion_path = conversion.export.relative_path(level1)

    paths = conversion.determine_filenames()

    note = obsidian.Note(level1.title, level1.metadata, level1.body)
    obsidian_path = Path(note.basename)
    assert paths[notion_path] == obsidian_path


def test_vault_path_at_top_level(
    conversion: convert.Conversion, page: notion.Page
) -> None:
    note = obsidian.Note('Title', {}, 'Body')

    vault_path = conversion._vault_path(page, note.basename)

    assert vault_path == Path(note.basename)


def test_vault_path_of_child_page(
    conversion: convert.Conversion,
    level1: notion.Page,
    level2: notion.Page,
) -> None:
    note = obsidian.Note(level2.title, {}, 'Body')

    conversion._vault_path(level1, f'{level1.title}.md')
    path = conversion._vault_path(level2, note.basename)

    assert path == Path(level1.title) / note.basename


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
