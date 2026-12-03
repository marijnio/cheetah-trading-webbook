<p align="center">
  <a href="https://marijnio.github.io/cheetah-trading-webbook/">
    <img src="docs/assets/readme-banner.svg" alt="Cheetah Trading Playbook — Stalking Market Leaders, Striking with Precision, and Protecting Your Capital" width="100%" />
  </a>
</p>

<p align="center">
  <a href="https://marijnio.github.io/cheetah-trading-webbook/">
    <img src="https://img.shields.io/badge/Read_the_Web_Book-Live_on_GitHub_Pages-C8841E?style=for-the-badge&labelColor=141210" alt="Read the Live Web Book" />
  </a>
  <a href="https://github.com/marijnio/cheetah-trading-webbook/actions/workflows/deploy-pages.yml">
    <img src="https://github.com/marijnio/cheetah-trading-webbook/actions/workflows/deploy-pages.yml/badge.svg" alt="Deploy MkDocs to GitHub Pages" />
  </a>
  <img src="https://img.shields.io/badge/Chapters-12_Across_5_Parts-141210?style=flat-square&labelColor=C8841E" alt="12 Chapters Across 5 Parts" />
  <img src="https://img.shields.io/badge/Foundational_Books-14_Synthesized-141210?style=flat-square&labelColor=C8841E" alt="14 Foundational Books" />
  <img src="https://img.shields.io/badge/Hover_Glossary-63_Tooltips-141210?style=flat-square&labelColor=C8841E" alt="63 Hover Tooltips" />
</p>

A cheetah never wastes energy chasing every target on the savanna. It waits patiently in stillness, stalks only the highest-probability quarry, strikes explosively when the odds tilt cleanly in its favor, and aborts the chase immediately if it misses.

**Cheetah Trading Playbook** synthesizes **14 foundational trading books** into one practical, jargon-free operating system for **stocks-only momentum and swing trading** — unifying market structure, volume footprints, earnings leadership, `AVWAP` timing, $R$-multiple risk control, and probabilistic execution.

---

## The 5-Stage Cheetah Operating System

Every chapter answers one sequential question in your weekly and daily stock workflow:

```mermaid
flowchart LR
    P1["Part I: Market Structure & Volume<br/>What regime are we in?"] --> P2["Part II: Stock Leadership<br/>Which stocks lead the market?"]
    P2 --> P3["Part III: AVWAP & Precision Timing<br/>Where do we enter and exit?"]
    P3 --> P4["Part IV: Expectancy & Position Sizing<br/>How many shares do we buy?"]
    P4 --> P5["Part V: Probabilistic Mindset & Routine<br/>How do we execute calmly?"]
    P5 -.->|"Weekly & Monthly Review Loop"| P1

    classDef obsidian fill:#141210,stroke:#F0B44C,stroke-width:2px,color:#FAF6EE;
    class P1,P2,P3,P4,P5 obsidian;
```

---

## Inside the Web Book

Built with **MkDocs Material** in a custom **Savanna Gold & Obsidian** editorial theme (Warm Ivory Light Mode & Deep Obsidian Dark Mode):

<p align="center">
  <img src="docs/assets/readme-theme-preview.svg" alt="Cheetah Trading Playbook Light and Dark Mode Theme Preview" width="100%" />
</p>

Every core idea climbs the same **4-Step Concept Ladder** so you never hit a wall of formulas or trader jargon:

| Step | Component | Purpose |
| :---: | :--- | :--- |
| **1** | **In Plain English** *(Gold Callout)* | Everyday analogy explaining *why* institutions behave this way before introducing terminology. |
| **2** | **On the Chart** *(Emerald Callout)* | Concrete worked dollar-and-share stock example (`$25,000` account, `$100` entry, exact share count). |
| **3** | **Official Term & Optional Deep Dives** | Proper attribution plus collapsible **Show the Math** and **Under the Hood** drawers kept off the main page. |
| **4** | **Actionable Checklist** | Verification checkboxes (`- [ ]`) + **63 inline hover tooltips** backed by the full [Plain-English Glossary](docs/glossary.md). |

---

## Book Architecture (5 Parts, 12 Chapters)

| Part | Chapter | Focus & Core Takeaways | Primary Sources |
| :--- | :--- | :--- | :--- |
| **I. Market Structure** | [**Ch 1:** The Auction Process & MGI](docs/chapters/01-auction-process-mgi.md) | Value Area, `VPOC`, `HVN`/`LVN` mapping, and institutional absorption | Dalton, Villahermosa |
| **I. Market Structure** | [**Ch 2:** The Four Stages & Wyckoff Cycles](docs/chapters/02-four-stages-wyckoff-cycles.md) | Wyckoff phases, Weinstein's 4 Stages, and Minervini's Stage 2 Trend Template | Weinstein, Weis, Villahermosa, Minervini |
| **I. Market Structure** | [**Ch 3:** Reading Institutional Footprints](docs/chapters/03-institutional-footprints-volume-vsa.md) | Effort vs. result, `VSA`, Weis Wave cumulative volume, and `VPCI` | Williams, Dormeier, Weis |
| **II. Market Leaders** | [**Ch 4:** Fundamental & Technical Superperformance](docs/chapters/04-fundamental-technical-superperformance.md) | `CAN SLIM`, `SEPA`, earnings/sales acceleration, `Code 33`, and red flags | O'Neil, Minervini |
| **II. Market Leaders** | [**Ch 5:** Sector Rotation & Relative Strength](docs/chapters/05-sector-rotation-relative-strength.md) | `Distribution Days`, `Follow-Through Days`, industry breadth, and `RS` filtering | Weinstein, O'Neil, Minervini |
| **III. Precision Timing** | [**Ch 6:** Anchored VWAP & MIDAS](docs/chapters/06-anchored-vwap-midas.md) | Anchoring `VWAP` to gaps, IPOs, swings, `AVWAP` Pinches, and Handoffs | Shannon, Coles & Hawkins |
| **III. Precision Timing** | [**Ch 7:** High-Probability Entries](docs/chapters/07-high-probability-entries.md) | `VCP`, `3-C` cheats, Pocket Pivots, `BGU`, and Wyckoff Springs | Minervini, Morales & Kacher, Weis, Villahermosa |
| **III. Precision Timing** | [**Ch 8:** Trading Both Sides](docs/chapters/08-trading-both-sides.md) | Climax Tops, Exhaustion Gaps, Stage 3 defense, and Stage 4 shorting | Weinstein, O'Neil, Morales & Kacher |
| **IV. Quantitative Engine** | [**Ch 9:** Expectancy, R-Multiples & Risk](docs/chapters/09-expectancy-r-multiples-risk.md) | Positive expectancy, $1R$ framing, drawdown asymmetry, and `≤ 10%` loss caps | Tharp, Minervini |
| **IV. Quantitative Engine** | [**Ch 10:** Position Sizing, Pyramiding & Exits](docs/chapters/10-position-sizing-pyramiding-management.md) | Percent-risk & `ATR` sizing, Progressive Exposure, pyramiding, and trailing stops | Tharp, O'Neil, Minervini, Shannon |
| **V. Mindset & Routine** | [**Ch 11:** Thinking in Probabilities](docs/chapters/11-probabilistic-mindset.md) | Accepting risk upfront, 20-trade sample blocks, and neutralizing 13 cognitive biases | Douglas, Minervini, Dalton, Tharp |
| **V. Mindset & Routine** | [**Ch 12:** The Unified Playbook & Daily Routine](docs/chapters/12-unified-playbook-daily-routine.md) | Weekend, Pre-Market, Intraday, and Post-Market checklists tying everything together | All 14 sources synthesized |
| **Reference** | [**Plain-English Glossary**](docs/glossary.md) | Full reference for all 63 trading concepts & hover tooltips ([abbreviations](includes/abbreviations.md)) | Unified Playbook Reference |

---

## Local Preview

```bash
uv venv --python 3.12 .venv
uv pip install --python .venv/bin/python -r requirements-docs.txt
.venv/bin/mkdocs serve -a 127.0.0.1:8000
```

Then open `http://127.0.0.1:8000/cheetah-trading-webbook/` in your browser. Every push to `main` also builds cleanly with `mkdocs build --strict` and deploys automatically via [deploy-pages.yml](.github/workflows/deploy-pages.yml).

---

## Editorial Note, Disclaimer & Repository Hygiene

> [!NOTE]
> **AI Assistance Disclosure:** *The text in this web book was generated with AI assistance to synthesize concepts from the cited trading literature, with light human editing and structural curation.*

> [!WARNING]
> **Financial Disclaimer:** *This content is for educational and informational purposes only and does not constitute financial or investment advice.*

This repository contains **only original synthesis** governed by [STYLE_GUIDE.md](STYLE_GUIDE.md). Raw source files (`sources/`), extracted text (`extracted/`), and research briefs (`briefs/`) are strictly excluded via [.gitignore](.gitignore) and are never committed or published.
