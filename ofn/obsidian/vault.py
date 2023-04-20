import os

from pathlib import Path

from . import Note


__all__ = ['Vault']


class Vault:
    def __init__(self, path: Path) -> None:
        self.path = path
        self.existing_filenames: set[str] = set()

    def find_existing_filenames(self) -> None:
        for _, _, files in os.walk(self.path):
            for file in sorted(files):
                self.existing_filenames.add(Path(file).name)

    def unique_filename(self, path: Path) -> Path:
        unique_path = path
        counter = 1
        while unique_path.name in self.existing_filenames:
            unique_path = self._path_with_suffix(path, counter)
            counter += 1
        self.existing_filenames.add(unique_path.name)
        return unique_path

    def add_note(self, note: Note, path: Path) -> None:
        note.save(self.path / path)

    def _path_with_suffix(self, path: Path, number: int) -> Path:
        basename = str(path.stem) + f' ({number})'
        return (path.parent / basename).with_suffix(path.suffix)
