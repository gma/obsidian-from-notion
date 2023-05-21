import filecmp

from ..context import obsidian


def test_attachment_copies_file_into_vault(
    vault: obsidian.Vault, png_image: obsidian.Attachment
) -> None:
    attachment = obsidian.Attachment(png_image.path)
    path = vault.path / 'name-inside-vault.png'

    attachment.save(path)

    assert filecmp.cmp(png_image.path, path)
