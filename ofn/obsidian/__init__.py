import pathlib
import typing


class File(typing.Protocol):
    """Implemented by types representing files created in the vault"""

    def save(self, path: pathlib.Path) -> None:
        ...


from .attachment import *
from .note import *
from .vault import *
