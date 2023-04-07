import os
from pathlib import Path
from typing import Generator


class Export:
    def __init__(self, path: Path) -> None:
        self.path = path

    def files(self) -> Generator[Path, None, None]:
        for directory, _, files in os.walk(self.path):
            for file in files:
                yield Path(directory) / file
