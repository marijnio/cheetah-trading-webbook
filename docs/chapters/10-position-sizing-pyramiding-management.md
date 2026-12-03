# Chapter 10: Position Sizing, Pyramiding & Trade Management

*Part IV: The Quantitative Engine (Risk & Position Sizing)*

!!! tip "In Plain English: What This Chapter Covers"
    - **Size every trade before clicking buy**, tying share count to both your chart stop and a strict weight cap so no single loss hurts your account.
    - **Pyramid into winning trades without adding dollar risk**, starting small out of cash, adding on confirmation, and pruning laggards to fund leaders.
    - **Manage open winners from entry to exit**, holding 100% size on early-stage leaders while selling half and locking in gains into late-stage euphoria.

---

## Core Thesis

Picture two traders, Alex and Jordan, taking the exact same stock alerts on January 1 and exiting on the exact same days. By December 31, Alex barely beats cash while Jordan posts a standout year. Why? Alex bought 100 shares of everything—under-betting quiet \$15 leaders while over-betting volatile \$180 stocks—and panicked out of winners early. Jordan sized every trade for uniform dollar risk, pressed winning leaders, and cut risk fast when structure broke.

Van K. Tharp (*Trade Your Way to Financial Freedom*) proved this across the 30 Dow Jones stocks over 5.5 years (`595` trades, `45.9%` win rate, \$1,000,000 start). Buying a flat 100 shares per 45-day breakout signal made **\$32,567** (`0.58%` annualized). Using the *exact same entries and exits* while sizing to `0.5%` of account volatility turned those trades into **\$2,109,266** (`22.93%` annualized)—a **64-fold jump**.

Entries are only the price of admission; *how much* you buy and *how* you manage winners drive your equity curve. As Brian Shannon (*Maximum Trading Gains with Anchored VWAP*) puts it, once filled, **your job switches from analyst to risk manager**.

---

## Framework Synthesis

### 1. Answering "How Much?" — Dual-Constrained Sizing & Progressive Exposure

You never pack 20 fragile glasses into a moving box regardless of padding—you measure cushioning first, then calculate how many fit. Yet retail traders buy arbitrary dollar blocks or 100 shares of every stock, or pick a \$200 stop on random shares and call it "1% risk." Tharp warns that a dollar stop is *not* position sizing; sizing answers **how many shares** to own.

Mark Minervini (*Think and Trade Like a Champion*) calls this **Backing into Risk**: start with your **$1R$ risk unit** ([Chapter 9](09-expectancy-r-multiples-risk.md#framework-synthesis)), divide by per-share stop distance, and enforce a maximum portfolio weight ceiling.

!!! example "On the Chart: Dual-Constrained Share Sizing ('Backing into Risk')"
    On a **\$20,000** account with **1% equity risk ($1R = \$200$)** and a **25% max weight cap (\$5,000)**:

    1. **Setup A — Normal Base (Risk-Constrained):** **APEX** breaks out at **\$50.00**, structural stop at **\$47.50** (**\$2.50** / `5.0%` risk/share).
       - *Shares:* \$200 ÷ \$2.50 = **80 shares** (\$4,000 cost = `20%` weight, under `25%` cap). A stop-out costs exactly **\$200** (`1.0%`).
    2. **Setup B — Tight Shelf (Weight-Constrained):** **NOVA** breaks out at **\$50.00** with a **\$49.50** stop (**\$0.50** / `1.0%` away).
       - *Raw formula:* \$200 ÷ \$0.50 = **400 shares** (**\$20,000 = 100% of equity in one stock!**). A 30% overnight gap to \$35.00 would lose **\$6,000 (`30%` of equity)** past the stop.
       - *Weight cap:* Cap at `25%` (\$5,000 ÷ \$50.00 = **100 shares**), cutting actual $1R$ to **\$50** (`0.25%`) and keeping gap risk survivable.

??? info "Show the Math: Dual-Constrained Sizing, Percent Volatility & Weight Ceiling"
    1. **Dual-Constrained Share Count ($N$):**
       $$
       N = \min\left(\left\lfloor \frac{r \cdot E}{P_e - P_s} \right\rfloor,\ \left\lfloor \frac{w_{\max} \cdot E}{P_e} \right\rfloor\right)
       $$
       where $E$ is equity, $r$ is fractional risk ($0.005$ pilot to $0.02$ full), $P_e$ is entry, $P_s$ is stop, and $w_{\max} = 0.25$ is max weight.

    2. **Percent Volatility ($N_{\text{vol}}$) & Weight Identity ($w$):**
       $$
       N_{\text{vol}} = \left\lfloor \frac{v \cdot E}{\text{ATR}_n} \right\rfloor, \qquad w = \frac{r}{s\%} \le 25\%
       $$
       where $v \in [0.005, 0.010]$ and $s\% = \frac{P_e - P_s}{P_e}$. At $r=1.25\%$ and a $5\%$ stop, $w=25\%$; widening to a $10\%$ stop cuts weight to $12.5\%$ (or raises risk to $2.5\%$).

All sound sizing models are **Anti-Martingale**—expanding as equity and traction grow, never doubling down on losses. We combine Tharp's four models with Minervini's **Progressive Exposure** and William J. O'Neil's (*How to Make Money in Stocks*) concentration tiers:

| Model / Method | Core Rule | Dow 30 Proof (\$1M, 5.5 Yrs) | Key Trade-off | Unified Playbook Rule |
|---|---|---|---|---|
| **1. Units / Fixed Equity** *(Tharp)* | 1 unit per \$X equity | **\$237,457** profit; 7.13% DD | Ignores price and volatility; stalls small accounts | **Avoid.** |
| **2. Equal Value Units** *(Tharp / O'Neil)* | Divide into 4–8 dollar buckets | **\$231,121** (3% cap); 3.86% CAGR; 3.72% DD | Concentrates capital; unequal risk if stops vary | Use **25% max weight** & **4–8 slots** as **ceiling only**. |
| **3. Percent Risk** *(Tharp / Minervini)* | Risk fixed $r\%$ equity to stop ($1R$) | **\$1,840,493** (1% risk); 20.92% CAGR; 14.14% DD | Equalizes $1R$; tight stops spike gross weight | **Primary sizer:** **0.5%–1.5%** (2.0% max), capped at 25% weight. |
| **4. Percent Volatility** *(Tharp)* | Size daily ATR swing to $v\%$ equity | **\$2,109,266** (0.5% ATR); 22.93% CAGR; 16.61% DD | Normalizes fast vs. slow stocks on tight stops | Keep `N × 10-day ATR` near **0.5%–1.0%** of equity. |
| **Progressive Exposure** *(Minervini / Shannon)* | `1/4`–`1/2` size out of cash; scale on wins | Adaptive portfolio throttle | Limits chop losses; wins finance bigger bets | Start at **0.5% risk** (**Pilot Buy**); expand to 1.25%–2.0% on traction. |

??? info "Under the Hood: Tharp's Dow 30 Empirical Proof (64× Variance)"
    Testing a **45-day channel breakout** (`3.0 × 10-day ATR` exit, `0.5%` cost) on the **30 Dow stocks** (Jan 1992–Jun 1997, `595` trades, `45.9%` win rate, \$1,000,000 start):
    - **Baseline (Flat 100 Shares):** \$32,567 profit (`0.58%` CAGR, `0.75%` DD).
    - **Model 1 (100 sh / \$100k):** \$237,457 (`7.13%` DD).
    - **Model 2 (3% Equal Value):** \$231,121 (`3.86%` CAGR, `3.72%` DD).
    - **Model 3 (1% Percent Risk):** \$1,840,493 (`20.92%` CAGR, `14.14%` DD).
    - **Model 4 (0.5% Percent Volatility, 10-day ATR):** \$2,109,266 (`22.93%` CAGR, `16.61%` DD).

    Tharp recommends `<1%` risk for client funds and `≤3%` for personal accounts (halving risk if stops sit inside `1×` daily range).

**Concentration, Margin & Cash:** Both O'Neil and Minervini warn against **"Di-worsification"**—30+ stocks dilute winners and slow exits. O'Neil limits portfolios to **2 stocks** under \$5k, **3** for \$5k–\$20k, **4–5** for \$20k–\$200k, and **6–7** (max 10) above \$1M; Minervini targets **4–8 core names** (`20%–25%` each, hard `<50%` ceiling). On **margin**, O'Neil advises cash-only for your first `1–2` years, margin only in Years `1–2` of a new bull market, and **never answering a margin call** (sell stock instead). When trends conflict, remember Shannon: **"Cash is a position."**

!!! note "Desk Resolution: Fixed-$1R$ vs. Progressive Exposure & Stop Placement"
    - **Sizing (Tharp vs. Minervini):** Use Tharp's **Percent Risk** (`≤2%`) as your hard ceiling, throttled by Minervini's **Progressive Exposure**: start out of cash with **`0.5%` Pilot Buys** (`1/4`–`1/2` weight) and expand to **`1.25%–2.0%`** (`20%–25%` weight) only after wins finance risk.
    - **Initial Stop (O'Neil vs. Tharp vs. Shannon/Minervini):** Anchor at **chart structure** (VCP low or below Shannon's **Option B** AVWAP higher-low after a `3–5` bar bounce), confirm `≥1× ATR` room (`2.7–3.4×` 10-day ATR if trailing wide swings), and enforce an **8% (O'Neil) / 10% (Minervini) hard cap** (`3%–4%` in bear markets). Pass if wider ([Chapter 7](07-high-probability-entries.md#framework-synthesis)).

---

### 2. Pyramiding vs. Scaling Out — Pressing Winners Without Adding Risk

Like a boxer following a landed jab with a right cross (O'Neil), build positions like an Egyptian pyramid: **wide at the base, narrower at the top**. Never add to losers (**averaging down**—"only losers average losers," Minervini warns).

- **O'Neil & Livermore Pyramiding:** Add a smaller follow-up tranche at **`+2%` to `+3%`** above your pivot—never chasing **`>5%`**. When fully invested, O'Neil uses **Force-Feeding**—selling slow laggards early to fund top winners. Minervini's **Two-for-One Rule** trims half of two sluggish `20%` holdings (`10%` each) to finance one `20%` leader.
- **Minervini's Scale-In Cheats & "Add and Reduce":** Scale across deep **Cup Completion Cheat (`3-C`)** shelves (`2% + 2% + 1%` cadence), or use **Add and Reduce** post-breakout to double shares without increasing net dollar risk.

!!! example "On the Chart: Progressive Exposure & Risk-Neutral Pyramiding ('Add and Reduce')"
    On a **\$20,000** account (**\$200** full $1R$):

    1. **Pilot Buy (`0.5%` risk):** **VOLT** breaks a VCP pivot at **\$50.00**. Buy **40 shares** (\$2,000 = `10%` weight), stop at **\$47.50** (\$2.50/sh = **\$100** risk).
    2. **Add and Reduce:** VOLT pauses and clears a secondary pivot at **\$52.50** (within `5%`). Add **40 shares at \$52.50** (`80 shares` total, **\$4,100** = `20.5%` weight, **\$51.25** avg) and **raise the stop on all 80 shares to \$50.00**:
       - *Lot 1 (40 sh @ \$50.00):* Stop at \$50.00 = **\$0 risk**.
       - *Lot 2 (40 sh @ \$52.50):* Stop at \$50.00 = **\$100 risk**.
       - *Result:* You **doubled share size** with net risk **flat at \$100 (`0.5%`)**. Adding at **\$55.00** with a **\$52.50** stop turns the entire 80-share stake into a **zero-risk Free Roll**.

<figure class="ctp-chart" markdown>
  ![VOLT Risk-Neutral Pyramiding Add and Reduce](../assets/charts/ch10_pyramiding_free_roll.svg){ loading=lazy }
  <figcaption><strong>Figure 10.1 — Risk-Neutral Pyramiding ('Add and Reduce'):</strong> Adding 40 shares at \$52.50 while raising the stop to \$50.00 keeps net risk flat at \$100; adding at \$55.00 with a \$52.50 stop locks a zero-risk Free Roll trailed on the 21-day EMA. Click to expand.</figcaption>
</figure>

**Resolving the Scaling-Out Debate:** Minervini's **Sell-Half / Free Roll** (`+20%` or `+2R–3R`) and Shannon's **Trim and Trail** (`1/3`–`1/2` into surges/AVWAP targets) eliminate regret. Tharp warns habitual scaling out creates **Reverse Position Sizing**—suffering 100%-sized losses while riding big winners with 33% stubs.

*Desk Resolution:* **Restrict partial trims (`1/3`–`1/2`) strictly to Base 3+ / climax extensions or `≥2.5R–3R` overhead AVWAP/HVN resistance.** On **Base 1–2 leaders** and **8-Week Holds**, **hold 100% size** and trail structure.

---

### 3. The Dynamic Stop Lifecycle & Trailing Mechanics

Your stop ratchets **only in your trade's favor** across three stages:

- **Stage 1 — Initial Protection & Violations (`0R`, Days 1–14):** Honor your structural stop (`≤8%–10%`). Healthy leaders act like **tennis balls** (`2–5` day or `1–2` week low-volume pullbacks snapping back to highs, `6 of 8` up days, upper-half closes)—not **eggs**. Allow `1–10` days for a breakout-day **Squat** to stage a **Reversal Recovery**. Cut `50%–100%` early if **violations** stack: **low volume out, high volume in**, **`3–4` lower lows** on rising volume, or a **close below the 20-DMA** soon after breakout (cutting success odds roughly in half). *Tip:* Use **Staggered Stops** (`4%` on half / `8%` on half, or thirds at `3%/5%/8%`, or under sequential AVWAP higher-lows) to survive minor shakeouts.
- **Stage 2 — Protecting Your Line (`+2R` to `+3R`):** Never drag stops to breakeven prematurely—`40%–60%` of leaders retest their pivot. Once up **`+2R–3R`** (above average gain) or past a natural pullback to new highs, choose one gear:
  1. **Breakeven or Better (Minervini / O'Neil):** Move stop to entry (never let `+20%` turn red), then let a close below the rising **50-DMA** take over once it reaches entry.
  2. **Free Roll (Minervini):** On swings at `+2R–3R`, sell half and move stop to breakeven (or keep original stop financed by booked gains).
  3. **Back Stop (Minervini):** Set a static profit floor at/above your average gain (e.g., `+10%` when up `+20%`, or `+20%` on a gap to `+23%`).
- **Stage 3 — Trailing the Trend:** Trail the rising **50-DMA / 10-week MA** ("innocent until proven guilty," Shannon; O'Neil exits if price **lives below the 10-wk MA for `8–9` weeks** or the **200-DMA** turns down). Or use **AVWAP Handoffs** ([Chapter 6](06-anchored-vwap-midas.md#framework-synthesis)): anchor a new AVWAP on each bounce-and-acceleration, trailing under each **most recent higher-low**—and beware **"Tap and Crap"** repeated-test decay. Alternatively, trail **`2.7–3.4 × 10-day ATR`** (`3.0×` → **`1.6×` at `+4R`**, plus a `2.0×` single-day drop stop) or Tharp's **Profit Retracement Stop**.

??? info "Show the Math: ATR Volatility Trail & Profit Retracement Stops"
    - **Volatility Trail (Tharp):** With True Range $\text{TR}_t = \max(H_t - L_t,\ |H_t - C_{t-1}|,\ |L_t - C_{t-1}|)$:
      $$
      P_{\text{stop}} = \max_{t \ge \text{entry}} \left(C_t - m \cdot \text{ATR}_{10}\right)
      $$
      ($m = 3.0$ initially, tightening to $m = 1.6$ at $+4R$).
    - **Profit Retracement Stop (Tharp):** At $\ge +2R$:
      $$
      P_{\text{stop}} = P_e + (1 - k_R)\,(P_{\max} - P_e)
      $$
      *Check:* Enter $P_e = \$50$ ($1R = \$5$). At $P_{\max} = \$60$ ($+2R$), $k_R = 30\% \implies P_{\text{stop}} = \$57.00$. At $\$70$ ($+4R$), tighten $k_R = 15\% \implies P_{\text{stop}} = \$67.00$.

??? info "Under the Hood: Intraday 65-Minute Execution & Stop-Order Mechanics"
    - **5-DMA Intraday (Shannon):** A U.S. session is `390` minutes (`1,950` min / 5 days). A **30-period MA on a 65-minute chart** (`1,950 / 65 = 30`) tracks the exact **5-DMA** for tightening Stage 3 swings.
    - **Day-2 / Day-3 AVWAP Re-Entries:** After missing a Day-1 breakaway gap, buy when Day-2 morning profit-taking tests Day-1 AVWAP and reclaims the rising Day-2 VWAP (stop under morning low).
    - **Mental vs. Hard Broker Stops (O'Neil vs. Shannon):** O'Neil favors mental stops for full-time pros; Shannon uses **stop-market** or **stop-limit** orders. Unless you trade full-time without hesitation, **use live broker stops** (and cancel them on manual exits).

---

### 4. The Exit Fork — Trailing Early Leaders vs. Selling Into Strength

Leaving **Base Camp 1** at dawn, a climber keeps hiking; reaching **Base Camp 5** under storm clouds, you descend immediately. Over **90% of big winners emerge from Base 1 or Base 2** (Minervini), while **~80% of 4th-stage bases fail** (O'Neil). By Base 3–5, funds sell into FOMO headlines: **"Sell when you can, not when you have to"** (Shannon).

*Desk Resolution:* O'Neil takes **`+20%–25%`** gains into strength; Shannon and Tharp reject targets and trail structure. **Tie exit mode to Base Count & Velocity:** trail structure on **Base 1–2 / 8-Week Hold** leaders; sell into strength on **Base 3–5**, **`2×` P/E expansion**, or **Climax Tops**.

```mermaid
stateDiagram-v2
    [*] --> Entry
    state "1. Entry (0R Structural Stop)" as Entry
    state "2. Early Validation (Holds 20-DMA)" as Validated
    state "3. Protected Winner (+2R to +3R)" as Protected
    state "4. Early Leader Trail (Bases 1-2 / 8-Wk Hold)" as EarlyTrail
    state "5. Late-Stage Harvest (Bases 3-5 / Climax)" as LateHarvest
    state "6. Closed & Journaled" as Closed

    Entry --> Closed: Stop hit or 20-DMA violations
    Entry --> Validated: Follow-through & tennis-ball bounce
    Validated --> Protected: Reaches +2R to +3R
    Protected --> EarlyTrail: Early base & strong RS
    Protected --> LateHarvest: Late base or climax surge
    EarlyTrail --> Closed: Breaks 50-DMA or Handoff AVWAP
    LateHarvest --> Closed: Sell-half + Back Stop triggered
    Closed --> [*]
```

| Phase / Regime | Trigger Condition | Primary Action | Stop & Size Rule |
|---|---|---|---|
| **Initial Risk (`0R`)** | VCP, Pocket Pivot, Option B AVWAP | Honor structural stop (`≤8%–10%` bull; `3%–4%` bear) | `0.5%` pilot → `1.25%–2.0%` full (`≤25%` weight); optional `4%/8%` stagger. |
| **Early Violation (`<14d`)** | `<20-DMA` + `3–4` lower lows on vol / high-vol reversal | **Cut 50%–100%** before `-1R` | Never average down; rotate via **Two-for-One**. |
| **Inflection (`+2R–3R`)** | Up `2–3×` risk or clears natural pullback | Protect BE; pick **Hold 100%** vs. **Sell-Half** | Shift to **50-DMA** (**Breakeven or Better**) or **Back Stop**. |
| **Base 1–2 / 8-Wk Hold** | `+20%+` in `1–4` wks or **MVP Indicator** (`12/15` up, `+25%` vol) | **Hold 100% through Week 8** & `10%–20%` pullback | Trail rising **50-DMA / 10-wk MA** + **Handoff AVWAP** (`3→1.6×ATR`). |
| **Base 3–5 / Climax** | Base 3–5, `2×` P/E, `+25%–50%` in `1–3` wks, `70%+` up days, **Exhaustion Gap** / **Railroad Tracks** | **Sell into strength** (`50%–100%`) | Tighten runner to **5-DMA**, **Back Stop**, or `10%` retracement. |
| **Weakness Break** | Largest drop since Stage 2 start, `8–9` wks `<10-wk MA`, `200-DMA` turns down | **Exit 100% immediately** | Ignore news; raise cash or flip short ([Chapter 8](08-trading-both-sides.md#framework-synthesis)). |

!!! example "On the Chart: Base 1–2 Leader Trail vs. Base 4 Sell-Half / Climax Exit"
    Manage the same leader, **SOLR**, by its cycle stage:

    1. **Base 1 Breakout (8-Week Hold):** Buy **100 shares at \$50.00** (\$46.50 stop, **$1R$ = \$3.50**). In **2.5 weeks**, SOLR jumps `+22%` to **\$61.00**, flashing **David Ryan's MVP Indicator** (`12/15` up days, `+30%` vol). Under O'Neil's **Eight-Week Hold Rule**, hold **100% (100 shares)**, move stop to **\$50.00**, sit through a Week-5 pullback to the 50-DMA (\$55.00), anchor a **Handoff AVWAP**, and exit at **\$85.00** (`+10R`) on a weekly close below the 50-DMA.
    2. **Base 4 Run (Sell-Half & Climax):** Fourteen months later, P/E has doubled (`20×` → `44×`) and SOLR breaks a loose **4th base** at **\$100.00** (\$93.00 stop, **$1R$ = \$7.00**). At **\$121.00** (`+21%`, `3R`), **sell 50 shares** (+\$1,050) and set a **\$110.00 Back Stop**. Two weeks later, SOLR surges **8 of 10 days**, gaps **\$132 → \$138** (**Exhaustion Gap**) on record volume, and stalls (**Railroad Tracks**). Sell the final **50 shares at \$137.00** (+\$1,850) before a `45%` Stage 3 collapse.

---

## Practical Rules & Checklists

- [ ] **Dual-Constrain Every Entry:** Divide $1R$ (`0.5%` pilot to `1.25%–2.0%` full risk) by `(Entry − Stop)` and cap cost at **`≤25%` of equity** across `4–8` stocks.
- [ ] **Enforce Hard Stop Ceilings:** Use structural stops (`≥1× ATR` room) capped at **`≤8%` (O'Neil) / `≤10%` (Minervini)** (`3%–4%` in bear markets).
- [ ] **Throttle Progressively:** Start out of cash with `1/4`–`1/2` **Pilot Buys**; scale to full size only on traction, and halve size during drawdowns.
- [ ] **Pyramid Risk-Neutrally:** Add smaller tranches `+2%–3%` (never `>5%`) past the pivot, raising stops (**Add and Reduce**) so net risk stays flat or free-rolled.
- [ ] **Rotate via Two-for-One:** Trim half of two stagnant holdings (or force-feed laggards) to fund emerging leaders.
- [ ] **Cut Early Violations:** Exit or halve positions closing below the **20-DMA** with `3–4` rising-volume lower lows before `-1R` hits.
- [ ] **Graduate Stops at `+2R–3R`:** Wait for `+2R–3R` before moving to breakeven, then trail the **50-DMA** or **Handoff AVWAP**.
- [ ] **Match Exit to Base Count:** Hold `100%` on **Base 1–2 / 8-Week Holds**; use **Sell-Half + Back Stop** and **Climax Top** exits on **Base 3–5**.

---

## Common Pitfalls

1. **Confusing a Dollar Stop with Sizing:** Fixing a \$500 loss without scaling shares to chart structure creates erratic risk. *Fix:* Divide $1R$ by stop distance and cap weight at `25%`.
2. **Equal-Dollar Sizing Across Volatility Regimes:** Putting \$5,000 into both a `1.5%`-ATR utility and a `6%`-ATR chip stock lets one name dominate P&L. *Fix:* Check `0.5%–1.0%` **Percent Volatility (ATR)**.
3. **"Reverse Position Sizing" on Base 1–2 Leaders:** Trimming shares too early yields full losses and stub-sized wins. *Fix:* Hold `100%` on early leaders; save trims for Base 3+ or climax surges.
4. **Premature Breakeven Stops:** Raising stops at `+3%` shakes you out of the `40%–60%` of leaders that retest pivots. *Fix:* Wait for **`+2R–3R`**.
5. **Chasing `>5%`, Averaging Down, or Margin Calls:** Adding extended shares, buying falling losers, or wiring cash for margin calls ruins accounts. *Fix:* Stay anti-martingale and sell stock immediately if stressed.

---

## Key Takeaways

- **Sizing and exits dominate performance:** Tharp's Dow 30 proof (\$32.5k flat vs. \$2.11M volatility-sized) shows *how much* and *how you exit* drive returns.
- **Back into risk first:** Size via `min(Risk Dollars / Stop Distance, 25% Equity / Entry)` across `4–8` leaders.
- **Scale up on wins, never losses:** Pair **Progressive Exposure** with **Add-and-Reduce** pyramiding so profits finance bigger bets.
- **Ratchet stops in three stages:** Honor `≤8%–10%` structural stops, protect **Breakeven or Better** at `+2R–3R`, and trail the **50-DMA**, **Handoff AVWAP**, or **`3→1.6×` ATR**.
- **Base count sets your exit mode:** Trail `100%` size on **Base 1–2 / 8-Week Holds**; sell into strength on **Base 3–5**, **`2×` P/E**, and **Climax Tops**.

---

### Continue the Playbook

- Map Stage 2/3 structure in [Chapter 2](02-four-stages-wyckoff-cycles.md#framework-synthesis) and short rules in [Chapter 8](08-trading-both-sides.md#framework-synthesis).
- Master AVWAP Handoffs in [Chapter 6](06-anchored-vwap-midas.md#framework-synthesis) and triggers in [Chapter 7](07-high-probability-entries.md#framework-synthesis).
- Connect $1R$ expectancy in [Chapter 9](09-expectancy-r-multiples-risk.md#framework-synthesis) to [Chapter 11](11-probabilistic-mindset.md#framework-synthesis), [Chapter 12](12-unified-playbook-daily-routine.md#practical-rules-checklists), and the [Plain-English Glossary](../glossary.md).
