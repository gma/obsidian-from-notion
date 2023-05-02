from pathlib import Path

from .. import notion, obsidian
from . import PathMap


__all__ = ['Conversion']


class Conversion:
    def __init__(self, export: notion.Export, vault: obsidian.Vault) -> None:
        self.export = export
        self.vault = vault

    def determine_filenames(self) -> PathMap:
        self.vault.find_existing_filenames()
        paths: PathMap = {}
        for page in self.export.pages():
            note = self.note_from_page(page)
            export_path = self.export.relative_path(page)
            paths[export_path] = self._vault_path(page, note.basename, paths)
        return paths

    def migrate_from_notion(self, prefix: Path) -> None:
        for page_path, note_path in self.determine_filenames().items():
            page = self.export.page_reader(self.export.path / page_path)
            note = self.note_from_page(page)
            self.vault.add_note(note, prefix / note_path)

    def note_from_page(self, page: notion.PageReader) -> obsidian.Note:
        return obsidian.Note(page.title, page.metadata, page.body)

    def _vault_path(
        self, page: notion.PageReader, basename: str, paths: PathMap
    ) -> Path:
        path = self._parent_vault_dir(page, paths) / basename
        return self.vault.unique_filename(path)

    def _parent_vault_dir(
        self, page: notion.PageReader, paths: PathMap
    ) -> Path:
        parent_path = self.export.relative_path_to_parent(page)
        if parent_path in paths:
            return paths[parent_path].with_suffix('')
        return Path('.')
