from pathlib import Path
from typing import Type

from .. import notion, obsidian
from . import BodyLinkFilter
from . import DatabaseFilter
from . import DateTimeFilter
from . import MetadataLinkFilter
from . import PathMap


__all__ = ['Conversion']


class Conversion:
    filters: dict[Type[notion.PageReader], tuple] = {
        notion.Database: (DatabaseFilter,),
        notion.Page: (
            BodyLinkFilter,
            DateTimeFilter,
            MetadataLinkFilter,
        ),
    }

    def __init__(self, export: notion.Export, vault: obsidian.Vault) -> None:
        self.export = export
        self.vault = vault

    def determine_filenames(self) -> PathMap:
        self.vault.find_existing_filenames()
        paths: PathMap = PathMap()
        for file in self.export.files():
            export_path = self.export.relative_path(file)
            paths[export_path] = self._vault_path(file, paths)
        return paths

    def migrate_from_notion(self, prefix: Path) -> None:
        paths = self.determine_filenames()
        for export_path, vault_path in paths.items():
            reader = self.export.file_reader(self.export.path / export_path)
            file: obsidian.File
            if isinstance(reader, (notion.Page, notion.Database)):
                file = self.note_from_page(reader, paths, prefix)
            else:
                file = obsidian.Attachment(reader.path)
            self.vault.add_file(file, prefix / vault_path)

    def note_from_page(
        self, page: notion.PageReader, paths: PathMap, prefix: Path
    ) -> obsidian.Note:
        for cls in self.filters[page.__class__]:
            filter = cls(paths, self.export.path, prefix)
            page = filter(page)
        return obsidian.Note(page.title, page.metadata, page.body)

    def _vault_path(self, file: notion.ExportedFile, paths: PathMap) -> Path:
        path = self._dir_in_vault(file, paths) / file.basename
        return self.vault.unique_filename(path)

    def _dir_in_vault(self, file: notion.ExportedFile, paths: PathMap) -> Path:
        parent_file = self.export.relpath_of_parent_file(file)
        try:
            return paths[parent_file].with_suffix('')
        except KeyError:
            return Path('.')
