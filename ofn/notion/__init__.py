import pathlib
import typing


class ExportedFile(typing.Protocol):
    """Implemented by types representing a file in the Notion export"""

    path: pathlib.Path

    @property
    def basename(self) -> str:
        ...


class PageReader(typing.Protocol):
    """Implemented by types representing a Notion page"""

    path: pathlib.Path

    def __init__(self, path: pathlib.Path) -> None:
        ...

    @property
    def basename(self) -> str:
        ...

    @property
    def title(self) -> str:
        ...

    @property
    def metadata(self) -> dict:
        ...

    @property
    def body(self) -> str | None:
        ...


from .database import *
from .media import *
from .page import *
from .export import *
