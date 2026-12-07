from __future__ import annotations

import re
from pathlib import Path

from src.schemas import ChildChunk, ParentChunk
from src.text_utils import estimate_tokens

_HEADING_RE = re.compile(r"^(#{1,4})\s+(.+?)\s*$")
_TABLE_TAG_RE = re.compile(r"\[TABLE:([A-Za-z0-9_\-.]+)(?:\s*\|\s*img:([^\]]+))?\]", re.IGNORECASE)
_FIGURE_TAG_RE = re.compile(r"\[FIGURE:([A-Za-z0-9_\-.]+)(?:\s*\|\s*img:([^\]]+))?\]", re.IGNORECASE)
_PAGE_FILE_RE = re.compile(r"(\d+)")


def _is_table_line(line: str) -> bool:
    stripped = line.strip()
    return stripped.startswith("|") and stripped.count("|") >= 2


def _extract_tags(text: str) -> tuple[bool, bool, list[str], list[str]]:
    table_ids: list[str] = []
    image_refs: list[str] = []
    has_table = False
    has_figure = False

    for match in _TABLE_TAG_RE.finditer(text):
        has_table = True
        table_ids.append(match.group(1).strip())
        if match.group(2):
            image_refs.append(match.group(2).strip())
    for match in _FIGURE_TAG_RE.finditer(text):
        has_figure = True
        if match.group(2):
            image_refs.append(match.group(2).strip())

    if any(_is_table_line(line) for line in text.splitlines()):
        has_table = True

    dedup_imgs = list(dict.fromkeys(image_refs))
    dedup_tables = list(dict.fromkeys(table_ids))
    return has_table, has_figure, dedup_imgs, dedup_tables


def _split_into_atomic_blocks(lines: list[str]) -> list[tuple[str, str]]:
    """Split section body into indivisible blocks: ('table'|'formula'|'figure'|'text', content)."""
    blocks: list[tuple[str, str]] = []
    idx = 0
    n = len(lines)

    while idx < n:
        line = lines[idx]
        stripped = line.strip()
        if not stripped or stripped.startswith("<!--"):
            idx += 1
            continue

        # Whole Markdown table (never split mid-table).
        if _is_table_line(line):
            buf = [line.rstrip()]
            idx += 1
            while idx < n and _is_table_line(lines[idx]):
                buf.append(lines[idx].rstrip())
                idx += 1
            blocks.append(("table", "\n".join(buf)))
            continue

        # Display LaTeX formula block $$...$$.
        if stripped.startswith("$$"):
            buf = [line.rstrip()]
            if stripped.endswith("$$") and len(stripped) > 4:
                idx += 1
            else:
                idx += 1
                while idx < n:
                    buf.append(lines[idx].rstrip())
                    if lines[idx].strip().endswith("$$"):
                        idx += 1
                        break
                    idx += 1
            blocks.append(("formula", "\n".join(buf)))
            continue

        # Regular paragraph / figure description block.
        buf = [line.rstrip()]
        idx += 1
        while idx < n:
            nxt = lines[idx]
            nxt_s = nxt.strip()
            if not nxt_s or _is_table_line(nxt) or nxt_s.startswith("$$") or _HEADING_RE.match(nxt):
                break
            buf.append(nxt.rstrip())
            idx += 1
        paragraph = "\n".join(buf).strip()
        kind = "figure" if _FIGURE_TAG_RE.search(paragraph) else "table" if _TABLE_TAG_RE.search(paragraph) else "text"
        # Attach a table caption right before its Markdown table into one block.
        if kind == "table" and idx < n:
            peek = idx
            while peek < n and not lines[peek].strip():
                peek += 1
            if peek < n and _is_table_line(lines[peek]):
                table_lines = [paragraph]
                idx = peek
                while idx < n and _is_table_line(lines[idx]):
                    table_lines.append(lines[idx].rstrip())
                    idx += 1
                blocks.append(("table", "\n".join(table_lines)))
                continue
        blocks.append((kind, paragraph))

    return blocks


def _split_long_paragraph(text: str, max_tokens: int, overlap_tokens: int) -> list[str]:
    if estimate_tokens(text) <= max_tokens:
        return [text]
    words = text.split()
    max_words = max(20, int(max_tokens / 1.4))
    overlap_words = min(max_words - 5, max(0, int(overlap_tokens / 1.4)))
    chunks: list[str] = []
    start = 0
    while start < len(words):
        end = min(len(words), start + max_words)
        chunks.append(" ".join(words[start:end]))
        if end >= len(words):
            break
        start = max(start + 1, end - overlap_words)
    return chunks


def parse_page_markdown(
    markdown_text: str,
    *,
    source: str,
    page: int,
    default_chapter: str = "",
    default_section: str = "",
    child_max_tokens: int = 320,
    child_overlap_tokens: int = 50,
    default_page_image: str | None = None,
) -> tuple[list[ParentChunk], list[ChildChunk], str, str]:
    """Parse one page of structured Markdown into Parent and Child chunks preserving tables/figures."""
    chapter = default_chapter
    section = default_section
    sections: list[tuple[str, str, list[str]]] = []
    current_lines: list[str] = []

    def _flush() -> None:
        if any(line.strip() and not line.strip().startswith("<!--") for line in current_lines):
            sections.append((chapter, section, list(current_lines)))

    for raw_line in markdown_text.splitlines():
        heading = _HEADING_RE.match(raw_line)
        if heading:
            level = len(heading.group(1))
            title = heading.group(2).strip()
            if level == 1:
                _flush()
                current_lines.clear()
                chapter = title
                section = ""
                continue
            if level == 2:
                _flush()
                current_lines.clear()
                section = title
                continue
            # Level 3/4 heading (e.g. Bảng 4.12 / Hình 4.28): keep inside parent body for context.
            current_lines.append(title)
            continue
        current_lines.append(raw_line)
    _flush()

    parents: list[ParentChunk] = []
    children: list[ChildChunk] = []
    child_counter = 0

    for sec_idx, (sec_chapter, sec_title, sec_lines) in enumerate(sections, start=1):
        prefix_parts = [part for part in (sec_chapter, sec_title) if part]
        prefix_parts.append(f"Trang {page}")
        heading_prefix = f"[{' > '.join(prefix_parts)}]"

        blocks = _split_into_atomic_blocks(sec_lines)
        if not blocks:
            continue

        parent_body = "\n\n".join(content for _, content in blocks).strip()
        has_table, has_figure, img_refs, table_ids = _extract_tags(parent_body)
        if default_page_image and default_page_image not in img_refs:
            img_refs.append(default_page_image)

        parent_id = f"{source}:p{page:03d}:s{sec_idx}"
        parents.append(
            ParentChunk(
                parent_id=parent_id,
                source=source,
                page=page,
                chapter=sec_chapter,
                section=sec_title,
                text=f"{heading_prefix}\n{parent_body}",
                has_table=has_table,
                has_figure=has_figure,
                image_refs=img_refs,
                table_ids=table_ids,
            )
        )

        # Pack text blocks up to child_max_tokens; emit tables & figures atomically.
        text_buf: list[str] = []
        text_tok = 0

        def _emit_child(content: str, kind: str) -> None:
            nonlocal child_counter
            child_counter += 1
            c_table, c_fig, c_imgs, _ = _extract_tags(content)
            if default_page_image and (c_table or c_fig) and default_page_image not in c_imgs:
                c_imgs.append(default_page_image)
            children.append(
                ChildChunk(
                    child_id=f"{parent_id}:c{child_counter}",
                    parent_id=parent_id,
                    source=source,
                    page=page,
                    heading_prefix=heading_prefix,
                    text=f"{heading_prefix}\n{content}",
                    chunk_kind=kind,
                    has_table=c_table or kind == "table",
                    has_figure=c_fig or kind == "figure",
                    image_refs=c_imgs,
                )
            )

        def _flush_text() -> None:
            nonlocal text_tok
            if not text_buf:
                return
            _emit_child("\n\n".join(text_buf), "text")
            text_buf.clear()
            text_tok = 0

        for kind, content in blocks:
            if kind in {"table", "figure", "formula"}:
                _flush_text()
                _emit_child(content, kind)
                continue

            pieces = _split_long_paragraph(content, child_max_tokens, child_overlap_tokens)
            for piece in pieces:
                tok = estimate_tokens(piece)
                if text_buf and text_tok + tok > child_max_tokens:
                    _flush_text()
                text_buf.append(piece)
                text_tok += tok
        _flush_text()

    return parents, children, chapter, section


def load_markdown_corpus(
    corpus_dir: str | Path,
    *,
    source_name: str = "Data-AI4I-Hackathon.pdf",
    page_images_dir: str | Path | None = None,
    child_max_tokens: int = 320,
    child_overlap_tokens: int = 50,
) -> tuple[list[ParentChunk], list[ChildChunk]]:
    """Load and chunk all page_*.md files sorted by page number."""
    folder = Path(corpus_dir)
    if not folder.is_dir():
        return [], []

    files = sorted(folder.glob("*.md"))
    all_parents: list[ParentChunk] = []
    all_children: list[ChildChunk] = []
    last_chapter = ""
    last_section = ""
    img_root = Path(page_images_dir) if page_images_dir else None

    for idx, md_path in enumerate(files, start=1):
        match = _PAGE_FILE_RE.search(md_path.stem)
        page_num = int(match.group(1)) if match else idx
        page_img = None
        if img_root is not None:
            candidate = img_root / f"page_{page_num:03d}.png"
            if candidate.is_file():
                page_img = candidate.name

        parents, children, last_chapter, last_section = parse_page_markdown(
            md_path.read_text(encoding="utf-8"),
            source=source_name,
            page=page_num,
            default_chapter=last_chapter,
            default_section=last_section,
            child_max_tokens=child_max_tokens,
            child_overlap_tokens=child_overlap_tokens,
            default_page_image=page_img,
        )
        all_parents.extend(parents)
        all_children.extend(children)

    return all_parents, all_children
