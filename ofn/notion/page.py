import functools
import io

from pathlib import Path

from . import database


__all__ = ['Page']


class Page:
    def __init__(self, path: Path) -> None:
        assert path.exists(), f'page not found: {path}'
        self.path = path

    @property
    def title(self) -> str:
        return self.path.stem.rsplit(' ', 1)[0]

    @property
    def metadata(self) -> dict:
        metadata, _ = self._load()
        return metadata

    @property
    def body(self) -> str:
        _, body = self._load()
        return body

    @functools.lru_cache(maxsize=1024)
    def _load(self) -> tuple[dict, str]:
        with self.path.open() as f:
            self._skip_heading(f)
            metadata = self._load_metadata_from_database(self.title)
            body = self._read_body(metadata, f)
        return (metadata, body)

    def _load_metadata_from_database(self, title: str) -> dict:
        db_path = self.path.parent.with_suffix('.csv')
        if db_path.exists():
            db = database.Database(db_path)
            return db.record_for_page(title)
        return {}

    def _skip_heading(self, file: io.TextIOBase) -> None:
        file.readline()
        file.readline()

    def _read_body(self, metadata: dict, file: io.TextIOBase) -> str:
        if metadata:
            line = file.readline()
            while line.strip() != '':
                line = file.readline()
        return file.read()
