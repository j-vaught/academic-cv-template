# Academic CV Template

A US Letter LaTeX CV with a centered name, a ruled header, and separate columns for office address and contact information. Subsequent pages carry the name and page count. The two-page John Doe example includes 16 sections with fictional entries.

[Preview the letter-size CV](letter.pdf) · [Download the latest release](https://github.com/j-vaught/academic-cv-template/releases/latest)

## Make it yours

Choose **Use this template** on GitHub or download the source archive from a release. Edit [main.tex](main.tex) to replace John Doe’s name, office address, and contact details. Each entry is a single LaTeX command. Copy an entry to add another, move its full command to reorder it, or remove an entire `cvsection` you do not need. The file [references.bib](references.bib) holds the publications and manuscripts.

```tex
\cvposition[advisor=Dr. Mira Ellis]
  {2023-09}{present}{Graduate Research Assistant}
  {Building Energy Laboratory}{Example University}{
    \item Measure heat loss from a thermal storage tank.
  }
```

Enter dates as a year, `YYYY-MM`, or an academic term such as `Fall 2024`. Enter `present` for a current role. The template abbreviates months and prints `Pres.` automatically. A section that fits on a page stays together. Longer sections can break between entries.

## Papers

Add `@article`, `@inproceedings`, or other published records to the bibliography. Use `@unpublished` for manuscripts. List authors as `Family, Given` and separate them with `and`. The template prints initials and highlights the name set with `\cvname`. Papers appear in bibliography-file order within their sections. To choose a subset or a different order, pass the keys to the section command, for example `\cvpapers[Doe2025HeatLoss]{published}`.

## Build

Install a TeX distribution with LuaLaTeX, BibTeX, `latexmk`, and TeX Gyre Termes. Keep the three bundled font files beside `main.tex`. From the repository root, run

```sh
make
```

The output is `letter.pdf`. In an editor, choose `main.tex` as the root and build with `latexmk`. The included `.latexmkrc` selects LuaLaTeX. LuaLaTeX uses the same three font faces as the letter design, with TeX Gyre Termes for missing glyphs. The `cv.tex` file remains available as an entry point for existing checkouts.

## Design reference

The header and two-column layout follow Sample CV #1 in the MIT Career Handbook. The example entries are fictional. Original notices are retained in the bundled font files. [MIT Career Advising & Professional Development sample CVs](https://capd.mit.edu/wp-content/uploads/sites/123/2021/07/Sample-CVs-from-MIT-Career-Handbook.pdf).
