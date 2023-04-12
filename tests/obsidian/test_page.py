from ..context import obsidian


def test_converts_title_and_body_to_string() -> None:
    page = obsidian.Page('Title', {}, 'The body')

    assert str(page) == '# Title\n\nThe body'


def test_converts_metadata_to_yaml_at_top_of_file() -> None:
    page = obsidian.Page('Title', {'key': 'value'}, 'The body')
    frontmatter = '---\nkey: value\n---'

    assert str(page) == '\n\n'.join((frontmatter, '# Title', 'The body'))


def test_generates_basename_from_title() -> None:
    page = obsidian.Page('Title', {}, 'The body')

    assert page.basename == 'Title.md'
