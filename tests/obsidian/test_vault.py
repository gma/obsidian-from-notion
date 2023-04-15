from pathlib import Path

from ..context import obsidian


def test_vault_knows_its_path() -> None:
    path = Path('path/to/vault')

    vault = obsidian.Vault(path)

    assert vault.path == path


def test_vault_saves_note(vault: obsidian.Vault) -> None:
    note = obsidian.Note('Title', {}, 'Body')
    path_within_vault = Path('path/to/Note.md')

    vault.add_note(note, path_within_vault)

    assert (vault.path / path_within_vault).exists(), 'note not saved'
