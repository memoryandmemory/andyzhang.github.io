# Personal site: essays + course notes

Two kinds of writing, one site:

| Folder | What | Written in | Published as |
|---|---|---|---|
| `essays/` | Colah-style essays: one idea, explained with pictures | Quarto Markdown + LaTeX math | Web pages |
| `notes/` | Napkin-style course notes | LaTeX (`coursenotes.sty`) | PDFs linked from the home page |

The home page (`index.qmd`) is a hand-written table of contents grouped by
topic, like colah.github.io, not an automatic feed.

## One-time setup

1. Install [Quarto](https://quarto.org/docs/get-started/), Git, Python 3, and
   a TeX distribution that includes `latexmk` (MacTeX on a Mac, MiKTeX or
   TeX Live on Windows). The sample figure script also needs `matplotlib`.
2. Create a **public** GitHub repository named `YOURNAME.github.io`.
   (On the free plan, GitHub Pages only works from public repositories.)
3. Replace `YOURNAME` in `_quarto.yml` and `_variables.yml`, and edit
   `index.qmd` and `about.qmd`.
4. Commit everything and push to `main`.
5. Run `quarto preview` in this folder. It compiles the notes to PDF, builds
   the site and opens it in your browser; pages reload when you save.
6. Publish with `quarto publish gh-pages`. The first time, also open the
   repository's **Settings → Pages** and set the source to the `gh-pages`
   branch (root). The site appears at `https://YOURNAME.github.io`.

After that, publishing is always just `quarto publish gh-pages`.

## Course notes (`notes/`)

**Start a course:** copy `notes/_template/` to `notes/<course>/`
(for example `notes/probability/`) and edit `main.tex`. Then add a line to
`index.qmd`:

```markdown
- **Probability** (Fall 2026). [PDF](notes/pdf/probability.pdf) · [LaTeX source]({{< var repo >}}/notes/probability/main.tex)
```

Every `quarto preview` / `quarto render` / `quarto publish` runs
`scripts/build_notes.py`, which compiles each `notes/<course>/main.tex` to
`notes/pdf/<course>.pdf`. Folders starting with `_` are skipped. A note that
fails to compile is reported but doesn't stop the site build.

**While writing**, compile continuously from the course folder:

```
cd notes/probability
latexmk -pdf -pvc -outdir=build main.tex
```

Any editor works (VS Code with LaTeX Workshop, TeXShop, etc.).
On Overleaf, upload `coursenotes.sty` next to `main.tex` and change the
second line to `\usepackage{coursenotes}`.

**Environments** in `coursenotes.sty` (see `notes/style-demo/` for all of them):

| Environment | Looks like |
|---|---|
| `definition` | Blue box |
| `theorem`, `proposition`, `lemma`, `corollary` | Red box |
| `question` | Green bar: a check the reader should do before moving on |
| `abuse` | Orange bar: "Abuse of Notation" |
| `example`, `remark`, `exercise` | Bold heading, no box |
| `problem` | End-of-section problems numbered 2A, 2B, ...; rate with `[\chili\chili]` |

Cross-reference with `\cref{thm:markov}` ("Theorem 2.1"). Common macros
(`\RR`, `\E`, `\PP`, `\abs{}`, `\norm{}`, `\Var`, ...) are at the bottom of
the style file.

**What to post.** Notes in your own words are fine; check each course's
syllabus first. Don't post solutions to assigned homework, and don't post
your instructor's slides, handouts or exams, or long passages copied from
the textbook. Say which book or lectures the notes follow.

## Essays (`essays/`)

**Start an essay:** copy `essays/loomis-whitney/` to `essays/<slug>/` and
edit `index.qmd`. Link it from the home page **by its `.qmd` path**:

```markdown
- [Title](essays/<slug>/index.qmd)
```

**Drafts:** keep `draft: true` in the front matter until the essay is done.
Drafts show up normally in `quarto preview`. When you publish, a draft is
left out and its home-page entry becomes plain, unlinked text (delete the
line if you don't want even the title showing). Remember the repository is
public, so draft source is visible on GitHub.

**Math:** write LaTeX between `$...$` or `$$...$$`. Put
`{{< include /_macros.qmd >}}` right after the front matter to get the same
macros as the notes. Number an equation with `{#eq-name}` after the closing
`$$`, and refer to it with `@eq-name`. Don't wrap text containing `@eq-...`
in square brackets: Pandoc reads `[... @eq-lw]` as a citation.

**Footnotes:** `text[^1]` with `[^1]: the note` below. With
`reference-location: margin` in the front matter they appear as sidenotes.

## Figures

Keep each figure next to the essay that uses it, together with whatever made it.

- **Plots and 3D pictures:** a Python script that saves an SVG, like
  `essays/loomis-whitney/make_figures.py`. Rerun it after editing.
- **Concept diagrams** (boxes, arrows, networks): draw in Inkscape (free) or
  Figma and export SVG.
- **Math diagrams in TikZ** (including `tikz-cd`): make a file using
  `\documentclass[tikz,dvisvgm]{standalone}`, then run
  `latex fig.tex && dvisvgm --no-fonts fig.dvi` to get `fig.svg`.
- **Asymptote** (what Evan Chen uses): `asy -f svg fig.asy`.

Prefer SVG to PNG: it stays sharp at any zoom.
