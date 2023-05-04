import dataclasses
import re
import urllib.parse

from pathlib import Path

from . import PathMap
from .. import notion


__all__ = ['LinkFilter']


@dataclasses.dataclass(init=False)
class PageData:
    path: Path
    title: str
    metadata: dict
    body: str | None

    def __init__(self, path: Path) -> None:
        self.path = path


def wrap(
    page: notion.PageReader, body: str | None = None
) -> notion.PageReader:
    wrapper = PageData(page.path)
    wrapper.title = page.title
    wrapper.metadata = page.metadata
    wrapper.body = page.body if body is None else body
    return wrapper


class LinkFilter:
    link_pattern = re.compile(r'\[(?P<text>[^\]]+?)\]\((?P<target>[^)]+?)\)')

    def __init__(self, paths: PathMap, root: Path) -> None:
        self.paths = paths
        self.root = root

    def call(self, page: notion.PageReader) -> notion.PageReader:
        body = None
        if isinstance(page, notion.Page):
            body = self.convert_links_in_body(page)
        return wrap(page, body=body)

    def convert_links_in_body(self, page: notion.Page) -> str:
        def to_wikilink(match: re.Match) -> str:
            link = match.groupdict()
            linked_path = self._target_path(page.path, link['target'])
            if linked_path in self.paths:
                note_name = self.paths[linked_path].stem
                return f'[[{note_name}]]'
            return match.group(0)

        return self.link_pattern.sub(to_wikilink, page.body)

    def _target_path(self, page_path: Path, quoted_target: str) -> Path:
        target = urllib.parse.unquote(quoted_target)
        return self._relative_to_root(page_path.parent / target)

    def _relative_to_root(self, path: Path) -> Path:
        return path.resolve().relative_to(self.root.absolute())
