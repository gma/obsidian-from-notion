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
        paths = conversion.determine_filenames()
        root = conversion.export.path
        link_filter = convert.LinkFilter(paths, root)

        text = link_filter.convert_internal_links(page.path, page.body)

        assert f'Page 1 links to [[{page2.title}]].' in text

    def test_convert_internal_links_to_databases(
        self,
        conversion: convert.Conversion,
        page: notion.Page,
        database: notion.Database,
    ) -> None:
        paths = conversion.determine_filenames()
        root = conversion.export.path
        link_filter = convert.LinkFilter(paths, root)

        text = link_filter.convert_internal_links(page.path, page.body)

        assert f'[[{database.title}]]' in text

    def test_convert_relative_links_via_parent_directory(
        self,
        conversion: convert.Conversion,
        level1: notion.Page,
        level2: notion.Page,
    ) -> None:
        paths = conversion.determine_filenames()
        root = conversion.export.path
        link_filter = convert.LinkFilter(paths, root)

        text = link_filter.convert_internal_links(level2.path, level2.body)

        assert f'[[{level1.title}]]' in text

    def test_convert_relative_links_to_children(
        self,
        conversion: convert.Conversion,
        level2: notion.Page,
        level3: notion.Page,
    ) -> None:
        paths = conversion.determine_filenames()
        root = conversion.export.path
        link_filter = convert.LinkFilter(paths, root)

        text = link_filter.convert_internal_links(level2.path, level2.body)

        assert f'[[{level3.title}]]' in text


@pytest.fixture
def conversion(
    export: notion.Export, vault: obsidian.Vault
) -> convert.Conversion:
    return convert.Conversion(export, vault)


def test_determine_filenames_for_new_notes(
    conversion: convert.Conversion, level1: notion.Page, level2: notion.Page
) -> None:
    export = conversion.export

    paths = conversion.determine_filenames()

    level1_path = Path(f'{level1.title}.md')
    assert paths[export.relative_path(level1)] == level1_path
    level2_path = Path(f'{level1.title}/{level2.title}.md')
    assert paths[export.relative_path(level2)] == level2_path


def test_determine_filenames_when_existing_note_has_same_basename(
    conversion: convert.Conversion, page: notion.Page
) -> None:
    export, vault = conversion.export, conversion.vault
    with open(vault.path / f'{page.title}.md', 'w') as f:
        f.write('Existing note')

    paths = conversion.determine_filenames()

    assert paths[export.relative_path(page)] == Path(page.title + ' (1).md')


def test_import_page(export: notion.Export, vault: obsidian.Vault) -> None:
    conversion = convert.Conversion(export, vault)
    prefix = Path('Imported')

    conversion.migrate_from_notion(prefix)

    expected_path = vault.path / prefix / 'Page 1.md'
    assert expected_path.exists(), 'top level page not imported'


def test_import_child_page(
    export: notion.Export, vault: obsidian.Vault
) -> None:
    conversion = convert.Conversion(export, vault)
    prefix = Path('Imported')

    conversion.migrate_from_notion(prefix)

    expected_path = vault.path / prefix / 'Level 1' / 'Level 2.md'
    assert expected_path.exists(), 'child page not imported'


def test_import_database_directory(
    export: notion.Export, vault: obsidian.Vault
) -> None:
    conversion = convert.Conversion(export, vault)
    prefix = Path('Imported')

    conversion.migrate_from_notion(prefix)

    dir_path = vault.path / prefix / 'Database 1'
    assert dir_path.exists(), 'database directory not created'
    file_path = dir_path.with_suffix('.md')
    assert not file_path.exists(), "shouldn't create file for database"


def test_import_database_record(
    export: notion.Export, vault: obsidian.Vault
) -> None:
    conversion = convert.Conversion(export, vault)
    prefix = Path('Imported')

    conversion.migrate_from_notion(prefix)

    expected_path = vault.path / prefix / 'Database 1' / 'Record 1.md'
    assert expected_path.exists(), 'database record not imported'
