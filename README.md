# Cheetah Trading Playbook

**Stalking Market Leaders, Striking with Precision, and Protecting Your Capital**

A cohesive, publication-grade web book synthesizing **14 foundational trading books** into one end-to-end operating system for **stocks-only momentum and swing trading** (technical structure + fundamental acceleration + strict $R$-multiple risk control).

**Read the Live Web Book:** **[https://marijnio.github.io/cheetah-trading-webbook/](https://marijnio.github.io/cheetah-trading-webbook/)**

---

## Architecture (5 Parts, 12 Chapters)

- **Part I — Market Structure & The Macro Cycle:**
  1. [Ch 1: The Auction Process & Market-Generated Information](docs/chapters/01-auction-process-mgi.md) *(Dalton, Villahermosa)*
  2. [Ch 2: The Four Stages & Wyckoff Cycles](docs/chapters/02-four-stages-wyckoff-cycles.md) *(Weinstein, Weis, Villahermosa, Minervini)*
  3. [Ch 3: Reading Institutional Footprints (Volume & VSA)](docs/chapters/03-institutional-footprints-volume-vsa.md) *(Williams, Dormeier, Weis)*
- **Part II — Identifying Market Leaders:**
  4. [Ch 4: Fundamental & Technical Superperformance](docs/chapters/04-fundamental-technical-superperformance.md) *(O'Neil, Minervini)*
  5. [Ch 5: Sector Rotation & Relative Strength](docs/chapters/05-sector-rotation-relative-strength.md) *(Weinstein, O'Neil, Minervini)*
- **Part III — Precision Timing, VWAP & Order Flow:**
  6. [Ch 6: Anchored VWAP & MIDAS (The Institutional Anchor)](docs/chapters/06-anchored-vwap-midas.md) *(Shannon, Coles & Hawkins)*
  7. [Ch 7: High-Probability Entries (VCPs, Pocket Pivots & Springs)](docs/chapters/07-high-probability-entries.md) *(Minervini, Morales & Kacher, Weis, Villahermosa)*
  8. [Ch 8: Trading Both Sides (Stage 3 Tops & Stage 4 Shorting)](docs/chapters/08-trading-both-sides.md) *(Weinstein, O'Neil, Morales & Kacher)*
- **Part IV — The Quantitative Engine:**
  9. [Ch 9: Expectancy, R-Multiples & Asymmetric Risk](docs/chapters/09-expectancy-r-multiples-risk.md) *(Tharp, Minervini)*
  10. [Ch 10: Position Sizing, Pyramiding & Trade Management](docs/chapters/10-position-sizing-pyramiding-management.md) *(Tharp, O'Neil, Minervini, Shannon)*
- **Part V — The Probabilistic Mindset:**
  11. [Ch 11: Thinking in Probabilities & Accepting Risk](docs/chapters/11-probabilistic-mindset.md) *(Douglas, Minervini, Dalton, Tharp)*
  12. [Ch 12: The Unified Trading Playbook & Daily Routine](docs/chapters/12-unified-playbook-daily-routine.md) *(All 14 sources synthesized)*
- **Reference:** [Plain-English Glossary](docs/glossary.md) & site-wide acronym hover tooltips ([includes/abbreviations.md](includes/abbreviations.md)).

---

## Reader Experience & Features

- **Experienced Mentor Voice:** Plain-English analogies and concrete worked dollar-and-share stock examples (`On the Chart`) before formal technical terminology.
- **Progressive Disclosure:** Exact formulas (`Show the Math`) and intraday/futures mechanics (`Under the Hood`) live inside collapsible drawers so main text stays clear and scannable.
- **Interactive Hover Glossary & Light/Dark Mode:** Instant acronym tooltips across every chapter, full search, Mermaid process diagrams, and MathJax equations via **MkDocs Material**.
- **Automated Deployment:** Every push to `main` builds with `mkdocs build --strict` and deploys to GitHub Pages via [deploy-pages.yml](.github/workflows/deploy-pages.yml).

---

## Local Preview

```bash
uv venv --python 3.12 .venv
uv pip install --python .venv/bin/python -r requirements-docs.txt
.venv/bin/mkdocs serve -a 127.0.0.1:8000
```

Then open `http://127.0.0.1:8000/cheetah-trading-webbook/`.

---

## Copyright & Repository Hygiene

This repository contains **only original synthesis** governed by [STYLE_GUIDE.md](STYLE_GUIDE.md). Raw source files (`sources/`), extracted text (`extracted/`), and research briefs (`briefs/`) are strictly excluded via [.gitignore](.gitignore) and are never committed or published.
