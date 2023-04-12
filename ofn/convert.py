from pathlib import Path

from . import notion


class PathMap:
    def __init__(self, export: notion.Export) -> None:
        self.export = export
        self.paths: dict[Path, Path] = {}

    def vault_path(self, notion_page: notion.Page, basename: str) -> Path:
        node = notion.HierarchyNode(self.export, notion_page)
        self.paths[node.page_path] = self._parent_vault_dir(node) / basename
        return self.paths[node.page_path]

    def _parent_vault_dir(self, node: notion.HierarchyNode) -> Path:
        if node.parent_path in self.paths:
            return self.paths[node.parent_path].with_suffix('')
        return Path('.')
