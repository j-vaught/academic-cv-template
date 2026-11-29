% Emit records for the academic CV template. With no SORT, \nocite{*} keeps file order.
ENTRY
  { author title year journal journaltitle booktitle volume number pages eid
    publisher note doi url cvgroup }
  {} {}

INTEGERS { i author.count j }
STRINGS { name authors value result venue details id web char }

FUNCTION {not} { { #0 } { #1 } if$ }
FUNCTION {or} { { pop$ #1 } 'skip$ if$ }

FUNCTION {format.authors}
{ "" 'authors :=
  #1 'i :=
  author num.names$ 'author.count :=
  { i author.count > not }
  { author i "{vv~}{ll}{, f{.}.}{, jj}" format.name$ 'name :=
    i #1 >
      { i author.count =
          { author.count #2 > { ", and " } { " and " } if$ }
          { ", " }
        if$
        authors swap$ * 'authors :=
      }
      'skip$
    if$
    authors "\CVBibName{" * name * "}{" *
      author i "{vv~}{ll}{, ff}{, jj}" format.name$ * "}" * 'authors :=
    i #1 + 'i :=
  }
  while$
  authors
}

FUNCTION {add.detail}
{ 'value :=
  details empty$ { value } { details ", " * value * } if$ 'details :=
}

% IDs are literal data. Protect characters with special meaning when LaTeX
% later reads the generated .bbl and uses the ID as both text and a link.
FUNCTION {escape.id}
{ 'value := "" 'result := #1 'j :=
  { j value text.length$ > not }
  { value j #1 substring$ 'char :=
    char "#" = char "%" = or char "&" = or char "_" = or
      { result "\" * char * }
      { result char * }
    if$ 'result :=
    j #1 + 'j :=
  }
  while$
  result
}

FUNCTION {doi.id}
{ doi 'id :=
  id #1 #16 substring$ "l" change.case$ "https://doi.org/" =
    { id #17 global.max$ substring$ 'id := } 'skip$ if$
  id #1 #15 substring$ "l" change.case$ "http://doi.org/" =
    { id #16 global.max$ substring$ 'id := } 'skip$ if$
  id #1 #19 substring$ "l" change.case$ "https://dx.doi.org/" =
    { id #20 global.max$ substring$ 'id := } 'skip$ if$
  id
}

FUNCTION {paper}
{ cvgroup empty$
    { type$ "unpublished" = { "manuscripts" } { "published" } if$ }
    { cvgroup }
  if$
  "\CVBibRecord{" swap$ * "}{" * cite$ * "}{" * write$
  author empty$
    { "Missing author in " cite$ * warning$ "" }
    { format.authors }
  if$
  year empty$ { add.period$ } { " (" * year * ")." * } if$ write$
  title empty$
    { "Missing title in " cite$ * warning$ }
    { " " title * add.period$ write$ }
  if$
  journal empty$
    { journaltitle empty$ { booktitle empty$ { "" } { booktitle } if$ } { journaltitle } if$ }
    { journal }
  if$ 'venue :=
  "" 'details :=
  venue empty$ 'skip$ { "\textit{" venue * "}" * add.detail } if$
  volume empty$ 'skip$ { "vol. " volume * add.detail } if$
  number empty$ 'skip$ { "no. " number * add.detail } if$
  pages empty$ 'skip$ { "pp. " pages * add.detail } if$
  eid empty$ 'skip$ { "paper " eid * add.detail } if$
  details empty$ 'skip$ { " " details * add.period$ write$ } if$
  publisher empty$ 'skip$ { " " publisher * add.period$ write$ } if$
  note empty$ 'skip$ { " " note * add.period$ write$ } if$
  "" 'web :=
  doi empty$ 'skip$
    { doi.id 'id :=
      "https://doi.org/" id * 'web :=
      " \href{" web escape.id * "}{DOI: " * id escape.id * "}." * write$
    }
  if$
  url empty$ { skip$ } { url web = 'skip$ { " \href{" url escape.id * "}{URL}." * write$ } if$ } if$
  "}" write$ newline$
}

% BibTeX uses these declarations to recognize types while reading the database.
FUNCTION {article} {}
FUNCTION {book} {}
FUNCTION {booklet} {}
FUNCTION {conference} {}
FUNCTION {inbook} {}
FUNCTION {incollection} {}
FUNCTION {inproceedings} {}
FUNCTION {manual} {}
FUNCTION {mastersthesis} {}
FUNCTION {misc} {}
FUNCTION {phdthesis} {}
FUNCTION {proceedings} {}
FUNCTION {techreport} {}
FUNCTION {unpublished} {}

READ
ITERATE {paper}
