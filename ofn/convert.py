from pathlib import Path

from . import notion, obsidian


class Conversion:
    def __init__(self, export: notion.Export, vault: obsidian.Vault) -> None:
        self.export = export
        self.vault = vault
        self.paths: dict[Path, Path] = {}

    def migrate_from_notion(self) -> None:
        for page in self.export.pages():
            note = self.note_from_page(page)
            self.vault.add_note(note, self._vault_path(page, note.basename))

    def note_from_page(self, page: notion.PageReader) -> obsidian.Note:
        return obsidian.Note(page.title, page.metadata, page.body)

    def _vault_path(self, page: notion.PageReader, basename: str) -> Path:
        export_path = self.export.relative_path(page)
        path = self._parent_vault_dir(page) / basename
        self.paths[export_path] = path
        return path

    def _parent_vault_dir(self, page: notion.PageReader) -> Path:
        parent_path = self.export.relative_path_to_parent(page)
        if parent_path in self.paths:
            return self.paths[parent_path].with_suffix('')
        return Path('.')
