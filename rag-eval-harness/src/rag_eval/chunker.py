from dataclasses import dataclass
import re
from typing import Iterable

from .corpus import Document

_WORD = re.compile(r"\S+")


@dataclass(frozen=True)
class Chunk:
    source: str
    title: str
    index: int
    text: str
    start_word: int
    end_word: int


class SlidingWindowChunker:
    """Slice documents into overlapping word windows (tokens are model specific)."""

    def __init__(self, window: int = 320, overlap: int = 64):
        if overlap >= window:
            raise ValueError("overlap must be smaller than the window")
        self.window = window
        self.overlap = overlap

    def chunk(self, docs: Iterable[Document]) -> list[Chunk]:
        out: list[Chunk] = []
        step = self.window - self.overlap
        for doc in docs:
            words = _WORD.findall(doc.body)
            if not words:
                continue
            index = 0
            start = 0
            while start < len(words):
                end = min(start + self.window, len(words))
                out.append(
                    Chunk(
                        source=doc.source,
                        title=doc.title,
                        index=index,
                        text=" ".join(words[start:end]),
                        start_word=start,
                        end_word=end,
                    )
                )
                index += 1
                if end == len(words):
                    break
                start += step
        return out
