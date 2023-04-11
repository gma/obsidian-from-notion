import os

from pathlib import Path
from typing import Generator

from .page import Page


class Export:
    def __init__(self, path: Path) -> None:
        self.path = path

    def files(self) -> Generator[Path, None, None]:
        for directory, _, files in os.walk(self.path):
            for file in files:
                if Path(file).suffix in ('.csv', '.md'):
                    yield Path(directory) / file

    def pages(self) -> Generator[Page, None, None]:
        for file in self.files():
            yield Page(file)
