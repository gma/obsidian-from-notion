from pathlib import Path

from ..context import obsidian


def test_add_note_creates_file(vault: obsidian.Vault) -> None:
    note = obsidian.Note('Title', {}, 'Body')
    path_within_vault = Path('path/to/Note.md')

    vault.add_note(note, path_within_vault)

    assert (vault.path / path_within_vault).exists(), 'note not saved'
