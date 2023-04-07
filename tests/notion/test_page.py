from ..context import notion


def test_title_is_read_from_file(page: notion.Page) -> None:
    assert page.title == 'Page 1'


def test_body_is_read_from_file(page: notion.Page) -> None:
    lines = page.body.split('\n')

    assert 'Page 1 links to' in lines[0]
