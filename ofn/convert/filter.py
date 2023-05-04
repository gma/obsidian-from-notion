import dataclasses
import re
import urllib.parse

from pathlib import Path

from . import PathMap
from .. import notion


__all__ = ['LinkFilter', 'BodyLinkFilter', 'MetadataLinkFilter']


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
        self._title = title
        self._metadata = metadata
        self._body = body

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
    def __init__(self, paths: PathMap, root: Path) -> None:
        self.paths = paths
        self.root = root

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
            note_path = self.paths[target_path]
        except KeyError:
            raise InvalidLink(target_path)
        else:
            return f'[[{note_path.stem}]]'


class BodyLinkFilter(LinkFilter):
    link_pattern = re.compile(r'\[(?P<text>[^\]]+?)\]\((?P<target>[^)]+?)\)')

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
