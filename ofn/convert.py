from pathlib import Path

from . import notion, obsidian


class PathMap:
    def __init__(self, export: notion.Export) -> None:
        self.export = export
        self.paths: dict[Path, Path] = {}

    def vault_path(self, page: notion.PageReader, basename: str) -> Path:
        page_path = self.export.relative_path(page)
        self.paths[page_path] = self._parent_vault_dir(page) / basename
        return self.paths[page_path]

    def _parent_vault_dir(self, page: notion.PageReader) -> Path:
        parent_path = self.export.relative_path_to_parent(page)
        if parent_path in self.paths:
            return self.paths[parent_path].with_suffix('')
        return Path('.')


class Conversion:
    def __init__(self, export: notion.Export, vault: obsidian.Vault) -> None:
        self.export = export
        self.vault = vault

    def migrate_from_notion(self) -> None:
        path_map = PathMap(self.export)
        for page in self.export.pages():
            note = self.note_from_page(page)
            path = path_map.vault_path(page, note.basename)
            self.vault.add_note(note, path)

    def note_from_page(self, page: notion.PageReader) -> obsidian.Note:
        return obsidian.Note(page.title, page.metadata, page.body)
