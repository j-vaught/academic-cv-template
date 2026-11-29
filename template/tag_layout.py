# /// script
# requires-python = ">=3.10"
# dependencies = ["pypdf==6.9.2"]
# ///
"""Apply LuaLaTeX's reading order to the same source's original print geometry.

Tag boundaries can round the position of the next glyph in a line. Keep the print
build's text matrices and kerning, and insert the tagged build's marked-content
boundaries inside those runs. The structure tree and links belong to the tagged
build. No page is rasterized and each visible glyph is drawn once.
"""

import argparse
from itertools import repeat
from pathlib import Path

from pypdf import PdfReader, PdfWriter
from pypdf._cmap import get_encoding
from pypdf.generic import (
    ArrayObject,
    ByteStringObject,
    ContentStream,
    NameObject,
    NumberObject,
    PdfObject,
)

ARTIFACT = ((NameObject("/Artifact"),), b"BMC")
# The CV contains horizontal CID text and filled rectangles for its rules.
PRINT_OPERATORS = set(b"BT ET G Q RG TJ Tf Tm cm f g q re rg".split())


def text_array(items):
    """Yield two-byte glyph codes and numeric spacing adjustments in order."""
    for item in items:
        if isinstance(item, (int, float)):
            yield item
            continue
        data = item.original_bytes
        if len(data) % 2:
            raise ValueError("Expected two-byte CID text")
        for offset in range(0, len(data), 2):
            yield data[offset : offset + 2]


class Font:
    def __init__(self, resource):
        face = resource.get_object()
        if face.get("/Encoding") != "/Identity-H":
            raise ValueError("The CV uses horizontal Identity-H fonts")
        self.family = str(face["/BaseFont"]).split("+")[-1]
        self.unicode = get_encoding(face)[1]
        descendant = face["/DescendantFonts"][0].get_object()
        self.default_width = descendant.get("/DW", NumberObject(1000))
        self.widths = {}
        entries = iter(descendant.get("/W", []))
        for first in entries:
            widths = next(entries)
            if not isinstance(widths, ArrayObject):
                widths = repeat(next(entries), int(widths - first + 1))
            self.widths.update(enumerate(widths, int(first)))

    def metrics(self, glyph):
        cid = int.from_bytes(glyph, "big")
        return self.unicode[chr(cid)], self.widths.get(cid, self.default_width)


def tagged_glyphs(page, reader):
    """Read each tagged glyph with its font, size, and marked-content block."""
    marks = []
    declared = set()
    used = set()
    face = None
    for args, op in ContentStream(page.get_contents(), reader).operations:
        if op == b"Tf":
            face = tuple(args)
        elif op in (b"BMC", b"BDC"):
            mark = (tuple(args), op)
            if mark != ARTIFACT:
                if (
                    op != b"BDC"
                    or "/MCID" not in args[1]
                    or args[1]["/MCID"] in declared
                ):
                    raise ValueError("Expected a unique tagged text block")
                declared.add(args[1]["/MCID"])
            marks.append(mark)
        elif op == b"EMC":
            marks.pop()
        elif op == b"TJ":
            if face is None or not marks:
                raise ValueError("Missing font or tag on visible text")
            mark = marks[-1]
            if mark != ARTIFACT:
                used.add(mark[0][1]["/MCID"])
            for glyph in text_array(args[0]):
                if isinstance(glyph, bytes):
                    yield face, glyph, mark
        elif op not in PRINT_OPERATORS | {b"gs"}:
            raise ValueError(f"Unsupported tagged page operation {op!r}")
    if marks or declared != used:
        raise ValueError("Unbalanced or empty text tags")


class MarkedPage:
    """Buffer text between tag boundaries so the current text matrix is retained."""

    def __init__(self):
        self.operations: list[tuple[list[PdfObject], bytes]] = [
            (list(ARTIFACT[0]), ARTIFACT[1])
        ]
        self.mark = ARTIFACT
        self.text = ArrayObject()

    def emit(self, operands, operator):
        if self.text:
            self.operations.append(([self.text], b"TJ"))
            self.text = ArrayObject()
        self.operations.append((operands, operator))

    def select(self, mark):
        if self.mark != mark:
            self.emit([], b"EMC")
            self.emit(list(mark[0]), mark[1])
            self.mark = mark

    def space(self, face, space_face, code, width):
        # Preserve the reader's literal space. The print kerning already supplies
        # the gap, so cancel the advance of the added (blank) glyph.
        if face != space_face:
            self.emit(list(space_face), b"Tf")
        self.text.extend([ByteStringObject(code), width])
        if face != space_face:
            self.emit(list(face), b"Tf")


def combine_page(printed, tagged, reader, writer):
    if printed.mediabox != tagged.mediabox or printed.rotation or tagged.rotation:
        raise ValueError("Expected matching, unrotated pages")
    print_fonts, tag_fonts = (
        {name: Font(face) for name, face in page["/Resources"]["/Font"].items()}
        for page in (printed, tagged)
    )
    # LuaTeX assigns resource names as fonts are encountered. Tagging can
    # change that order, so match distinct font families instead of /F numbers.
    tag_names = {}
    for name, font in tag_fonts.items():
        if font.family in tag_names:
            raise ValueError("Ambiguous font family in tagged build")
        tag_names[font.family] = name
    if len({font.family for font in print_fonts.values()}) != len(print_fonts):
        raise ValueError("Ambiguous font family in print build")
    if {font.family for font in print_fonts.values()} != set(tag_names):
        raise ValueError("Font families differ between builds")
    names = {name: tag_names[font.family] for name, font in print_fonts.items()}

    glyphs = iter(tagged_glyphs(tagged, writer))
    marked = next(glyphs, None)
    page = MarkedPage()
    face = None
    for args, op in ContentStream(printed.get_contents(), reader).operations:
        if op not in PRINT_OPERATORS:
            raise ValueError(f"Unsupported print page operation {op!r}")
        if op != b"TJ":
            if op == b"Tf":
                face = tuple(args)
                args = [names[face[0]], face[1]]
            if op == b"f":
                page.select(ARTIFACT)
            page.emit(args, op)
            continue

        if face is None:
            raise ValueError("Missing font in print build")
        for item in text_array(args[0]):
            if not isinstance(item, bytes):
                page.text.append(item)
                continue
            while marked is not None:
                tag_face, code, mark = marked
                page.select(mark)
                character, width = tag_fonts[tag_face[0]].metrics(code)
                marked = next(glyphs, None)
                if (
                    tag_face[0] == names[face[0]]
                    and tag_face[1] == face[1]
                    and print_fonts[face[0]].metrics(item) == (character, width)
                ):
                    page.text.append(ByteStringObject(code))
                    break
                if character != " ":
                    raise ValueError("The printed text differs between builds")
                page.space((names[face[0]], face[1]), tag_face, code, width)
            else:
                raise ValueError("Extra text in the print build")
    if marked is not None:
        raise ValueError("Extra text in the tagged build")
    page.emit([], b"EMC")
    contents = ContentStream(None, writer)
    contents.operations = page.operations
    tagged.replace_contents(contents)
    tagged.compress_content_streams()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("print_pdf", "tagged_pdf", "output_pdf"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    printed = PdfReader(args.print_pdf)
    reader = PdfReader(args.tagged_pdf)
    tagged = PdfWriter(clone_from=reader)
    tagged.pdf_header = reader.pdf_header
    if len(printed.pages) != len(tagged.pages):
        raise ValueError("Page counts differ between builds")
    for number, (source, target) in enumerate(zip(printed.pages, tagged.pages), 1):
        try:
            combine_page(source, target, printed, tagged)
        except ValueError as error:
            raise ValueError(f"Page {number}: {error}") from error
    tagged.write(args.output_pdf)


if __name__ == "__main__":
    main()
