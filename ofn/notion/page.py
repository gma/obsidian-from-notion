import functools

from pathlib import Path

from . import database


class Page:
    def __init__(self, path: Path) -> None:
        self.path = path

    @property
    def title(self) -> str:
        title, _, _ = self._load()
        return title

    @property
    def metadata(self) -> dict:
        _, metadata, _ = self._load()
        return metadata

    @property
    def body(self) -> str:
        _, _, body = self._load()
        return body

    @functools.lru_cache(maxsize=1024)
    def _load(self) -> tuple[str, dict, str]:
        with self.path.open() as f:
            title = f.readline().lstrip('# ').rstrip()
            f.readline()
            body = f.read()
        metadata = self._load_metadata(title)
        return (title, metadata, body)

    def _load_metadata(self, title: str) -> dict:
        db_path = self.path.parent.with_suffix('.csv')
        if db_path.exists():
            db = database.Database(db_path)
            return db.record_for_page(title)
        return {}
