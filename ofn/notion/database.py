import pathlib


__all__ = ['Database']


class Database:
    def __init__(self, path: pathlib.Path) -> None:
        self.path = path
        self.metadata: dict = {}
        self.body = None

    @property
    def basename(self) -> str:
        return self.title + '.md'

    @property
    def title(self) -> str:
        return self.path.stem.rsplit(' ', 1)[0]
