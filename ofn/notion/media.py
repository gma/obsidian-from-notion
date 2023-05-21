import dataclasses
import pathlib


__all__ = ['MediaFile']


@dataclasses.dataclass
class MediaFile:
    path: pathlib.Path

    @property
    def basename(self) -> str:
        return self.path.name
