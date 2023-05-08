from pathlib import Path

from .. import notion, obsidian
from . import BodyLinkFilter, DateTimeFilter, MetadataLinkFilter
from . import PathMap


__all__ = ['Conversion']


class Conversion:
    filters = (
        BodyLinkFilter,
        DateTimeFilter,
        MetadataLinkFilter,
    )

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
        for cls in self.filters:
            filter = cls(paths, self.export.path)
            page = filter(page)
        return obsidian.Note(page.title, page.metadata, page.body)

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
