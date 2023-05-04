from pathlib import Path

from .. import notion, obsidian
from . import LinkFilter
from . import PathMap


__all__ = ['Conversion']


class Conversion:
    def __init__(self, export: notion.Export, vault: obsidian.Vault) -> None:
        self.export = export
        self.vault = vault

    def determine_filenames(self) -> PathMap:
        self.vault.find_existing_filenames()
        paths: PathMap = PathMap()
        for page in self.export.pages():
            export_path = self.export.relative_path(page)
            paths[export_path] = self._vault_path(page, page.title, paths)
        return paths

    def migrate_from_notion(self, prefix: Path) -> None:
        paths = self.determine_filenames()
        for page_path, note_path in paths.items():
            page = self.export.page_reader(self.export.path / page_path)
            note = self.note_from_page(page, paths)
            self.vault.add_note(note, prefix / note_path)

    def note_from_page(
        self, page: notion.PageReader, paths: PathMap
    ) -> obsidian.Note:
        filter = LinkFilter(paths, self.export.path)
        note_body = page.body
        if page.body is not None:
            note_body = filter.convert_internal_links(page.path, page.body)
        return obsidian.Note(page.title, page.metadata, note_body)

    def _vault_path(
        self, page: notion.PageReader, title: str, paths: PathMap
    ) -> Path:
        basename = obsidian.basename_for_page(title)
        path = self._parent_vault_dir(page, paths) / basename
        return self.vault.unique_filename(path)

    def _parent_vault_dir(
        self, page: notion.PageReader, paths: PathMap
    ) -> Path:
        parent_path = self.export.relative_path_to_parent(page)
        if parent_path in paths:
            return paths[parent_path].with_suffix('')
        return Path('.')
