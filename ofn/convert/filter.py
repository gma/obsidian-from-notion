import re
import urllib.parse

from pathlib import Path

from . import PathMap


__all__ = ['LinkFilter']


class LinkFilter:
    link_pattern = re.compile(r'\[(?P<text>[^\]]+?)\]\((?P<target>[^)]+?)\)')

    def __init__(self, paths: PathMap, root: Path) -> None:
        self.paths = paths
        self.root = root

    def convert_internal_links(self, page_path: Path, text: str) -> str:
        def to_wikilink(match: re.Match) -> str:
            link = match.groupdict()
            if self._internal_link(page_path, link['target']):
                return f"[[{link['text']}]]"
            return match.group(0)

        return self.link_pattern.sub(to_wikilink, text)

    def _internal_link(self, page_path: Path, target: str) -> bool:
        filename = urllib.parse.unquote(target)
        path = self._path_relative_to_root(page_path, filename)
        return path in self.paths or self._database_exists_at_path(path)

    def _path_relative_to_root(self, page_path: Path, target: str) -> Path:
        absolute_target_path = (page_path.parent / target).resolve()
        return absolute_target_path.relative_to(self.root.absolute())

    def _database_exists_at_path(self, path: Path) -> bool:
        return path.with_suffix('.csv') in self.paths
