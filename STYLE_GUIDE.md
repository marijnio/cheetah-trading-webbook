# Editorial & Technical Style Guide

This guide governs every chapter of the **Unified Trading Playbook** so the finished 12-chapter web book reads as a clear, cohesive, mentorship-grade trading manual rather than 14 disconnected book summaries or an intimidating academic specification.

---

## 1. Reader Lens, Voice & Editorial Standard

- **Target Reader & Trading Lens:** Write for an intelligent **private retail stock investor** focused on **stocks-only momentum and swing trading** (holding days to months on daily and weekly charts, with optional 65-minute/hourly timing), combining **technical price/volume structure + fundamental catalysts with strict risk control**.
- **Voice ("The Experienced Mentor"):** Plain-spoken, direct, practical, zero fluff, zero Wall Street jargon overload. Write like a seasoned trader sitting next to the reader walking through real stock charts. Never dumb down or omit any insight from the 14 books—simply explain the *why* and *how* in plain English before introducing formal labels.
- **The 4-Step Concept Ladder:** Every major concept must unfold in this exact order:
  1. **Plain-English Intuition or Analogy** first (e.g., real-estate auction, store clearance sale, congested highway vs. open road).
  2. **Concrete Worked Stock Example** with simple round dollar prices and share counts (`!!! example "On the Chart: ..."`).
  3. **Official Book Term & Author Credit** introduced *after* the intuition clicks.
  4. **Actionable Daily/Weekly Chart Rule** for stock swing trading.
- **Progressive Disclosure (No Overload, Zero Lost Depth):**
  - **Math (`??? info "Show the Math: ..."`):** Explain every calculation in the main text using a simple worked dollar example. Place formal LaTeX formulas (`VWAP`, `VPCI`, `Expectancy`, `ATR`, `MIDAS`, Gaussian $1\sigma$) inside collapsible drawers (`??? info`) so main prose stays clean and approachable. Never invent fake mathematical notation (such as $f(\text{Price}, \text{Time}, \text{Volume})$).
  - **Intraday / Futures Microstructure (`??? info "Under the Hood: Intraday & Futures Mechanics"`):** When a source comes from futures day trading (such as 30-minute TPO letters, Level II DOM, or 200%–400% Footprint imbalances), explain the core institutional lesson directly for daily/weekly stock trading in the main text, and tuck the tick-level or futures-specific mechanics inside a collapsible drawer.
- **No Book-by-Book Summaries & Zero Verbatim Copying:** Never structure a chapter as *"Author X says A; Author Y says B."* Weave ideas into one unified workflow, paraphrasing and synthesizing all mechanics in original prose.
- **Precision Over Slogans:** Replace vague advice (*"let winners run"*) with concrete stock rules (*"trail the remaining shares beneath the rising 21-day EMA or breakout Anchored VWAP until a daily close breaks structure"*).

---

## 2. Author Attribution Policy

Credit original authors explicitly whenever introducing their proprietary terms, empirical studies, or named frameworks:

| Author(s) | Work | Canonical Attribution Terms |
|---|---|---|
| James F. Dalton, Eric T. Jones & Robert B. Dalton | *Mind Over Markets* | Auction Market Theory, Market Profile, Value Area (70%), Point of Control (POC), Initiative vs. Responsive Activity |
| Rubén Villahermosa Chaves | *Wyckoff 2.0* | Wyckoff Phases (A–E), Events (SC, AR, ST, Spring, UTAD, SOS, LPS, BUEC), Volume Profile (VPOC/HVN/LVN), Shortening of the Thrust (SOT) |
| Stan Weinstein | *Secrets for Profiting in Bull and Bear Markets* | 4-Stage Cycle (Stage 1 Base, Stage 2 Advancing, Stage 3 Top, Stage 4 Declining), 30-week SMA, Mansfield Relative Strength |
| David H. Weis | *Trades About to Happen* | Weis Wave (cumulative swing volume), Springs, Upthrusts, Absorption |
| Tom Williams | *Master the Markets* | Volume Spread Analysis (VSA), Effort vs. Result, Buying/Selling Climax, No Demand, No Supply, Stopping Volume |
| Buff Pelz Dormeier | *Investing with Volume Analysis* | Volume-Price Confirmation Indicator (VPCI), Capital-Weighted Volume, Effort-to-Result volume confirmation |
| William J. O'Neil | *How to Make Money in Stocks* | CAN SLIM, Cup-with-Handle, Flat Base, Double Bottom, Follow-Through Day, Distribution Days, Climax Top |
| Mark Minervini | *Trade Like a Stock Market Wizard* / *Think and Trade Like a Champion* | SEPA (Specific Entry Point Analysis), Stage 2 Trend Template, Volatility Contraction Pattern (VCP), Progressive Exposure |
| Gil Morales & Chris Kacher | *Trade Like an O'Neil Disciple* | Pocket Pivot, Buyable Gap-Up (BGU), Seven-Week Rule, Short-Sale Archetypes (H&S Top, LSFB, POD, Exploding Rockets), VooDoo (`VDU`) Days |
| Brian Shannon | *Maximum Trading Gains with Anchored VWAP* | Anchored VWAP (AVWAP), AVWAP Pinch, AVWAP Handoff, Institutional Average Cost |
| Andrew Coles & David G. Hawkins | *MIDAS Technical Analysis* | Paul Levine's MIDAS Support/Resistance Curves, Topfinder/Bottomfinder, Foothill Pattern |
| Van K. Tharp | *Trade Your Way to Financial Freedom* | R-Multiples, Expectancy, Expectancy × Opportunity, Percent Risk / Percent Volatility Position Sizing, Judgmental Biases |
| Mark Douglas | *Trading in the Zone* | Five Fundamental Truths of Trading, Probabilistic Mindset, Trading in the Zone, Sample-Size Thinking |

---

## 3. Mandatory Chapter Structure

Every chapter in `docs/chapters/` must follow this layout:

- **Opening TL;DR Box:** Directly beneath the chapter title and Part subtitle, include a short `!!! tip "In Plain English: What This Chapter Covers"` callout with **3 jargon-free bullets** explaining what the reader will be able to do after finishing the chapter.
1. **`## Core Thesis`**
   - 2–4 crisp paragraphs built around a relatable everyday story or intuitive principle explaining *why* this chapter matters for a stock swing trader and what costly mistake it prevents—avoiding acronym dumps.
2. **`## Framework Synthesis`**
   - The conceptual engine of the chapter, applying the **4-Step Concept Ladder**, **2–3 concrete `!!! example "On the Chart: ..."` worked stock scenarios** with round dollar numbers, comparison/decision tables, a clean **5–7 node Mermaid diagram**, and collapsible `??? info` drawers for formal math and intraday/futures deep dives.
3. **`## Practical Rules & Checklists`**
   - Actionable, verifiable daily/weekly stock-trading rules formatted with MkDocs task lists (`- [ ] ...`).
4. **`## Common Pitfalls`**
   - Specific real-world traps and failure modes explained with concrete mistakes to avoid.
5. **`## Key Takeaways`**
   - 4–6 concise, plain-English bullet points summarizing the non-negotiable operational rules from the chapter.

---

## 4. Cross-Linking Standards

- Always link related concepts across chapters using **relative Markdown paths** with section anchors:
  - Example: `[Stage 2 Trend Template](02-four-stages-wyckoff-cycles.md#framework-synthesis)`
- **Anchor Link Hygiene:** MkDocs `python-markdown` turns `## Practical Rules & Checklists` into `#practical-rules-checklists` (a single hyphen, **not** `#practical-rules--checklists`).
- Link to the [Plain-English Glossary](../glossary.md) whenever introducing foundational terminology, and rely on site-wide `abbr` hover tooltips for recurring acronyms.
- Do **not** use absolute paths (`/chapters/...`) or external site URLs for internal chapter links.
- Verify all links with `mkdocs build --strict` before finalizing any chapter edit.

---

## 5. Formatting & Terminology Conventions

- **Unified Terminology:**
  - Use **Stage 1–4** (Weinstein/Minervini) mapped explicitly to **Accumulation / Markup / Distribution / Markdown** (Wyckoff) — never treat them as competing systems.
  - Express all trade risk, reward, and expectancy in **$R$-multiples** ($1R = \text{initial stop distance} \times \text{shares}$).
  - Refer to **Anchored VWAP** as **AVWAP** after first plain-English explanation in a chapter.
  - Refer to **Volatility Contraction Pattern** as **VCP** after first plain-English explanation in a chapter.
  - Distinguish **Relative Strength (RS line)** (ratio of stock price to benchmark index, e.g., S&P 500) from **RSI** (oscillator — rarely used, clarify whenever contrasting).
- **Admonitions & Drawers:**
  - `!!! tip "In Plain English: ..."` for opening TL;DR boxes.
  - `!!! example "On the Chart: ..."` for worked stock scenarios with concrete dollar prices and share counts.
  - `!!! note` / `!!! warning` sparingly for key desk resolutions and risk alerts.
  - `??? info "Show the Math: ..."` and `??? info "Under the Hood: ..."` for formal equations and intraday/futures mechanics.
- **Math & Currency Safety:** Use `$ ... $` for inline math and standalone `$$ ... $$` for display equations inside `??? info "Show the Math"` boxes. In normal prose, escape currency dollars as `\$50` (or keep prose currency prices completely separated from LaTeX math) so MathJax never misparses two dollar figures in one paragraph.
- **Diagrams:** Use clean, concise fenced `mermaid` blocks (typically 5–7 nodes). Always quote node labels containing parentheses, slashes, or special characters (e.g., `A["Open Above Prior Range (Breakout)"]`).
