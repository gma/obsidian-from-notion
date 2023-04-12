import dataclasses
import sys

import yaml


@dataclasses.dataclass
class Page:
    title: str
    metadata: dict
    body: str

    @property
    def basename(self) -> str:
        return self.title + '.md'

    def __str__(self) -> str:
        blocks = [f'# {self.title}', self.body]
        if self.metadata:
            blocks.insert(0, self._front_matter())
        return '\n\n'.join(blocks)

    def _front_matter(self) -> str:
        separator = '---'
        metadata_yaml = yaml.safe_dump(
            self.metadata, width=sys.maxsize
        ).rstrip()
        return f'{separator}\n{metadata_yaml}\n{separator}'
