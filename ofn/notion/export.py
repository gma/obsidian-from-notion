import os

from pathlib import Path
from typing import Generator, Type

from . import PageReader
from .database import Database
from .page import Page


class Export:
    readers: dict[str, Type[PageReader]] = {'.md': Page, '.csv': Database}

    def __init__(self, path: Path) -> None:
        self.path = path

    def files(self) -> Generator[Path, None, None]:
        for directory, _, files in os.walk(self.path):
            for file in files:
                if Path(file).suffix in ('.csv', '.md'):
                    yield Path(directory) / file

    def pages(self) -> Generator[PageReader, None, None]:
        for file in self.files():
            yield self.page_reader(file)

    def page_reader(self, file: Path) -> PageReader:
        reader_cls = self.__class__.readers[file.suffix]
        return reader_cls(file)
