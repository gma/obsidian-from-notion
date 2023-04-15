from ..context import obsidian


def test_converts_title_and_body_to_string() -> None:
    note = obsidian.Note('Title', {}, 'The body')

    assert str(note) == '# Title\n\nThe body'


def test_converts_metadata_to_yaml_at_top_of_file() -> None:
    note = obsidian.Note('Title', {'key': 'value'}, 'The body')
    frontmatter = '---\nkey: value\n---'

    assert str(note) == '\n\n'.join((frontmatter, '# Title', 'The body'))


def test_generates_basename_from_title() -> None:
    note = obsidian.Note('Title', {}, 'The body')

    assert note.basename == 'Title.md'


def test_save_creates_dir_and_file(vault: obsidian.Vault) -> None:
    note = obsidian.Note('Title', {}, 'Body')
    filename = vault.path / 'path/to/Note.md'

    note.save(filename)

    assert filename.exists(), 'note not saved'


def test_save_only_creates_dir_for_database(vault: obsidian.Vault) -> None:
    database_body = None
    note = obsidian.Note('Title', {}, database_body)
    filename = vault.path / 'path/to/Note.md'

    note.save(filename)

    assert not filename.exists(), 'database page should not generate note'
    assert filename.parent.exists(), 'database directory not created'
