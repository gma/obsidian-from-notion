from pathlib import Path

from .context import convert


def test_pathmap_contains_path() -> None:
    export_path = Path('a/b.md')
    vault_path = Path('c/d.md')

    paths = convert.PathMap()
    paths[export_path] = vault_path

    assert export_path in paths


def test_pathmap_contains_phantom_markdown_file_for_existing_csv() -> None:
    export_path = Path('a/b.csv')
    vault_path = Path('c/d.md')

    paths = convert.PathMap()
    paths[export_path] = vault_path

    assert export_path.with_suffix('.md') in paths


def test_pathmap_returns_csv_when_asking_for_corresponding_md() -> None:
    export_path = Path('a/b.csv')
    vault_path = Path('c/d.md')

    paths = convert.PathMap()
    paths[export_path] = vault_path

    assert paths[export_path.with_suffix('.md')] == vault_path
