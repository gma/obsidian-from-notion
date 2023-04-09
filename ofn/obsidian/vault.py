from pathlib import Path


class Vault:
    def __init__(self, path: Path) -> None:
        self.path = path
