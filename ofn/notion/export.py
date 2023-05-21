import os

from pathlib import Path
from typing import Generator, Type

from . import Database
from . import Page
from . import PageReader


__all__ = ['Export']


class Export:
    readers: dict[str, Type[PageReader]] = {'.md': Page, '.csv': Database}

    def __init__(self, path: Path) -> None:
        self.path = path

    def pages(self) -> Generator[PageReader, None, None]:
        for file in self._filenames():
            yield self.page_reader(file)

    def page_reader(self, file: Path) -> PageReader:
        reader_cls = self.__class__.readers[file.suffix]
        return reader_cls(file)

    def relative_path(self, page: PageReader) -> Path:
        """Return path of page relative to export directory"""
        return page.path.relative_to(self.path)

    def relative_path_of_parent(self, page: PageReader) -> Path:
        """Return path of page's parent relative to root of export"""
        parent_dir = page.path.parent
        if parent_dir == self.path:
            return Path('.')
        for suffix in ('.md', '.csv'):
            filename = parent_dir.with_suffix(suffix)
            if filename.exists():
                return filename.relative_to(self.path)
        raise RuntimeError(f"parent of '{page.path}' not found")

    def _filenames(self) -> Generator[Path, None, None]:
        for directory, subdirs, files in os.walk(self.path):
            subdirs.sort()
            for file in files:
                if Path(file).suffix in ('.csv', '.md'):
                    yield Path(directory) / file
