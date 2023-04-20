import re
import urllib.parse

from pathlib import Path

from . import notion, obsidian


PathMap = dict[Path, Path]


class LinkFilter:
    markdown_link_pattern = re.compile(r'\[([^\]]+?)\]\(([^)]+?)\)')

    def __init__(self, paths: PathMap, root: Path) -> None:
        self.paths = paths
        self.root = root

    def convert_internal_links(self, page_path: Path, text: str) -> str:
        def to_wikilink(match: re.Match) -> str:
            link_text = match.group(1)
            link_target = match.group(2)
            if self._internal_link(page_path, link_target):
                return f'[[{link_text}]]'
            return match.group(0)

        return self.markdown_link_pattern.sub(to_wikilink, text)

    def _internal_link(self, page_path: Path, target: str) -> bool:
        filename = urllib.parse.unquote(target)
        path = self._path_relative_to_root(page_path, filename)
        return path in self.paths or self._database_exists_at_path(path)

    def _path_relative_to_root(self, page_path: Path, target: str) -> Path:
        absolute_target_path = (page_path.parent / target).resolve()
        return absolute_target_path.relative_to(self.root.absolute())

    def _database_exists_at_path(self, path: Path) -> bool:
        return path.with_suffix('.csv') in self.paths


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

    def migrate_from_notion(self) -> None:
        for page_path, note_path in self.determine_filenames().items():
            page = self.export.page_reader(self.export.path / page_path)
            note = self.note_from_page(page)
            self.vault.add_note(note, note_path)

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
