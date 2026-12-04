# LaTeX Templates

LaTeX templates for economics research and PhD student applications. Compiled PDF previews accompany the templates.

## Project structure

| Path | Description |
|------|-------------|
| `paper/` | Working paper, report, CV, proposal, cover letter, and appendix templates |
| `slides/` | Beamer presentation template |
| `Figures/` | Shared figure assets |
| `Tables/` | Shared LaTeX table fragments |
| `data/` | Example CSV data |
| `code/` | Scripts that generate example figures and tables |
| `Makefile` | Convenient repository-level build commands |

## Build

Compile all templates from the repository root:

```bash
make
```

Build one template at a time:

```bash
make working-paper
make cv
make proposal
make cover-letter
make appendix
make report
make beamer
```

Compiled PDFs remain alongside their source files (`paper/` or `slides/`).
LaTeX auxiliary files are ignored by Git and can be removed with:

```bash
make clean
```

## Report Template

The single-column report template in `paper/report-template.tex` includes an
executive summary, table of contents, report sections, a sample findings table,
a figure placeholder, references, and an optional appendix. Replace the
bracketed prompts with report-specific material and remove sections that do
not apply.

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

## Research Proposal

```bash
latexmk -pdf research-proposal-template.tex
```

- Research question, literature, research design, data/feasibility, expected contribution, and work plan.
- Replace the bracketed prompts with your text. Comments suggest how to adapt the design to empirical, theory, or structural projects.
- A clearly marked reference placeholder keeps the template self-contained. Replace it with a real source, or switch to BibTeX using the commented commands.

## Cover Letter

```bash
latexmk -pdf cover-letter-template.tex
```

- One-page application letter for summer schools, research visits, or research internships; not a journal submission letter.
- Replace the sender, recipient, date, opportunity, and bracketed prompts. Tailor the research fit and list only materials actually included.

## Online Appendix

```bash
latexmk -pdf online-appendix-template.tex
```

- Standalone title page and contents; sections A, B, ...; tables, figures, equations, and lemmas A1, A2, ...; pages A1, A2, ...
- One example each of a table, equation, lemma/proof, and figure. No external figure or bibliography files are required for the preview.
- The existing working-paper template also has an internal appendix. When adopting the standalone version, move the relevant material rather than keeping duplicate appendices.

### Optional cross-references to the main paper

Compile the main paper first to generate its `.aux` file. In the appendix preamble, uncomment:

```latex
\usepackage{xr-hyper}
\externaldocument[main-]{working-paper-template}
```

Keep these lines before `hyperref`. Adjust the filename/path for your paper, then use its label with the prefix, e.g. `\ref{main-s:introduction}`. Recompile the appendix after changes to the main paper. Keep the main PDF alongside the appendix PDF for external links to work.

To reference the appendix from the main paper, likewise load `xr-hyper` before `hyperref` and add `\externaldocument[app-]{online-appendix-template}`. For example, `Table~\ref{app-tab:variables}` refers to appendix Table A1. With two-way references, compile main, appendix, then main again; repeat if numbering changes. On Overleaf, the external `.aux` must also be available (upload it or configure a multi-document build).

## Cleanup

After compiling, auxiliary files can be removed from the repository root with:

```bash
make clean
```
