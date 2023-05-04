import collections

from pathlib import Path


class PathMap(collections.UserDict[Path, Path]):
    def __contains__(self, key: object) -> bool:
        if super().__contains__(key):
            return True
        elif isinstance(key, Path) and key.suffix == '.md':
            return super().__contains__(key.with_suffix('.csv'))
        return False

    def __getitem__(self, key: Path) -> Path:
        try:
            return super().__getitem__(key)
        except KeyError:
            if key.suffix == '.md':
                return super().__getitem__(key.with_suffix('.csv'))
        raise KeyError


from .filter import *
from .conversion import *
