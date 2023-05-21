import pathlib
import typing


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
from .page import *
from .export import *
