# MIT-Style Academic CV — Sample No. 1

This independent XeLaTeX template recreates Claudio V. Di Leo’s layout from Sample CV #1 in the MIT Career Handbook. The default is US Letter (8.5 × 11 inches) with approximately 11.9 pt body text. Preview the five-page [Letter version](letter.pdf) or the four-page [Legal version](legal.pdf).

## Compile

Requires a LaTeX installation with XeLaTeX, fontspec, geometry, eso-pic, graphicx, and xcolor. No Python or separate font installation is needed.

1. Unzip this folder. Keep its source and font files together.
2. Open a terminal in this folder and run:

```sh
xelatex cv.tex
```

The result is `cv.pdf`. In a LaTeX editor, open `cv.tex` and select XeLaTeX as the compiler.

## Edit

Edit the readable text in `cv.tex`. Keep the numeric IDs in each `\CVLine` command. The home-address block stays right-aligned.

This is a fixed-layout reproduction. Lines do not automatically wrap or move following sections. Keep replacements close to the original length. To add lines or change section spacing, adjust the coordinates in `layout.tex`, including the Letter page positions at the end.

## Paper size

Change the first setting in `cv.tex`:

```tex
\providecommand{\CVPaper}{letterpaper} % or legalpaper
```

Letter uses five pages with slightly tighter line spacing. Legal uses four pages at the matched MIT scale. Both retain the same text width, side margins, and font size.

## Files

- `cv.tex`: edit your text here; this is the main document.
- `mitcv.sty`: rendering and paper-size settings.
- `layout.tex`: detailed matching data and Letter page positions.
- `ClaudioSourceTimes-*.otf`: the three required font subsets; keep them beside `cv.tex`. They may not contain every character needed for other languages.
- `letter.pdf`, `legal.pdf`: compiled examples.

## Source

The reconstruction right-aligns the home-address heading and retains the original notices in the embedded font subsets. [Sample CV #1, MIT Career Advising & Professional Development](https://capd.mit.edu/wp-content/uploads/sites/123/2021/07/Sample-CVs-from-MIT-Career-Handbook.pdf).
