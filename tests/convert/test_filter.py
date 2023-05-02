from ..context import convert, notion


class TestLinkFilter:
    def test_convert_internal_links(
        self,
        conversion: convert.Conversion,
        page: notion.Page,
        page2: notion.Page,
    ) -> None:
        paths = conversion.determine_filenames()
        root = conversion.export.path
        link_filter = convert.LinkFilter(paths, root)

        text = link_filter.convert_internal_links(page.path, page.body)

        assert f'Page 1 links to [[{page2.title}]].' in text

    def test_convert_internal_links_to_databases(
        self,
        conversion: convert.Conversion,
        page: notion.Page,
        database: notion.Database,
    ) -> None:
        paths = conversion.determine_filenames()
        root = conversion.export.path
        link_filter = convert.LinkFilter(paths, root)

        text = link_filter.convert_internal_links(page.path, page.body)

        assert f'[[{database.title}]]' in text

    def test_convert_relative_links_via_parent_directory(
        self,
        conversion: convert.Conversion,
        level1: notion.Page,
        level2: notion.Page,
    ) -> None:
        paths = conversion.determine_filenames()
        root = conversion.export.path
        link_filter = convert.LinkFilter(paths, root)

        text = link_filter.convert_internal_links(level2.path, level2.body)

        assert f'[[{level1.title}]]' in text

    def test_convert_relative_links_to_children(
        self,
        conversion: convert.Conversion,
        level2: notion.Page,
        level3: notion.Page,
    ) -> None:
        paths = conversion.determine_filenames()
        root = conversion.export.path
        link_filter = convert.LinkFilter(paths, root)

        text = link_filter.convert_internal_links(level2.path, level2.body)

        assert f'[[{level3.title}]]' in text
