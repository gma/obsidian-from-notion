import functools

from pathlib import Path


class Page:
    def __init__(self, path: Path) -> None:
        self.path = path

    @property
    def title(self) -> str:
        title, _ = self._load()
        return title

    @property
    def body(self) -> str:
        _, body = self._load()
        return body

    @functools.lru_cache(maxsize=1024)
    def _load(self) -> tuple[str, str]:
        with self.path.open() as f:
            title = f.readline().lstrip('# ').rstrip()
            f.readline()
            body = f.read()
        return (title, body)
