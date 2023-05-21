from pathlib import Path

from ..context import obsidian


def test_unique_filename_matches_new_file_path(vault: obsidian.Vault) -> None:
    basename = Path('New file.md')

    assert vault.unique_filename(basename) == basename


def test_unique_filename_adds_suffix(vault: obsidian.Vault) -> None:
    vault.unique_filename(Path('A file.md'))

    assert vault.unique_filename(Path('A file.md')) == Path('A file (1).md')
    assert vault.unique_filename(Path('A file.md')) == Path('A file (2).md')


def test_unique_filename_ignores_directory(vault: obsidian.Vault) -> None:
    vault.unique_filename(Path('Parent') / 'A file.md')

    assert vault.unique_filename(Path('A file.md')) == Path('A file (1).md')


def test_find_names_of_existing_files(vault: obsidian.Vault) -> None:
    existing = 'Note.md'
    with open(vault.path / existing, 'w') as f:
        f.write('# Note')

    vault.find_existing_filenames()

    assert existing in vault.existing_filenames


def test_adding_note_creates_file(vault: obsidian.Vault) -> None:
    note = obsidian.Note('Title', {}, 'Body')
    path_within_vault = Path('path/to/Note.md')

    vault.add_file(note, path_within_vault)

    assert (vault.path / path_within_vault).exists(), 'note not saved'
