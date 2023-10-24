import functools
import io

from pathlib import Path


__all__ = ['Page']


class Page:
    def __init__(self, path: Path) -> None:
        assert path.exists(), f'page not found: {path}'
        self.path = path

    @property
    def basename(self) -> str:
        return self.title + '.md'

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

    def _in_database(self) -> bool:
        return self.path.parent.with_suffix('.csv').exists()

    @functools.lru_cache(maxsize=1024)
    def _load(self) -> tuple[dict, str]:
        with self.path.open('b') as f:
            self._skip_heading(f)
            metadata = self._read_metadata(f) if self._in_database() else {}
            body = f.read()
        return (metadata, body)

    def _skip_heading(self, file: io.IO) -> None:
        file.readline()
        file.readline()

    def _read_metadata(self, file: io.RawIOBase) -> dict:
        metadata: dict = {}
        while True:
            line = file.readline()
            try:
                key, value = line.rstrip().split(': ', 1)
                value = value.decode('unicode_escape')
            except ValueError:
                break
            else:
                metadata[key] = value
        return metadata
