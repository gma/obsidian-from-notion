import pytest

from ..context import convert, notion, obsidian


@pytest.fixture
def conversion(
    export: notion.Export, vault: obsidian.Vault
) -> convert.Conversion:
    return convert.Conversion(export, vault)
