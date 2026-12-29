from dataclasses import dataclass
from pathlib import Path
import re

FRONTMATTER = re.compile(r"^---\n(.*?)\n---\n", re.DOTALL)
TITLE = re.compile(r"^#\s+(.+)$", re.MULTILINE)


@dataclass(frozen=True)
class Document:
    source: str
    title: str
    body: str


def _strip_frontmatter(text: str) -> str:
    match = FRONTMATTER.match(text)
    if match:
        return text[match.end():]
    return text


def _pick_title(text: str, fallback: str) -> str:
    match = TITLE.search(text)
    if match:
        return match.group(1).strip()
    return fallback


class CorpusLoader:
    def __init__(self, root: Path | str):
        self.root = Path(root)

    def load(self) -> list[Document]:
        docs: list[Document] = []
        for path in sorted(self.root.rglob("*.md")):
            raw = path.read_text(encoding="utf-8")
            body = _strip_frontmatter(raw)
            title = _pick_title(body, path.stem)
            docs.append(
                Document(
                    source=str(path.relative_to(self.root)),
                    title=title,
                    body=body.strip(),
                )
            )
        return docs
