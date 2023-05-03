import pytest

from ..context import convert, notion


@pytest.fixture
def link_filter(conversion: convert.Conversion) -> convert.LinkFilter:
    paths = conversion.determine_filenames()
    root = conversion.export.path
    return convert.LinkFilter(paths, root)


class TestLinkFilter:
    @pytest.mark.skip
    def test_convert_internal_links_in_metadata(
        self,
        link_filter: convert.LinkFilter,
        db1_row1: notion.Page,
        db2_row1: notion.Page,
    ) -> None:
        metadata = link_filter.convert_links_in_metadata(db2_row1)

        assert metadata['In Other DB'] == f'[[{db1_row1.title}]]'

    def test_convert_internal_links_in_body(
        self,
        link_filter: convert.LinkFilter,
        page: notion.Page,
        page2: notion.Page,
    ) -> None:
        text = link_filter.convert_links_in_body(page)

        assert f'Page 1 links to [[{page2.title}]].' in text

    def test_convert_internal_links_to_databases_in_body(
        self,
        link_filter: convert.LinkFilter,
        page: notion.Page,
        db2: notion.Database,
    ) -> None:
        text = link_filter.convert_links_in_body(page)

        assert f'[[{db2.title}]]' in text

    def test_convert_relative_links_via_parent_directory(
        self,
        link_filter: convert.LinkFilter,
        level1: notion.Page,
        level2: notion.Page,
    ) -> None:
        text = link_filter.convert_links_in_body(level2)

        assert f'[[{level1.title}]]' in text

    def test_convert_relative_links_to_children(
        self,
        link_filter: convert.LinkFilter,
        level2: notion.Page,
        level3: notion.Page,
    ) -> None:

        text = link_filter.convert_links_in_body(level2)

        assert f'[[{level3.title}]]' in text
