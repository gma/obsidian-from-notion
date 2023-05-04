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
        if page.body is None:
            body = None
        else:
            body = self.convert_internal_links(page.path, page.body)
        return wrap(page, body=body)

    def convert_internal_links(self, page_path: Path, text: str) -> str:
        def to_wikilink(match: re.Match) -> str:
            link = match.groupdict()
            if self._internal_link(page_path, link['target']):
                return f"[[{link['text']}]]"
            return match.group(0)

        return self.link_pattern.sub(to_wikilink, text)

    def _internal_link(self, page_path: Path, quoted_target: str) -> bool:
        target = urllib.parse.unquote(quoted_target)
        path = self._relative_to_root(page_path.parent / target)
        return path in self.paths

    def _relative_to_root(self, path: Path) -> Path:
        return path.resolve().relative_to(self.root.absolute())
