import pathlib

import pytest

from ..context import convert, notion


def filter_fixture(
    conversion: convert.Conversion, cls: type
) -> convert.Filter:
    paths = conversion.determine_filenames()
    root = conversion.export.path
    prefix = pathlib.Path('Import')
    return cls(paths, root, prefix)


@pytest.fixture
def body_link_filter(conversion: convert.Conversion) -> convert.Filter:
    return filter_fixture(conversion, convert.BodyLinkFilter)


@pytest.fixture
def metadata_link_filter(conversion: convert.Conversion) -> convert.Filter:
    return filter_fixture(conversion, convert.MetadataLinkFilter)


class TestBodyLinkFilter:
    def test_convert_link_to_page(
        self,
        body_link_filter: convert.BodyLinkFilter,
        page: notion.Page,
        page2: notion.Page,
    ) -> None:
        modified = body_link_filter(page)

        assert isinstance(modified.body, str)
        assert f'Page 1 links to [[{page2.title}]].' in modified.body

    def test_convert_link_to_database(
        self,
        body_link_filter: convert.BodyLinkFilter,
        page: notion.Page,
        db2: notion.Database,
    ) -> None:
        modified = body_link_filter(page)

        assert isinstance(modified.body, str)
        assert f'[[{db2.title}]]' in modified.body

    def test_convert_link_to_image(
        self,
        body_link_filter: convert.BodyLinkFilter,
        embeds: notion.Page,
        png_image: notion.MediaFile,
    ) -> None:
        modified = body_link_filter(embeds)

        assert isinstance(modified.body, str)
        assert f'![[{png_image.basename}]]' in modified.body

    def test_convert_link_to_embedded_pdf(
        self,
        body_link_filter: convert.BodyLinkFilter,
        embeds: notion.Page,
        pdf_file: notion.MediaFile,
    ) -> None:
        modified = body_link_filter(embeds)

        assert isinstance(modified.body, str)
        assert f'![[{pdf_file.basename}]]' in modified.body

    def test_convert_relative_links_via_parent_directory(
        self,
        body_link_filter: convert.BodyLinkFilter,
        level1: notion.Page,
        level2: notion.Page,
    ) -> None:
        modified = body_link_filter(level2)

        assert isinstance(modified.body, str)
        assert f'[[{level1.title}]]' in modified.body

    def test_convert_relative_links_to_children(
        self,
        body_link_filter: convert.BodyLinkFilter,
        level2: notion.Page,
        level3: notion.Page,
    ) -> None:
        modified = body_link_filter(level2)

        assert isinstance(modified.body, str)
        assert f'[[{level3.title}]]' in modified.body


class TestMetadataLinkFilter:
    def test_convert_single_link(
        self,
        metadata_link_filter: convert.MetadataLinkFilter,
        db1_row1: notion.Page,
        db2_row1: notion.Page,
    ) -> None:
        modified = metadata_link_filter(db2_row1)

        assert modified.metadata['In Other DB'] == f'[[{db1_row1.title}]]'

    def test_convert_multiple_links(
        self,
        metadata_link_filter: convert.MetadataLinkFilter,
        db1_row1: notion.Page,
        db1_row2: notion.Page,
        db2_row2: notion.Page,
    ) -> None:
        modified = metadata_link_filter(db2_row2)

        links = modified.metadata['In Other DB']

        assert links == [f'[[{page.title}]]' for page in (db1_row1, db1_row2)]

    def test_other_fields_containing_commas_not_changed(
        self,
        metadata_link_filter: convert.MetadataLinkFilter,
        db2_row1: notion.Page,
    ) -> None:
        modified = metadata_link_filter(db2_row1)

        assert modified.metadata['Date'] == 'April 6, 2023'


@pytest.fixture
def date_filter(conversion: convert.Conversion) -> convert.Filter:
    return filter_fixture(conversion, convert.DateTimeFilter)


class TestDateFilter:
    def test_convert_date_to_iso_8601_format(
        self,
        date_filter: convert.DateTimeFilter,
        db2_row1: notion.PageReader,
    ) -> None:
        modified = date_filter(db2_row1)

        assert modified.metadata['Date'] == '2023-04-06'

    def test_convert_date_and_time_to_iso_8601_format(
        self,
        date_filter: convert.DateTimeFilter,
        db2_row2: notion.PageReader,
    ) -> None:
        modified = date_filter(db2_row2)

        assert modified.metadata['Date'] == '2023-04-06T12:00:00'

    def test_split_date_range_discarding_end_date(
        self,
        date_filter: convert.DateTimeFilter,
        db2_row3: notion.PageReader,
    ) -> None:
        modified = date_filter(db2_row3)

        assert modified.metadata['Date']['from'] == '2023-04-06T12:00:00'
        assert modified.metadata['Date']['to'] == '2023-04-12T12:00:00'


@pytest.fixture
def db_filter(conversion: convert.Conversion) -> convert.Filter:
    return filter_fixture(conversion, convert.DatabaseFilter)


class TestDatabaseFilter:
    def test_display_dataview_table(
        self, db_filter: convert.DatabaseFilter, db2: notion.Database
    ) -> None:
        modified = db_filter(db2)

        assert isinstance(modified.body, str)
        assert '```dataview\n' in modified.body

    def test_table_includes_columns_in_database(
        self, db_filter: convert.DatabaseFilter, db2: notion.Database
    ) -> None:
        modified = db_filter(db2)

        assert isinstance(modified.body, str)
        assert '  in-other-db AS "In Other DB",' in modified.body

    def test_from_clause_matches_folder_path(
        self, db_filter: convert.DatabaseFilter, db2: notion.Database
    ) -> None:
        modified = db_filter(db2)
        db_note_path = db_filter.paths[db2.path.relative_to(db_filter.root)]
        db_folder = db_filter.prefix / db_note_path.with_suffix('')

        assert isinstance(modified.body, str)
        assert f'FROM "{db_folder}"' in modified.body
        assert f'WHERE file.folder = "{db_folder}"' in modified.body
