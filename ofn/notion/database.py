import csv
import functools
import pathlib


__all__ = ['Database']


class Database:
    def __init__(self, path: pathlib.Path) -> None:
        self.path = path
        self.metadata: dict = {}
        self.body = None

    @property
    def title(self) -> str:
        return self.path.stem.rsplit(' ', 1)[0]

    def record_for_page(self, title: str) -> dict:
        self._load()
        return self._records[title]

    @functools.lru_cache
    def _load(self) -> None:
        self._records = {}
        with self.path.open(encoding='utf-8-sig', newline='') as f:
            index_key = 'Name'
            for row in csv.DictReader(f):
                record = {key: row[key] for key in row.keys() - {index_key}}
                self._records[row[index_key]] = record
