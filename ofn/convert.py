from pathlib import Path

from . import notion
from . import obsidian


class PathMap:
    def __init__(self, export: notion.Export) -> None:
        self.export = export
        self.paths: dict[Path, Path] = {}

    def vault_path(self, page: notion.PageReader, basename: str) -> Path:
        node = notion.HierarchyNode(self.export, page)
        self.paths[node.page_path] = self._parent_vault_dir(node) / basename
        return self.paths[node.page_path]

    def _parent_vault_dir(self, node: notion.HierarchyNode) -> Path:
        if node.parent_path in self.paths:
            return self.paths[node.parent_path].with_suffix('')
        return Path('.')


class Conversion:
    def __init__(self, export: notion.Export, vault: obsidian.Vault) -> None:
        self.export = export
        self.vault = vault

    def migrate_from_notion(self) -> None:
        path_map = PathMap(self.export)
        for notion_page in self.export.pages():
            obsidian_page = self.convert_page(notion_page)
            path = path_map.vault_path(notion_page, obsidian_page.basename)
            self.vault.add_page(obsidian_page, path)

    def convert_page(self, page: notion.PageReader) -> obsidian.Page:
        return obsidian.Page(page.title, page.metadata, page.body)
