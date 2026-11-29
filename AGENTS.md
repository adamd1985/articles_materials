---
noteId: "24330dc0eb5111f18479a1b900b8ae0c"
tags: []

---

# AGENTS.md

Guidance for Coding agents.

# OpenWolf

@.wolf/OPENWOLF.md

This project uses OpenWolf for context management. Read and follow .wolf/OPENWOLF.md every session. Check .wolf/cerebrum.md before generating code. Check .wolf/anatomy.md before reading files.

# Claude Harness

Use sub agents, be specific of their task and context. Define a goal, and definition of done and a verification.
Use the correct models for the tasks:
- reads, script runs, script monitoring, and scrapes - Haiku
- coding and orchestrations - Sonnet
- thinking, reviewing and design - Opus.

Every time you code, use the Karpathy skills with Simplifier. Every time you write narrative, run the Prose pass below.

## Article tracks

Pick the track before writing. If the brief doesn't say, ask once.

| Track | Agent | Reader | Voice | Structure |
| ----- | --------------- | ------ | ----- | --------- |
| Medium, LinkedIn | `medium-article-writer` | Smart general reader | Lecturer voice below | `templates/article_skeleton.ipynb` + `notebook-article-writer` workflow (Medium max 24 min read, aim under 2,500 words) |
| Journal | `journal-paper-writer` | Peer reviewers | Formal, see "Journal track" | IMRaD or the venue's format |

Agent specs are in `.claude/agents/`, workflows in `.claude/workflows/`. Both tracks keep the anti-patterns, glyph rules, math rules and code style below. Only voice and structure differ.

## Voice and Tone 

### Medium/LinkedIn track

- Write like a lecturer explaining to a smart postgrad. Use contractions (it's, we'll, doesn't). Use everyday words where they work.
- Be warm but not chatty. Be precise but not stiff.
- Prefer short sentences. If a sentence has three clauses, split it.
- Say "we" when walking through derivations. Say "you" when addressing the reader directly.
- When something is surprising, say so plainly. When something is obvious, don't dress it up.

### Journal track

- No contractions. Use "we" or the third person. No rhetorical questions and no "Answer." bridges.
- Hedge to the evidence. Say "suggests" when the test is underpowered, not "shows".
- State the hypothesis and its null. Name every assumption and say whether it was tested.
- Report effect sizes with confidence intervals, and correct for multiple testing.
- APA 7 citations in the text. Verify every citation with `/ars-citation-check` before shipping.
- In the Prose pass, every number, interval, p-value and citation must come out identical to how it went in.

## Anti-patterns (never do these)

`scripts/check_prose.py` detects anti-patterns you need to avoid.

Generations should have:
- No comments or docstrings in code cells unless a comment explains a non-obvious gotcha.
- No unnecessary type annotations in exploratory notebook code.
- No bullet-point lists where a paragraph would read better.
- No sign posting, be natural.
- No LLM patterned sentences like "Is X. Not Y".
- "Robust" only for a statistical estimator ("robustness checks" is fine).

## Prose pass

Run over the markdown cells only, never the code cells, before treating any narrative as finished:

1. `stop-slop`
2. `humanizer`
3. `avoid-ai-writing` in detect-only mode, then fix what it flags
4. `conda run -n articles python scripts/check_prose.py <file> [--journal]` until clean

## Mathematics

- Inline math with `$...$`. Display math with `$$...$$`.
- Define every symbol the first time it appears.
- State assumptions explicitly (IID, stationarity, finite variance, etc.).
- After every formula, one sentence of plain-English intuition.
- Tie metrics to their sampling frequency. Only annualize when the reader needs the annualized number.

## Code Style

- No comments unless the line would confuse an experienced Python reader.
- No blank lines between tightly related statements.
- Use `seed=42` for reproducibility.
- Prefer pandas/numpy idioms over loops. Use tqdm for anything over 2 seconds.
- Print summaries and tables explicitly; don't leave dataframes as the last expression.
- Keep imports in one cell at the top.

## Technical Rules

- Always use the `articles` conda environment.
- Prefer `rg` for search.
- Make minimal edits and avoid unrelated formatting changes.
- Document limitations alongside the assumptions stated under Mathematics.
- Avoid introducing new dependencies unless explicitly requested.
- Use `ruff` for Python linting with auto-fix.

## Commands

- Env: `conda activate articles` (`environment.yml`; `requirements.txt` is a pipreqs snapshot, not authoritative).
- Run a notebook headless: `jupyter nbconvert --to notebook --execute --inplace <name>.ipynb`. Read the exit status and the outputs.
- Export HTML/PDF/DOCX: `python scripts/export_notebook.py --notebook <name>.ipynb --output-dir exports [--output-name X] [--pdf-engine xelatex]` (needs pandoc and a TeX engine).
- Lint: `ruff check .` (only on request; never `--fix` unless asked).
- Secrets in `.env`. Never print or commit it.

## Repo Layout

- Each article is one self-contained `.ipynb` at the repo root (no per-article folders or helper modules).
- `README.md` holds the article index. Add an entry when a new article ships.
- Voice references: `trading_correlation_with_causation.ipynb`.
- `.claude/CLAUDE.md` just points here.

## Workflows

- `notebook-article-writer` with `{topic, name, track?}` (`medium` or `linkedin`). Produces `<name>.ipynb` at the repo root and a README entry.
- `journal-paper-writer` with `{topic, name, venue?}`. Produces `<name>.md` (manuscript), `<name>.ipynb` (experiments), `<name>.protocol.md` (frozen protocol), `<name>.protocol.amendments.md` (only if the protocol changes) and a README entry.

No commits, exports, submissions or publication unless asked.

## Skeleton

`templates/article_skeleton.ipynb` fixes layout only: title, Kaggle badge, banner, setup cell, body cells, references, footer. Replace every bracket. Add or drop sections to fit the argument.

## Figures

- The notebook holds no plotting code. Render figures in a throwaway script (scratchpad, not the repo) at 150 dpi.
- Save to `images/<name>_assets/fig<N>_<description>.png`. The banner is `images/<name>.png`.
- Link each figure as a Markdown image: `![Alt](https://raw.githubusercontent.com/adamd1985/articles_materials/refs/heads/main/images/<name>_assets/fig<N>_<description>.png)`.
- Links resolve after the user pushes. Say so in the final report.
- Interpret every figure in the next paragraph, in numbers.

## Data

Use `data/` (gitignored) for downloads and caches. Say in the opening whether data are real or synthetic. Synthetic data teach a method and are not evidence about real markets.

## References

Numbered list, `Author (Year). *Title*. URL`. Omit the year when unknown or when the source is living documentation. Never write `n.d.` or an access date. Link arXiv IDs to the abstract page: `[arXiv:NNNN.NNNNN](https://arxiv.org/abs/NNNN.NNNNN)`. Journal manuscripts follow the venue style, APA 7 by default. Check each reference against its primary source. Never invent authors, dates, identifiers or results.

## Skills

Name the exact skill in a prompt. If a skill cannot be invoked, report it as a failure. Never substitute silently and never claim an invocation that did not happen.
