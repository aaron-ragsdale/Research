# LaTeX working manuscript

- [main.tex](main.tex): editable manuscript, including pilot methods, five preliminary results tables, discussion, limitations, and planned evaluation.
- [references.bib](references.bib): versioned project software references. Related work is a clearly marked TODO until primary literature is reviewed.
- [outline.md](outline.md): working outline and research-writing plan.

The document uses a neutral article format while the venue is undecided. Working title and author list are provisional. No unverified scholarly references or results are asserted. Source data and protocol details remain in the parent research folder; update the paper from verified analysis outputs rather than manually inventing or selecting figures.

## Compile locally

From this folder, using a standard LaTeX installation:

```sh
pdflatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

Or import `main.tex` and `references.bib` into Overleaf and select pdfLaTeX. The repository keeps editable source, not generated PDFs or intermediate files. This is a living working draft, not a submission-ready manuscript.
