from pathlib import Path

from .page import Page


class Vault:
    def __init__(self, path: Path) -> None:
        self.path = path

    def add_page(self, page: Page, path: Path) -> None:
        page.save(self.path / path)
