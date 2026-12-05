"""Render canonical text with annotations; never reconstruct words in HTML."""

import html
import re
from languages import ui_label


def chapter_notes_navigation(chapter, notes, book):
    """Offer navigation only when the linker used a chapter-level fallback."""
    if book.get("endnote_reference_mode") != "chapter":
        return ""
    source = chapter["chapter"]
    fallback = f"chapter-{source:02}.xhtml#chapter-start"
    # Exact backlink targets distinguish missing markers from linked citations;
    # configured note sections alone do not establish a need for a shortcut.
    if not any(
        b.get("source_chapter") == source and fallback in b.get("backlinks", [])
        for b in notes
    ):
        return ""
    return (
        f'<p class="noindent"><a href="chapter-{book["endnote_chapter"]:02}.xhtml'
        f'#endnote-{source}-1">{ui_label(book, "chapter_notes")}</a></p>'
    )


def block_html(block, book, seen, page_links, name, index_refs=None):
    marks = []
    pages = []
    for mark in block["page_breaks"]:
        n = mark["page"]
        if n in seen:
            continue
        seen.add(n)
        pages.append(n)
        label = book.get("page_labels", {}).get(
            str(n), str(n + book.get("printed_page_offset", 0))
        )
        page_links.append((name + "#page-" + str(n), label))
        anchor = f'<span epub:type="pagebreak" role="doc-pagebreak" id="page-{n}" aria-label="{label}"/>'
        marks.append((mark["offset"], anchor))
    if block["kind"] == "figure":
        figure_class = {
            "float-left": "figure-float-left",
            "float-right": "figure-float-right",
        }.get(block.get("flow"), "")
        classes = " ".join(
            value
            for value in (figure_class, "narrow" if block.get("narrow") else "")
            if value
        )
        class_attr = f' class="{classes}"' if classes else ""
        figure_id = (
            ' id="' + html.escape(block["figure_id"], quote=True) + '"'
            if block.get("figure_id")
            else ""
        )
        figure_width = (
            f' style="width:{block["display_width"]}%"'
            if figure_class and block.get("display_width")
            else ""
        )
        image_width = (
            ' style="width:100%"'
            if figure_class
            else (
                ' style="width:' + str(block["display_width"]) + '%"'
                if block.get("display_width") and not block.get("narrow")
                else ""
            )
        )
        return (
            "".join(anchor for _, anchor in marks)
            + "<figure"
            + figure_id
            + class_attr
            + figure_width
            + ">"
            + '<img src="'
            + html.escape(block["image"], quote=True)
            + '"'
            + image_width
            + ' alt="'
            + html.escape(block["alt"], quote=True)
            + '"/></figure>'
        )
    text = block["text"]
    pieces = []
    last = 0

    def escaped(value, start=0):
        end = start + len(value)
        cuts = sorted(
            {start, end}
            | {
                max(start, min(end, style[edge]))
                for style in block.get("inline", [])
                for edge in ["start", "end"]
            }
        )
        rendered = []
        for lo, hi in zip(cuts, cuts[1:]):
            piece = html.escape(value[lo - start : hi - start])
            tags = []
            for style in block.get("inline", []):
                if style["start"] <= lo and style["end"] >= hi:
                    tags.extend(style["tags"])
            for tag in reversed(list(dict.fromkeys(tags))):
                piece = f"<{tag}>" + piece + f"</{tag}>"
            for style in block.get("inline", []):
                if style.get("href") and style["start"] <= lo and style["end"] >= hi:
                    anchor = (
                        ' id="' + html.escape(style["anchor"], quote=True) + '"'
                        if style.get("anchor") and lo == style["start"]
                        else ""
                    )
                    piece = (
                        (
                            '<a epub:type="noteref" role="doc-noteref"'
                            if style.get("noteref", True)
                            else '<a class="figure-list-link"'
                        )
                        + anchor
                        + ' href="'
                        + html.escape(style["href"], quote=True)
                        + '">'
                        + piece
                        + "</a>"
                    )
            rendered.append(piece)
        value = "".join(rendered)
        opening = block.get("small_caps")
        if start == 0 and opening and value.startswith(html.escape(opening)):
            prefix = html.escape(opening)
            value = (
                '<span class="smallcaps">' + prefix + "</span>" + value[len(prefix) :]
            )
        if index_refs:

            def link(match):
                label = match.group()
                first = match.group(1)
                note = match.group(2)
                ref = (
                    book.get("_index_note_refs", {}).get(first + ":" + note)
                    if note
                    else None
                )
                ref = ref or index_refs.get(first)
                return f'<a href="{ref}">{label}</a>' if ref else label

            value = re.sub(
                r"(?<!\w)(\d+)(?:[–-]\d+)?(?:n{1,2}(\d+)(?:[–-]\d+)?)?(?:ff)?",
                link,
                value,
            )
            if book.get("page_labels"):
                value = re.sub(
                    r"(?<!\w)(?:ix|x)(?!\w)",
                    lambda m: (
                        f'<a href="{index_refs[m.group()]}">{m.group()}</a>'
                        if m.group() in index_refs
                        else m.group()
                    ),
                    value,
                )
        return value

    marks.extend((offset, "<br/>") for offset in block.get("_line_breaks", []))
    for offset, anchor in sorted(marks):
        pieces.extend([escaped(text[last:offset], last), anchor])
        last = offset
    pieces.append(escaped(text[last:], last))
    content = "".join(pieces)
    # Note references are attached to the complete paragraph, never between word fragments.
    targets = book.get("_note_targets", {})
    for n in pages:
        if n in targets:
            label = book.get("page_labels", {}).get(
                str(n), str(n + book.get("printed_page_offset", 0))
            )
            note_label = book.get("_note_labels", {}).get(targets[n]) or ui_label(
                book, "note_ref"
            )
            content += f' <a class="note-link" epub:type="noteref" role="doc-noteref" href="#note-{targets[n]}" aria-label="{ui_label(book, "notes_page")}{html.escape(label, quote=True)}"><sup>{html.escape(note_label)}</sup></a>'
    if block.get("endnote"):
        backlinks = " ".join(
            '<a role="doc-backlink" href="'
            + html.escape(ref, quote=True)
            + '">Return to text</a>'
            for ref in block.get("backlinks", [])
        )
        return (
            '<aside epub:type="endnote" id="'
            + html.escape(block["id"], quote=True)
            + '"><p class="reference">'
            + content
            + '</p><p class="note-backlinks">'
            + backlinks
            + "</p></aside>"
        )
    if block["kind"] == "verse":
        lines = content.split("\n")
        sources = block.get("sources", [])
        if len(sources) == len(lines) and sources:
            margin = min(s["bbox"][0] for s in sources)
            lines = [
                '<span style="padding-left:'
                + str(round(min(5, max(0, (s["bbox"][0] - margin) * 30)), 1))
                + 'em">'
                + line
                + "</span>"
                for line, s in zip(lines, sources)
            ]
        scale = block.get("quote_font_scale", book.get("quote_font_scale"))
        size = f' style="font-size:{round(100 * scale)}%"' if scale else ""
        return '<div class="verse"' + size + "><p>" + "<br/>".join(lines) + "</p></div>"
    if block["kind"] == "attribution":
        return '<p class="attribution">' + content + "</p>"
    if block["kind"] == "quote":
        indent = (
            ' class="noindent"'
            if block.get("first_line_indent", book.get("quote_first_line_indent"))
            is False
            else ""
        )
        scale = block.get("quote_font_scale", book.get("quote_font_scale"))
        size = f' style="font-size:{round(100 * scale)}%"' if scale else ""
        return (
            "<blockquote" + size + "><p" + indent + ">" + content + "</p></blockquote>"
        )
    if block["kind"] == "caption":
        return '<p class="caption">' + content + "</p>"
    if block["kind"] == "source-gap":
        return (
            '<p class="noindent" style="font-size:.85em;font-style:italic">'
            + content
            + "</p>"
        )
    if block["kind"] == "list-item":
        return '<p class="source-list-item">' + content + "</p>"
    if block["kind"] == "heading":
        anchor = (
            ' id="' + html.escape(block["heading_id"], quote=True) + '"'
            if block.get("heading_id")
            else ""
        )
        css = (
            ' class="section-number"'
            if any(line.get("section_number") for line in block.get("lines", []))
            else ""
        )
        return "<h2" + css + anchor + ">" + content + "</h2>"
    css = ' class="reference"' if book.get("_hanging") else ""
    if not css and book.get("source_prose_indents") and block.get("continuation"):
        # Reconstruction measures whether the first source line is indented;
        # a heading or added notes link must not introduce a new leading indent.
        css = ' class="noindent"'
    if block.get("index_indent_em") is not None:
        css += f' style="margin-left:{1.25 + block["index_indent_em"]}em"'
    return f"<p{css}>{content}</p>"


def notes_html(notes, book, seen=None, page_links=None, name=""):
    if not notes:
        return ""
    seen = set() if seen is None else seen
    page_links = [] if page_links is None else page_links
    body = [
        '<section class="notes" epub:type="endnotes" role="doc-endnotes"><h2>'
        + ui_label(book, "notes")
        + "</h2>"
    ]
    for note in notes:
        root = note["root_page"]
        pages = sorted({s["page"] for s in note["sources"]})
        offset = book.get("printed_page_offset", 0)
        label = ui_label(book, "page") + str(
            book.get("page_labels", {}).get(str(root), root + offset)
        )
        if len(pages) > 1:
            label += "–" + str(
                book.get("page_labels", {}).get(str(pages[-1]), pages[-1] + offset)
            )
        # A source page group can contain a numbered list. Preserve canonical
        # words and styles while separating only source-bound consecutive entries.
        entries = []
        margins = {}
        if book.get("separate_undotted_notes"):
            for source in note["sources"]:
                if source.get("bbox"):
                    margins.setdefault(source["page"], []).append(source["bbox"][0])
            margins = {
                page: sorted(values)[len(values) // 5]
                for page, values in margins.items()
                if len(values) >= 4
            }
        for source in note["sources"]:
            start = source.get("start")
            if start is None:
                continue
            marker = re.match(r"(\d{1,3})\.\s", note["text"][start:])
            if not marker and source.get("bbox") and source["page"] in margins:
                # Raised note labels often lose their typography in OCR. An
                # indented source row and a consecutive peer are both needed;
                # a volume/page number at the continuation margin is not a label.
                if source["bbox"][0] - margins[source["page"]] >= 0.02:
                    marker = re.match(r"(\d{1,3})\s", note["text"][start:])
            if marker:
                entries.append((int(marker[1]), start))
        breaks = [
            current[1]
            for previous, current in zip(entries, entries[1:])
            if current[0] == previous[0] + 1
        ]
        body.append(
            f'<aside epub:type="endnote" id="{note["id"]}"'
            + f' aria-label="{html.escape(label, quote=True)}"><h2>{html.escape(label)}</h2>'
            + block_html(
                {
                    **note,
                    "kind": "text",
                    "page_breaks": note.get("page_breaks", []),
                    "_line_breaks": breaks,
                },
                book,
                seen,
                page_links,
                name,
            )
            + '<p><a href="'
            + html.escape(note.get("backlink", f"#page-{root}"), quote=True)
            + '" role="doc-backlink">'
            + ui_label(book, "return")
            + "</a></p></aside>"
        )
    return "".join(body) + "</section>"
