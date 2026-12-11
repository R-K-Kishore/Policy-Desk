"""Split Markdown documents into heading-scoped, overlapping word chunks."""


def split_sections(markdown: str) -> list[tuple[str, str]]:
    """Group lines by Markdown heading (## ...), dropping empty sections."""
    sections: list[tuple[str, str]] = []
    heading = "Overview"
    lines: list[str] = []
    for raw in markdown.splitlines():
        line = raw.strip()
        if line.startswith("# "):
            continue
        if line.startswith("## "):
            if lines:
                sections.append((heading, " ".join(lines)))
                lines = []
            heading = line[3:].strip() or "Overview"
        elif line:
            lines.append(line)
    if lines:
        sections.append((heading, " ".join(lines)))
    return sections


def split_words(text: str, max_words: int = 120, overlap: int = 20) -> list[str]:
    """Cut long text into overlapping word windows."""
    if overlap >= max_words:
        raise ValueError("overlap must be smaller than max_words")
    words = text.split()
    pieces: list[str] = []
    start = 0
    while start < len(words):
        pieces.append(" ".join(words[start : start + max_words]))
        if start + max_words >= len(words):
            break
        start += max_words - overlap
    return pieces


def chunk_document(markdown: str, max_words: int = 120) -> list[tuple[str, str]]:
    """Split Markdown into (section, chunk_text) pairs."""
    chunks: list[tuple[str, str]] = []
    for section, body in split_sections(markdown):
        for piece in split_words(body, max_words=max_words):
            chunks.append((section, piece))
    return chunks
