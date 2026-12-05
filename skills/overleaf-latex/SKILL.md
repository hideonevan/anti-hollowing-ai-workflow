---
name: overleaf-latex
description: >-
  Local-first LaTeX compilation, layout/citation/page-limit auditing, zero-leak
  double-blind scrubbing, and Overleaf sync workflow. Compile in seconds locally
  and push clean verified drafts to Overleaf only at milestones.
---

# Local-First LaTeX & Double-Blind Paper Workflow

Compile and audit locally with `tectonic` (fast, zero 5 GB TeX Live install, no free-tier Overleaf compile timeouts), and sync clean archives to Overleaf only at verified milestones.

## Standard Workflow
1. **Surgical Local Edits**: Update `sections/*.tex`, `macros.tex`, `refs.bib`, or vector `figures/*.pdf`.
2. **Local Compile & Automated Audit**:
   - Build via `tectonic main.tex` (fallback: `latexmk -pdf main.tex`).
   - Check logs for: (a) LaTeX errors, (b) undefined citations or references (`??`), (c) severe `Overfull \hbox` (`> 6 pt`), (d) exact page count against venue limit.
   - Run a **zero-leak double-blind scrub** across `.tex`, `.bib`, comments, and PDF metadata (flagging author names, affiliations, internal URLs, private repo paths, or identifying grant numbers).
3. **Visual Page Inspection**: Inspect rendered PDF pages directly — especially tables, multi-panel figures, equations, and the page-limit boundary — to catch cramped layouts or clipped labels.
4. **Clean Packaging for Overleaf**:
   - Include only `.tex`, `.bib`, `.cls`, `.sty`, `.bst`, `sections/`, `figures/`.
   - Strip `.aux`, `.log`, `.pdf`, `.git`, `.DS_Store`, and temp artifacts.
   - Block packaging automatically if the zero-leak audit reports any hit.
   - Never `git push` to a linked Overleaf/GitHub remote without explicit user approval.

## Common Pitfalls (`acmart` / Systems Venues)
- Do not double-load conflicting packages (`cite`, `amssymb`) when already bundled by the venue class.
- Keep figures as vector `.pdf` with embedded fonts rather than low-DPI raster `.png`.
- Escape literal `$` signs properly and keep macro definitions centralized in `macros.tex`.
