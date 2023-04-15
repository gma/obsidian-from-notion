from pathlib import Path

from .note import Note


class Vault:
    def __init__(self, path: Path) -> None:
        self.path = path

    def add_note(self, note: Note, path: Path) -> None:
        note.save(self.path / path)
