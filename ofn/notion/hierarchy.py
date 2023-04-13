from pathlib import Path

from . import PageReader
from .database import Database
from .export import Export
from .page import Page


class HierarchyNode:
    """Calculates paths of exported files relative to root"""

    def __init__(self, export: Export, page: PageReader) -> None:
        self.export = export
        self.page = page

    @property
    def page_path(self) -> Path:
        return self.page.path.relative_to(self.export.path)

    @property
    def parent_path(self) -> Path:
        parent_dir = self.page.path.parent
        if parent_dir == self.export.path:
            return Path('.')
        for suffix in ('.md', '.csv'):
            filename = parent_dir.with_suffix(suffix)
            if filename.exists():
                return filename.relative_to(self.export.path)
        raise RuntimeError(f"parent of '{self.page.path}' not found")
