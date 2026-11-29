# Academic CV Template

An editable US Letter CV with a centered name, ruled header, and section names in the left margin. Each starter uses the same typefaces and layout package.

## Choose a starting point

| For a reader evaluating | Start with | From the repository root | Output |
| --- | --- | --- | --- |
| Education, research experience, and teaching | [Graduate CV](main.tex) and [papers](references.bib) | `make` | [letter.pdf](letter.pdf) |
| Appointments, publications, funding, and supervision | [Faculty CV](examples/faculty.tex) and [papers](examples/faculty.bib) | `make faculty` | [faculty.pdf](faculty.pdf) |
| Work history, projects, and technical skills | [Engineering résumé](examples/industry.tex) | `make industry` | [industry.pdf](industry.pdf) |


## Make your first edit

Download the source for the branch you want to use. Open the starter in the table, change the name in `\cvname`, and replace the contact details immediately after `\begin{document}`. Copy one education or experience entry and replace its fields. Delete any `cvsection` blocks you do not need. Run the corresponding build command from the folder containing the Makefile.

For a two-line entry, enter the organization, location, role, and dates in reading order. The organization is bold. The role sits below it, and both right-hand fields align at the page margin. Leave the location empty with `{}` if you do not need it.

```tex
\cventry{Example Energy}{Columbia, SC}
  {Engineering Intern}{May – August 2025}
```

For appointments with descriptions, enter each contribution as an `\item`. Dates accept a year, a month such as `2023-09`, an academic term such as `Fall 2024`, or `present` for an ongoing position.

```tex
\cvposition[advisor=Dr. Mira Ellis]
  {2023-09}{present}{Graduate Research Assistant}
  {Building Energy Laboratory}{Example University}{
    \item Measured heat loss from a thermal storage tank.
  }
```

For a single-line record, put the description and date in a dated row. This works for courses, committee roles, honors, and qualifications.

```tex
\cvdated{Undergraduate Curriculum Committee, member}{\cvdates{2024}{present}}
```

## Adapting the layout

Use `cvsection` for a short section you want to keep together. Use `cvsection*` for a list that should begin in the space available and continue onto later pages. Within either section, `\cvsubheading{Doctoral supervision}` starts a named group. The [faculty starter](examples/faculty.tex) illustrates grouped publications and supervision.

For a résumé, place `\cvcompactlayout` before `\begin{document}` to use 10.5-point body text, a narrower section-label column, and tighter spacing between entries. Use `\cvcontactline{...}` below the name for a centered line of contact information. To change just the space reserved for section headings, set `\cvsectionwidth{68bp}` in the preamble. The width includes the gap before the entry text. Its default is 84bp in compact layout and 106.95bp in regular layout. Long headings can wrap to a second line.

## Publications

If your existing CV already has formatted citations, put each one in its own `\cvtext{...}` inside a `cvsection*`. This preserves the author order and annotations while you migrate. Use BibTeX when you want the template to format bibliographic fields for you.

For manual numbered citations, use one `\item` per paper and wrap the journal name in `\emph{...}`. Wrapped lines align with the author text. The optional argument reserves space for the widest number (the default is `99`). To keep an existing number, use an explicit label such as `\item[{[65]}]`.

```tex
\begin{cvpublist}[9]
  \item A. Example, “Measuring heat loss,” \emph{Example Energy Journal}, 2025.
\end{cvpublist}
```

Enter each paper once in the starter's bibliography. Authors use `Family, Given` with `and` between authors. The template abbreviates given names and highlights the author set with `\cvname`. By default, `\cvpapers{manuscripts}` prints unpublished records and `\cvpapers{published}` prints the other records. Each list follows the order in the bibliography file. Switch to `\cvpapersnumbered{published}` to number a list automatically. It accepts the same optional list of keys as `\cvpapers`. For an `@article`, put the venue in the `journal` field and the bibliography style italicizes it.

To put a record in a different list, add a field such as `cvgroup = {journals}` or `cvgroup = {preprints}` and print that list with `\cvpapers{journals}` or `\cvpapers{preprints}`. For a selection or a different order, pass the keys, as in `\cvpapers[Doe2025HeatLoss]{published}`. A document with its own bibliography can set `\cvbibliographyfile{examples/faculty}` in the preamble. For a document without papers, use `\cvnobibliography`.

## Build requirements

Install a TeX distribution with LuaLaTeX, BibTeX, `latexmk`, and TeX Gyre Termes, plus `make` and `uv`. Keep the [fonts](fonts/) and [template](template/) folders beside the Makefile. The build produces a tagged PDF. To check a finished file, run `verapdf --flavour ua2 letter.pdf`, substituting the filename of the starter you built.
