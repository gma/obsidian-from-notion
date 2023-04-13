from pathlib import Path

from . import notion
from . import obsidian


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


class Conversion:
    def __init__(self, vault: obsidian.Vault) -> None:
        self.vault = vault

    def migrate_from_notion(self, export: notion.Export) -> None:
        for notion in export.pages():
            obsidian_page = self.convert_page(notion)
            with open(self.vault.path / obsidian_page.basename, 'w') as f:
                f.write(str(obsidian_page))

    def convert_page(self, page: notion.Page) -> obsidian.Page:
        return obsidian.Page(page.title, page.metadata, page.body)
