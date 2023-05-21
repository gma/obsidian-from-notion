import os

from pathlib import Path
from typing import Generator, Type

from . import Database
from . import ExportedFile
from . import MediaFile
from . import Page
from . import PageReader


__all__ = ['Export']


class Export:
    readers: dict[str, Type[PageReader]] = {'.md': Page, '.csv': Database}

    def __init__(self, path: Path) -> None:
        self.path = path

    def files(self) -> Generator[ExportedFile, None, None]:
        for directory, subdirs, files in os.walk(self.path):
            subdirs.sort()
            for file in files:
                yield self.file_reader(Path(directory) / file)

    def file_reader(self, file: Path) -> ExportedFile:
        default = MediaFile
        cls = self.__class__.readers.get(file.suffix, default)
        return cls(file)

    def relative_path(self, file: ExportedFile) -> Path:
        """Return path of page relative to export directory"""
        return file.path.relative_to(self.path)

    def relative_path_of_parent(self, file: ExportedFile) -> Path:
        """Return path of page's parent relative to root of export"""
        parent_dir = file.path.parent
        if parent_dir == self.path:
            return Path('.')
        for suffix in ('.md', '.csv'):
            filename = parent_dir.with_suffix(suffix)
            if filename.exists():
                return filename.relative_to(self.path)
        raise RuntimeError(f"parent of '{file.path}' not found")
