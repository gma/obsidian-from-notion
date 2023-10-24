import csv
import dataclasses
import datetime
import re
import urllib.parse

from pathlib import Path

from . import PathMap
from .. import notion


__all__ = [
    'DatabaseFilter',
    'DateTimeFilter',
    'Filter',
    'BodyLinkFilter',
    'MetadataLinkFilter',
]


@dataclasses.dataclass(init=False)
class PageWrapper:
    path: Path

    def __init__(self, path: Path) -> None:
        self.path = path

    def wrap(
        self,
        page: notion.PageReader,
        title: str | None = None,
        metadata: dict | None = None,
        body: str | None = None,
    ) -> None:
        self._page = page
        self._basename = page.basename
        self._title = title
        self._metadata = metadata
        self._body = body

    @property
    def basename(self) -> str:
        return self._basename

    @property
    def title(self) -> str:
        if self._title is not None:
            return self._title
        return self._page.title

    @property
    def metadata(self) -> dict:
        if self._metadata is not None:
            return self._metadata
        return self._page.metadata

    @property
    def body(self) -> str | None:
        if self._body is not None:
            return self._body
        return self._page.body


class Filter:
    def __init__(self, paths: PathMap, root: Path, prefix: Path) -> None:
        self.paths = paths
        self.root = root
        self.prefix = prefix

    def __call__(self, page: notion.PageReader) -> notion.PageReader:
        return self._wrap(page)

    def _wrap(
        self,
        page: notion.PageReader,
        title: str | None = None,
        metadata: dict | None = None,
        body: str | None = None,
    ) -> notion.PageReader:
        wrapper = PageWrapper(page.path)
        wrapper.wrap(page, title, metadata, body)
        return wrapper


class InvalidLink(RuntimeError):
    pass


class LinkFilter(Filter):
    def _target_path(self, page_path: Path, quoted_target: str) -> Path:
        target = urllib.parse.unquote(quoted_target)
        relative_to_page = page_path.parent / target
        return relative_to_page.resolve().relative_to(self.root.absolute())

    def _rewrite_link(self, target_path: Path) -> str:
        try:
            path = self.paths[target_path]
        except KeyError:
            raise InvalidLink(target_path)
        else:
            if path.suffix == '.md':
                return f'[[{path.stem}]]'
            return f'![[{path.name}]]'


class BodyLinkFilter(LinkFilter):
    link_pattern = re.compile(r'!?\[(?P<text>[^\]]+?)\]\((?P<target>[^)]+?)\)')

    def __call__(self, page: notion.PageReader) -> notion.PageReader:
        if isinstance(page, notion.Page):
            return self._wrap(page, body=self._convert(page))
        return page

    def _convert(self, page: notion.Page) -> str:
        def to_wikilink(match: re.Match) -> str:
            link = match.groupdict()
            path = self._target_path(page.path, link['target'])
            try:
                return self._rewrite_link(path)
            except InvalidLink:
                return match.group(0)

        return self.link_pattern.sub(to_wikilink, page.body)


class MetadataLinkFilter(LinkFilter):
    def __call__(self, page: notion.PageReader) -> notion.PageReader:
        return self._wrap(page, metadata=self._convert(page))

    def _field_as_links(self, page_path: Path, field_value: str) -> list:
        if not hasattr(field_value, 'split'):
            raise InvalidLink
        paths = [
            self._target_path(page_path, value)
            for value in field_value.split(', ')
        ]
        if not any(path in self.paths for path in paths):
            raise InvalidLink
        return [
            self._rewrite_link(self._target_path(page_path, value))
            for value in field_value.split(', ')
        ]

    def _convert(self, page: notion.PageReader) -> dict:
        metadata = {}
        for key, field_value in page.metadata.items():
            try:
                links = self._field_as_links(page.path, field_value)
                metadata[key] = links[0] if len(links) == 1 else links
            except InvalidLink:
                metadata[key] = field_value
        return metadata


class DateTimeFilter(Filter):
    def __call__(self, page: notion.PageReader) -> notion.PageReader:
        return self._wrap(page, metadata=self._convert(page))

    def _as_iso_8601_date(self, field_value: str) -> str:
        dt = datetime.datetime.strptime(field_value, '%B %d, %Y')
        return dt.strftime('%Y-%m-%d')

    def _as_iso_8601_time(self, field_value: str) -> str:
        dt = datetime.datetime.strptime(field_value, '%B %d, %Y %H:%M %p')
        return dt.isoformat()

    def _try_as_date_or_time(self, value: str) -> str:
        try:
            return self._as_iso_8601_date(value)
        except (TypeError, ValueError):
            try:
                return self._as_iso_8601_time(value)
            except (TypeError, ValueError):
                return value

    def _convert(self, page: notion.PageReader) -> dict:
        metadata: dict[str, str | dict] = {}
        for key, field_value in page.metadata.items():
            try:
                _from, to = field_value.split(' → ', 1)
            except (AttributeError, ValueError):
                metadata[key] = self._try_as_date_or_time(field_value)
            else:
                metadata[key] = {
                    'from': self._try_as_date_or_time(_from),
                    'to': self._try_as_date_or_time(to),
                }
        return metadata


class DatabaseFilter(Filter):
    class Field:
        def __init__(self, name: str) -> None:
            self.name = name

        @property
        def sanitized_name(self) -> str:
            return re.sub(r'[^a-z]+', '-', self.name.lower())

        def __str__(self) -> str:
            return f'{self.sanitized_name} AS "{self.name}"'

    def __call__(self, page: notion.PageReader) -> notion.PageReader:
        return self._wrap(page, body=self._convert(page))

    def _column_headings(self, database: notion.PageReader) -> list[str]:
        with database.path.open(encoding='utf-8-sig') as file:
            reader = csv.reader(file)
            columns = next(reader)
        return columns[1:]

    def _field_names(self, database: notion.PageReader) -> str:
        columns = self._column_headings(database)
        return ',\n  '.join(str(self.Field(col)) for col in columns)

    def _folder_path(self, database: notion.PageReader) -> Path:
        note_path = self.paths[database.path.relative_to(self.root)]
        return self.prefix / note_path.with_suffix('')

    def _convert(self, database: notion.PageReader) -> str:
        fields = self._field_names(database)
        db_folder = self._folder_path(database)
        return f"""```dataview
TABLE
  {fields}
FROM "{db_folder}"
WHERE file.folder = "{db_folder}"
```
"""
