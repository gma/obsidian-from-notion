from pathlib import Path

from ..context import obsidian


def test_vault_knows_its_path() -> None:
    path = Path('path/to/vault')

    vault = obsidian.Vault(path)

    assert vault.path == path


def test_vault_saves_page(vault: obsidian.Vault) -> None:
    page = obsidian.Page('Title', {}, 'Body')
    path_within_vault = Path('path/to/Page.md')

    vault.add_page(page, path_within_vault)

    assert (vault.path / path_within_vault).exists(), 'page not saved'
