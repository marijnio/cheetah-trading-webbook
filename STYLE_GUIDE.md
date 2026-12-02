# Editorial & Technical Style Guide

This guide governs every chapter of the **Unified Trading Playbook** so the finished 12-chapter web book reads as a single, cohesive, institutional-grade manual rather than 14 disconnected book summaries.

---

## 1. Voice & Editorial Standard

- **Voice:** Direct, practical, analytical, zero fluff. Write as a senior portfolio manager / systems architect briefing an experienced desk trader.
- **No Book-by-Book Summaries:** Never structure a chapter as *"Author X says A; Author Y says B."* Weave ideas from multiple sources into one unified operational framework.
- **Zero Verbatim Copying:** Never reproduce source paragraphs, tables, or proprietary chart text verbatim. Paraphrase, formalize, and synthesize original mechanics, rules, and decision trees.
- **Precision Over Slogans:** Replace vague advice (*"let winners run"*) with concrete mechanics (*"trail the final third of the position beneath the rising 21-day EMA or the breakout Anchored VWAP until a daily close violates structure"*).

---

## 2. Author Attribution Policy

Credit original authors explicitly whenever introducing their proprietary terms, empirical studies, or named frameworks:

| Author(s) | Work | Canonical Attribution Terms |
|---|---|---|
| James F. Dalton, Eric T. Jones & Robert B. Dalton | *Mind Over Markets* | Auction Market Theory, Market Profile, Value Area (70%), Point of Control (POC), Initiative vs. Responsive Activity |
| Rubén Villahermosa Chaves | *Wyckoff 2.0* | Wyckoff Phases (A–E), Events (SC, AR, ST, Spring, UTAD, SOS, LPS), Volume Profile (VPOC/HVN/LVN), Shortening of the Thrust (SOT) |
| Stan Weinstein | *Secrets for Profiting in Bull and Bear Markets* | 4-Stage Cycle (Stage 1 Base, Stage 2 Advancing, Stage 3 Top, Stage 4 Declining), 30-week SMA, Mansfield Relative Strength |
| David H. Weis | *Trades About to Happen* | Weis Wave (cumulative swing volume), Springs, Upthrusts, Absorption |
| Tom Williams | *Master the Markets* | Volume Spread Analysis (VSA), Effort vs. Result, Buying/Selling Climax, No Demand, No Supply, Stopping Volume |
| Buff Pelz Dormeier | *Investing with Volume Analysis* | Volume-Price Confirmation Indicator (VPCI), Capital-Weighted Volume, Effort-to-Result volume confirmation |
| William J. O'Neil | *How to Make Money in Stocks* | CAN SLIM, Cup-with-Handle, Flat Base, Double Bottom, Follow-Through Day, Distribution Days, Climax Top |
| Mark Minervini | *Trade Like a Stock Market Wizard* / *Think and Trade Like a Champion* | SEPA (Specific Entry Point Analysis), Stage 2 Trend Template, Volatility Contraction Pattern (VCP), Progressive Exposure |
| Gil Morales & Chris Kacher | *Trade Like an O'Neil Disciple* | Pocket Pivot, Buyable Gap-Up (BGU), Seven-Week Rule, OWL / Short-Sale Archetypes |
| Brian Shannon | *Maximum Trading Gains with Anchored VWAP* | Anchored VWAP (AVWAP), AVWAP Pinch, AVWAP Handoff, Institutional Average Cost |
| Andrew Coles & David G. Hawkins | *MIDAS Technical Analysis* | Paul Levine's MIDAS Support/Resistance Curves, Topfinder/Bottomfinder, Foothill Pattern |
| Van K. Tharp | *Trade Your Way to Financial Freedom* | R-Multiples, Expectancy, System Quality Number (SQN), Percent Risk / Percent Volatility Position Sizing |
| Mark Douglas | *Trading in the Zone* | Five Fundamental Truths of Trading, Probabilistic Mindset, Trading in the Zone, Sample-Size Thinking |

---

## 3. Mandatory Chapter Structure

Every chapter in `docs/chapters/` must follow this exact five-section skeleton:

1. **`## Core Thesis`**
   - 2–4 crisp paragraphs establishing the chapter's central operational principle, why it matters in the broader system, and the exact problem it solves.
2. **`## Framework Synthesis`**
   - The conceptual engine of the chapter. Unify the contributing frameworks into shared mechanics, tables comparing how authors align or diverge, Mermaid process/state diagrams where helpful, and clear mathematical definitions where applicable.
3. **`## Practical Rules & Checklists`**
   - Actionable, verifiable rules formatted with MkDocs task lists (`- [ ] ...`), thresholds, and decision criteria that a trader can execute directly on a chart or blotter.
4. **`## Common Pitfalls`**
   - Specific failure modes, misreadings, and traps (e.g., mistaking a Stage 1 bounce for a Stage 2 breakout, anchoring VWAP to arbitrary dates, sizing before defining stop distance).
5. **`## Key Takeaways`**
   - 4–6 concise, high-signal bullet points summarizing the non-negotiable operational rules from the chapter.

---

## 4. Cross-Linking Standards

- Always link related concepts across chapters using **relative Markdown paths** with section anchors:
  - Example: `[Stage 2 Trend Template](02-four-stages-wyckoff-cycles.md#framework-synthesis)`
- Do **not** use absolute paths (`/chapters/...`) or external site URLs for internal chapter links.
- Verify all links with `mkdocs build --strict` before finalizing any chapter edit.

---

## 5. Formatting & Terminology Conventions

- **Unified Terminology:**
  - Use **Stage 1–4** (Weinstein/Minervini) mapped explicitly to **Accumulation / Markup / Distribution / Markdown** (Wyckoff) — never treat them as competing systems.
  - Express all trade risk, reward, and expectancy in **$R$-multiples** ($1R = \text{initial stop distance} \times \text{shares}$).
  - Refer to **Anchored VWAP** as **AVWAP** after first mention in a chapter.
  - Refer to **Volatility Contraction Pattern** as **VCP** after first mention in a chapter.
  - Distinguish **Relative Strength (RS line)** (ratio of stock price to benchmark index, e.g., S&P 500) from **RSI** (oscillator — rarely used, clarify whenever contrasting).
- **Admonitions:** Use `!!! note`, `!!! tip`, `!!! warning`, and `!!! danger` sparingly to highlight critical execution rules or divergences between authors.
- **Math:** Use `$ ... $` for inline equations and `$$ ... $$` on standalone lines for display equations (rendered via `pymdownx.arithmatex` + MathJax). Escape literal currency dollars when needed or write clear ticker/currency notation (`USD 100` or `\$100` carefully when paired with math).
- **Diagrams:** Use fenced `mermaid` blocks (`flowchart TD`, `flowchart LR`, `sequenceDiagram`, `stateDiagram-v2`) to visualize market cycles, order flow, and execution workflows.
