import pathlib

import pytest

from .context import notion
from .context import obsidian


def dir_for(path: pathlib.Path) -> pathlib.Path:
    return path.with_suffix('')


export_root = (pathlib.Path(__file__) / '..' / 'fixtures' / 'export').resolve()
page_md = export_root / 'Page 1 aa8df3c1387f410ba216327bb03849b2.md'
page2_md = export_root / 'Page 2 91e61e7995b449ab8e503bcd7c35d1cf.md'
level1_md = export_root / 'Level 1 5c6f5372c5bc4be5a18970a62067d4ff.md'
level2_md = dir_for(level1_md) / 'Level 2 929190a747eb476884d11bb2982fa294.md'
level3_md = dir_for(level2_md) / 'Level 3 8537bb486f7a467da4238eded948d068.md'
db1_csv = export_root / 'Database 1 79a86fc9f2854192989251cab55b0d05.csv'
db1_row1_md = dir_for(db1_csv) / 'Record 1 7ca9c60c93734e1fa1a66d5826a81703.md'
db1_row2_md = dir_for(db1_csv) / 'Record 2 366dabeed2764f8583b39407da930b01.md'
db2_csv = dir_for(page_md) / 'Database 2 b1ac5bfe257f4987ad375533e669863e.csv'
db2_row1_md = dir_for(db2_csv) / 'Record 1 946a3b487e9a43219b9bf3b65d37bc43.md'
db2_row2_md = dir_for(db2_csv) / 'Record 2 9adeebb79f0c465192fe2cb027f754dd.md'
db2_row3_md = dir_for(db2_csv) / 'Record 3 c00f3cbeac6840628121485bf9f5960b.md'
embeds_md = export_root / 'Embeds c59246a5fa3a4f61ad61e2c5608a81ef.md'
hero_png = dir_for(embeds_md) / 'obsidian-hero-section.png'
example_pdf = dir_for(embeds_md) / 'Example_PDF_file.pdf'


@pytest.fixture
def export() -> notion.Export:
    return notion.Export(export_root)


@pytest.fixture
def page() -> notion.Page:
    return notion.Page(page_md)


@pytest.fixture
def page2() -> notion.Page:
    return notion.Page(page2_md)


@pytest.fixture
def level1() -> notion.Page:
    return notion.Page(level1_md)


@pytest.fixture
def level2() -> notion.Page:
    return notion.Page(level2_md)


@pytest.fixture
def level3() -> notion.Page:
    return notion.Page(level3_md)


@pytest.fixture
def db1_row1() -> notion.Page:
    return notion.Page(db1_row1_md)


@pytest.fixture
def db1_row2() -> notion.Page:
    return notion.Page(db1_row2_md)


@pytest.fixture
def db2() -> notion.Database:
    return notion.Database(db2_csv)


@pytest.fixture
def db2_row1() -> notion.Page:
    return notion.Page(db2_row1_md)


@pytest.fixture
def db2_row2() -> notion.Page:
    return notion.Page(db2_row2_md)


@pytest.fixture
def db2_row3() -> notion.Page:
    return notion.Page(db2_row3_md)


@pytest.fixture
def embeds() -> notion.Page:
    return notion.Page(embeds_md)


@pytest.fixture
def png_image() -> notion.MediaFile:
    return notion.MediaFile(hero_png)


@pytest.fixture
def pdf_file() -> notion.MediaFile:
    return notion.MediaFile(example_pdf)


@pytest.fixture
def vault(tmp_path: pathlib.Path) -> obsidian.Vault:
    return obsidian.Vault(tmp_path)
