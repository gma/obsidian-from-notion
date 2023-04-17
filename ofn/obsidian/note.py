import dataclasses
import os
import pathlib
import sys

import yaml


__all__ = ['Note']


@dataclasses.dataclass
class Note:
    name: str
    metadata: dict
    body: str | None

    @property
    def basename(self) -> str:
        return self.name + '.md'

    @property
    def is_exported_database(self) -> bool:
        return self.body is None

    def save(self, filename: pathlib.Path) -> None:
        os.makedirs(filename.parent, exist_ok=True)
        if not self.is_exported_database:
            with open(filename, 'w') as f:
                f.write(str(self))

    def __str__(self) -> str:
        sections = [f'# {self.name}']
        if self.metadata:
            sections.insert(0, self._front_matter())
        if self.body is not None:
            sections.append(self.body)
        return '\n\n'.join(sections)

    def _front_matter(self) -> str:
        separator = '---'
        metadata_yaml = yaml.safe_dump(
            self.metadata, width=sys.maxsize
        ).rstrip()
        return f'{separator}\n{metadata_yaml}\n{separator}'
