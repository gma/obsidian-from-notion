import re
import urllib.parse

from pathlib import Path

from . import notion, obsidian


class LinkFilter:
    markdown_link_pattern = re.compile(r'\[([^\]]+?)\]\(([^)]+?)\)')

    def __init__(self, paths: dict[Path, Path], root: Path) -> None:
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
        self.paths: dict[Path, Path] = {}

    def determine_filenames(self) -> dict[Path, Path]:
        paths = {}
        for page in self.export.pages():
            note = self.note_from_page(page)
            vault_path = self._vault_path(page, note.basename)
            paths[self.export.relative_path(page)] = vault_path
        return paths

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
