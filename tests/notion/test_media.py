from ..context import notion


def test_determine_basename_from_filename(png_image: notion.MediaFile) -> None:
    assert png_image.basename == png_image.path.name
