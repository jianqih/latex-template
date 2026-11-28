# LaTeX Templates

A collection of LaTeX templates for economics research, including a working paper (article) template, an academic CV template, and a Beamer slides template.

## Contents

| File | Description |
|------|-------------|
| `working-paper-template.tex` | Working paper / article template with full preamble, custom commands, and a model paper skeleton |
| `cv-template.tex` | Academic CV template (one-column, Palatino, FontAwesome icons) |
| `slides_template.tex` | Beamer (16:9) presentation template |
| `refs.bib` | Bibliography database used by both templates |

## Working Paper Template

Compile with:

```bash
pdflatex working-paper-template
bibtex working-paper-template
pdflatex working-paper-template
pdflatex working-paper-template
```

Or with `latexmk`:

```bash
latexmk -pdf working-paper-template
```

### Features

- **Layout**: 12pt article, Palatino font (`mathpazo`), 2.75cm margins, 1.15 line spacing.
- **Hyperref styling**: colored links and captions (custom `HEC` color).
- **Figures / Tables**: loads files from `../../Figures/` and `../../Tables/` via `\graphicspath` and `\includetables{...}` — adjust these paths to your project layout.
- **Math commands**: pre-defined operators and macros (`\argmax`, `\diag`, `\partialof`, `\resizeeq`, theorem environments, etc.).
- **Tables**: `booktabs`, `threeparttable`, `tabularx`, and a centered-column type `C{width}`.
- **Algorithms**: `algorithm2e` with ruled/vlined style.
- **Appendix**: table of contents depth is reset so main-text sections don't repeat in the appendix TOC.

### Where to fill in your own info

The template ships anonymized. Search for these placeholders and replace them:

- `\title{...}` — paper title and the acknowledgment in `\thanks{...}`
- `\author{Author Name}` — your name
- `\footnotetext[1]{Affiliation. E-mail: ...}` — your affiliation and email

## CV Template

Compile the same way:

```bash
pdflatex cv-template
```

- One-column letter-size layout, Palatino fonts (`newpxtext`/`newpxmath`), FontAwesome icons.
- Custom helpers: `\datedentry{title}{date}` (bold title + right-aligned italic date), `\datedline{...}{...}`, `\entrygap` for extra spacing between paper entries, and the `cvbody` environment for indented sections.
- Section titles use `titlesec` with a rule underneath.
- Sections included: Education, Research Fields, Working Papers, Work in Progress, Conference Presentations, Research Experience, Teaching Experience, Awards and Fellowships, Technical Skills, References.

### Where to fill in your own info

Search for these placeholders and replace them:

- Header: `Your Name`, `email@example.com`, `yourwebsite.example.com`
- `University Name`, `Referee One/Two`, `Academic Title`, and all `Paper Title` entries
- `YYYY` dates, research fields, award/fellowship names, and skills

Each section uses minimal placeholder examples; remove sections you do not need.

## Slides Template

Compile the same way:

```bash
latexmk -pdf slides_template
```

- 16:9 aspect ratio, Palatino-based theme, `tcolorbox` and TikZ support.
- Uses `appendixnumberbeamer` so appendix slides don't count toward the slide numbering.

## Cleanup

After compiling, auxiliary files can be removed with:

```bash
latexmk -c
```
