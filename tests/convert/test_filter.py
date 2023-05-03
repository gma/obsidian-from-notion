import pytest

from ..context import convert, notion


@pytest.fixture
def link_filter(conversion: convert.Conversion) -> convert.LinkFilter:
    paths = conversion.determine_filenames()
    root = conversion.export.path
    return convert.LinkFilter(paths, root)


class TestLinkFilter:
    def test_convert_internal_links(
        self,
        link_filter: convert.LinkFilter,
        page: notion.Page,
        page2: notion.Page,
    ) -> None:
        text = link_filter.convert_internal_links(page.path, page.body)

        assert f'Page 1 links to [[{page2.title}]].' in text

    def test_convert_internal_links_to_databases(
        self,
        link_filter: convert.LinkFilter,
        page: notion.Page,
        database: notion.Database,
    ) -> None:
        text = link_filter.convert_internal_links(page.path, page.body)

        assert f'[[{database.title}]]' in text

    def test_convert_relative_links_via_parent_directory(
        self,
        link_filter: convert.LinkFilter,
        level1: notion.Page,
        level2: notion.Page,
    ) -> None:
        text = link_filter.convert_internal_links(level2.path, level2.body)

        assert f'[[{level1.title}]]' in text

    def test_convert_relative_links_to_children(
        self,
        link_filter: convert.LinkFilter,
        level2: notion.Page,
        level3: notion.Page,
    ) -> None:
        text = link_filter.convert_internal_links(level2.path, level2.body)

        assert f'[[{level3.title}]]' in text
