import pathlib
import typing


class PageReader(typing.Protocol):
    path: pathlib.Path

    def __init__(self, path: pathlib.Path) -> None:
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


from .database import Database
from .page import Page

from .export import Export
from .hierarchy import HierarchyNode
