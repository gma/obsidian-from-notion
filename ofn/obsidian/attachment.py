import dataclasses
import os
import pathlib
import shutil


__all__ = ['Attachment']


@dataclasses.dataclass
class Attachment:
    path: pathlib.Path

    def save(self, path: pathlib.Path) -> None:
        os.makedirs(path.parent, exist_ok=True)
        shutil.copyfile(self.path, path)
