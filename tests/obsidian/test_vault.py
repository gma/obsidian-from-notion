from pathlib import Path

from ..context import obsidian


def test_vault_knows_its_path() -> None:
    path = Path('path/to/vault')

    vault = obsidian.Vault(path)

    assert vault.path == path
