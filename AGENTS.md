---
noteId: "bdb2a880eb4111f18ec437c9e30a760e"
tags: []

---

# Agents

## NotebookExportAgent
Purpose: export notebooks to HTML, PDF, and DOCX using nbconvert and pandoc.

Usage:
- `python scripts/export_notebook.py --notebook dont_get_fooled_by_chance.ipynb --output-dir exports`
- `powershell -ExecutionPolicy Bypass -File scripts\export_notebook.ps1 -Notebook dont_get_fooled_by_chance.ipynb -OutDir exports`

Dependencies:
- `jupyter nbconvert` available in the Python environment
- `pandoc` on PATH
- a TeX engine (e.g., `xelatex`) for PDF output

## Article agents

Two agents, one per track. Definitions are in `.claude/agents/`. Both write one self-contained root notebook and share the references house style below. Track rules and routing live in `CLAUDE.md`.

### medium-article-writer

- **Purpose:** short, Medium-style articles for a smart general reader.
- **Length:** 1,500 to 2,500 words of narrative, 5 to 8 sections, 3 to 5 figures.
- **Structure:** `templates/article_skeleton.ipynb` and the authoring workflow below.
- **Voice:** the lecturer voice in `CLAUDE.md`. Contractions, "we" and "you", one scene with money at stake in the hook.
- **Skills:** `notebook-article-writer`, `stop-slop`, `humanizer`, `dataviz`.
- **Models:** Opus for research and review, Sonnet for drafting and orchestration, Haiku for reads and scrapes.
- **Done when:** the notebook runs headless with every assert passing, the prose pass is clean, references follow house style, and `README.md` has an entry.

### journal-paper-writer

- **Purpose:** scientific journal manuscripts, written for peer review.
- **Structure:** IMRaD: abstract (250 words at most), introduction with stated hypothesis and null, methods, results, discussion with limitations, references. The notebook is the reproducible companion, and the manuscript is exported from it.
- **Voice:** formal third person or "we", no contractions, no rhetorical questions, claims hedged to the evidence.
- **Method rules:** state hypothesis and null, pre-specify tests, correct for multiple testing, report effect sizes with intervals, and say which assumptions were tested and which were assumed.
- **Citations:** APA 7 in the manuscript. Every citation is checked against its source before it ships.
- **Skills:** `academic-research-skills` (`deep-research`, `academic-paper`, `/ars-citation-check`, `/ars-reviewer`, `/ars-disclosure`), `base-research`, `avoid-ai-writing` in detect mode.
- **Models:** Opus for maths, research and review, Sonnet for drafting, Haiku for reads.
- **Done when:** results reproduce from a fresh kernel, `/ars-citation-check` is clean, `/ars-reviewer` findings are resolved or answered, and an AI-use disclosure for the target venue exists.

## Article Template

Copy `templates/article_skeleton.ipynb` to `<article_name>.ipynb` in the repo root and fill it in. Its layout is taken from `trading_correlation_with_causation.ipynb`, the latest shipped article. Match that notebook for voice and pacing.

Layout, in order:
1. Title, Kaggle badge, banner image.
2. Hook: a concrete scene with money at stake, the question the numbers seem to answer, a "by the end you should be able to" goal, and a data caveat (synthetic or real).
3. A puzzle or surprise in the data, with assumptions stated.
4. `### Run once: notebook setup` and one import cell tagged `hide-input`, with `SEED = 42`.
5. Body sections titled as questions. Each runs: short theory with symbols defined, a code cell that prints its summary and asserts a key number, a figure as a Markdown image, an "In Figure N" line, interpretation in numbers. Sections end with `**Answer.**` and the next question.
6. Diagnostics: a robustness check or rival explanation, including what failed.
7. Conclusion that returns to the opening scene and repeats the data caveat.
8. References, then the GitHub / Media / CC footer and a reproducibility note.

## Authoring workflow

1. **Scope.** One question, one audience, one sentence on what the reader can do afterwards. Brainstorm before outlining.
2. **Research** (`base-research`, Opus). Verify every claim and citation. Reference style is below.
3. **Outline.** Copy the skeleton and replace each bracketed placeholder with a one-line plan. No drafting yet.
4. **Draft** (Sonnet). One section at a time. Write the code first, run it, then write the prose around the real numbers.
5. **Run.** `conda activate articles`, then `jupyter nbconvert --to notebook --execute --inplace <name>.ipynb`. Every assert must pass.
6. **Figures.** Render to the images repo and link them as Markdown images, so the notebook has no plotting code in the narrative.
7. **Prose pass.** Run `stop-slop` as an audit, then `humanizer` on what it flags, on markdown cells only. Check the anti-patterns in `CLAUDE.md` (no em-dashes, no `---` rules, no "Is X. Not Y").
8. **Glyph sweep.** Replace LLM glyphs with plain forms (see the end of this file).
9. **Review** (Opus). A cold read for maths, claims and flow. Findings go in the chat report, not a new file.
10. **Ship.** Add the entry to `README.md`, export with `scripts/export_notebook.py` if needed, then commit.

## References house style

Use a numbered list. Each entry is `Author (Year). *Italic Title*. URL`.

- Include the year only when it's known and verified from the source. Do not invent dates.
- For organisations or living docs without a fixed publication date (Anthropic docs, OpenRouter pricing, Statlect, Langfuse, Promptfoo, etc.), drop the year entirely: `Org. *Title*. URL`. Do not write `n.d.` or `accessed YYYY`.
- arXiv entries link the id: `Author et al. (YYYY). *Title*. [arXiv:NNNN.NNNNN](https://arxiv.org/abs/NNNN.NNNNN)`.
- Cross-check style against `prompt_ops_and_agentic_devops.ipynb`, `llms_how_they_work.ipynb`, and `caveman_critique.ipynb` before shipping.

Tip: keep markdown academic and concise; prefer reproducible code blocks and avoid heavy formatting. Place mathematical expressions between `$` or `$$` as appropriate.

Remove LLM glyphs. 62 em-dashes, 8 arrows, plus ≤ ≥ × Δ σ ▼ ▲ § … were swept out. Replacements are plain: -, ->, <=, >=, x, delta, sigma, down, up, section, ....