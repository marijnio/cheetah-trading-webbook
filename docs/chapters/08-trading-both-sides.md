# Chapter 8: Trading Both Sides (Stage 3 Tops & Stage 4 Shorting)

*Part III: Precision Timing, VWAP & Order Flow (Execution)*

!!! tip "In Plain English: What This Chapter Covers"
    - **Spot institutional selling while headlines still look bullish**, using market-wide distribution days and climax blow-offs to protect Stage 2 profits before a breakdown starts.
    - **Know when to step aside versus when to short**, enforcing strict bear-market, sector, and liquidity gates so you never fight an uptrend or walk into a short squeeze.
    - **Execute rule-based short entries, stops, and covers**, pairing low-volume bounce setups with measured downside targets and mechanical buy-stops.

---

## Core Thesis

Picture a packed concert hall with one narrow exit door. When faint smoke drifts from backstage, sharp guests quietly leave while late arrivals still push inside. Minutes later, flames hit the curtain and everyone jams the doorway at once.

Stock tops work the same way. In **Stage 2 (Markup)**, institutions buy on power. In **Stage 3 (Distribution)**, early funds unload *into* enthusiastic retail demand before liquidity dries up. Once price cracks into **Stage 4 (Markdown)**, bids vanish—as Stan Weinstein (*Secrets for Profiting in Bull and Bear Markets*) notes, stocks need power to climb, **but fall of their own weight**.

Reading both sides serves two roles:
1. **Defense first (Mandatory):** Spotting Stage 3 exhaustion and index **Distribution Days** tells you when to lock in Stage 2 gains and raise cash.
2. **Offense second (Optional):** Short selling—borrowing shares to sell high and cover lower—carries uncapped upside risk, violent **20%–40%** bear rallies, margin/borrow rules, and dividend liability. William J. O'Neil (*How to Make Money in Stocks*) caps short exposure at **10%–15%** of capital, while Gil Morales and Chris Kacher (*Trade Like an O'Neil Disciple*) recommend **5%–10%** max for newer short sellers.

---

## Framework Synthesis

### 1. Reading the Exit Signs: Index Distribution & Stage 3 Tops

Imagine a highway tollbooth where double the usual trucks pull onto the exit ramp, yet traffic barely inches forward. Activity looks busy, but forward progress has stopped. On major indexes, O'Neil calls these heavy-volume stall or selloff days **Distribution Days**—the earliest footprint of institutional liquidation.

- **Index Distribution Days (Macro Yellow Light):**
  - **O'Neil's Multi-Index Baseline ([Chapter 5](05-sector-rotation-relative-strength.md#framework-synthesis)):** Watch the S&P 500, NASDAQ, NYSE, and Dow 30 for **3–5 (up to 6) distribution days** ($> 0.2\%$ drop or heavy-volume stalling on higher volume) over 4–5 weeks—confirmed when the first bounce recovers less than half the initial drop on lighter volume.
  - **Morales & Kacher's NASDAQ-Only Refinement:** Track the **NASDAQ Composite strictly** to avoid S&P 500 noise and narrow Dow signals. Count a day when volume exceeds the prior day *and* either (a) the close is down **$\ge 0.1\%$**, or (b) the close is flat ($< +0.1\%$) in the **lower 25%** of the range with a long upper tail (or tight churning—skipping options-expiration/rebalancing spikes unless wide and down). A $< 0.1\%$ dip closing in the **upper half** is *not* distribution. **5 distribution days in $\le 20$ trading days** triggers a bear signal.
  - *Desk Resolution:* Watch **NASDAQ and S&P 500 together**, treating **4–5 distribution days within 20 trading days** on the leading growth index (NASDAQ) as your signal to cut longs and halt new buys.

- **Stage 3 Churning & Climax Tops (Single-Stock Exits):**
  - **Stage 3 Equilibrium (Weinstein):** The **30-week SMA** flattens while price chops wide and loose above and below it on heavy volume as glowing stories meet institutional selling ([Chapter 2](02-four-stages-wyckoff-cycles.md#framework-synthesis), [Chapter 3](03-institutional-footprints-volume-vsa.md#framework-synthesis)).
  - **Climax Runs & Exhaustion (O'Neil):** After advancing for months, a leader goes vertical for **2–3 weeks** (or **7 of 8 / 8 of 10 up days**) on its widest weekly spread and heaviest daily volume—often **70%–100%+ above its 200-DMA**, breaching its upper channel line, or jumping **25%–50%** on a stock split. Watch for an **Exhaustion Gap** (gapping up on heavy volume **$\ge 18$ weeks** out of a 1st/2nd-stage base, or **$\ge 12$ weeks** out of a late base) and **Railroad Tracks** (two parallel wide weekly bars on heavy volume with minimal net progress).
  - **Late-Stage Cracks (O'Neil):** Roughly **80% of 4th-stage bases fail**. Also sell on a **"Lone Ranger"** (no confirming group strength), rising consecutive down days, **2 consecutive quarters of EPS growth slowing by $\ge 2/3$**, or **living below the 10-week (50-day) MA for 8–9 straight weeks**.

!!! example "On the Chart: Spotting a Climax Top & Stage 3 Distribution"
    Software leader **APEX** climbs from \$50 to \$100 over six months, then breaks out of a loose **4th-stage base** at \$100 just as the **NASDAQ** logs **5 distribution days in 18 trading days**.

    Over two weeks, APEX surges **+40% from \$100 to \$140** (90% above its 200-DMA) on its widest spread of the cycle, capped by a **\$134-to-\$140 Exhaustion Gap** on record volume. The next week it drops from \$139 to \$127 on massive volume—printing **Railroad Tracks**—while quarterly EPS growth slows by two-thirds for a second straight quarter.

    **Daily/Weekly Action:** Swing **traders** sell **100%** (e.g., 200 of 200 shares) into the climax or Railroad Tracks (`Weinstein` & `O'Neil`). **Investors** sell **half** (100 shares) into Stage 3 euphoria and place a stop under support (\$118), exiting completely if price lives below the 10-week MA for 8–9 weeks or enters Stage 4.

<figure class="ctp-chart" markdown>
  ![APEX Climax Top Exhaustion Gap and Railroad Tracks](../assets/charts/ch08_climax_top_railroad_tracks.svg){ loading=lazy }
  <figcaption><strong>Figure 8.1 — Climax Top &amp; Railroad Tracks:</strong> Breaking out of a loose 4th-stage base at \$100, APEX surges +40% to \$140 on a \$134 → \$140 Exhaustion Gap and record volume before printing \$139 → \$127 Railroad Tracks. Click to expand.</figcaption>
</figure>

??? info "Show the Math: Distribution Day Filters & Short Interest Ratio (SIR)"
    Let $C_t, H_t, L_t, V_t$ be today's close, high, low, and volume, and $C_{t-1}, V_{t-1}$ be yesterday's close and volume. Both methods require $V_t > V_{t-1}$ (filtering options-expiration spikes unless wide and down):

    - **O'Neil:** $\frac{C_t - C_{t-1}}{C_{t-1}} < -0.002$ ($> 0.2\%$ drop) or heavy-volume stalling across **3–5 days in 4–5 weeks** on any major index.
    - **Morales & Kacher (NASDAQ-Only):** $\frac{C_t - C_{t-1}}{C_{t-1}} \le -0.001$ ($\ge 0.1\%$ drop) or $< +0.1\%$ close in the bottom quartile:
      $$
      \frac{C_t - L_t}{H_t - L_t} \le 0.25
      $$
      Window: **5 days in $\le 20$ trading days**.

    **Weinstein's Short Interest Ratio (`SIR`):**
    $$
    \text{SIR} = \frac{\text{Total Short Interest (Shares)}}{\text{Average Daily Volume (ADV)}}
    $$
    Example: $6{,}000{,}000 \text{ short} \div 1{,}000{,}000 \text{ ADV} = 6.0$. Any stock with **$\text{SIR} \ge 5.0$** is banned as a **Sucker Short**.

---

### 2. The Stage 4 Gate: Macro, Group, Liquidity & Sucker-Short Filters

Shorting a Stage 2 leader because its P/E seems "too high" or it ran "too far" is financial Russian roulette. Before entering any short, clear **four strict gates** (mirroring [Chapter 5](05-sector-rotation-relative-strength.md#framework-synthesis) in reverse):

```mermaid
flowchart TD
    A["1. Macro Bear Gate: 4-5 Dist. Days / Indexes < 30-Wk MA"] --> B{"2. Group & RS Weak?"}
    B -->|"Group Rising or RS Strong"| X["Pass: Never Short Strength"]
    B -->|"Group < 30-Wk MA & RS Falling"| C{"3. Liquidity & Sucker Check"}
    C -->|"ADV < 1M or SIR >= 5x"| X
    C -->|"ADV >= 1-2M & SIR < 5x"| D["4. Wait for High-Vol 50-DMA Break"]
    D --> E["5. Short VDU MA Bounce or Neckline Break"]
    E --> F["6. Hard Buy-Stop & Scale Cover 15-30% / 30-Wk MA"]
```

1. **Bear-Market Regime (Early, Never Late):** Indexes must sit in Stage 4 below their 30-week (200-day) MAs or right off a major distribution top. Never initiate fresh shorts late in a multi-month bear market when bearish consensus invites violent short squeezes.
2. **Weak Sector & Falling RS:** The industry group must trade below its 30-week MA with a falling RS line (Weinstein); O'Neil looks for individual RS falling **20 to 34 weeks** (or below Weinstein's Mansfield zero line).
3. **Liquidity & Dividend Floor:** Enforce **$\ge 1\text{–}2\text{M}$ ADV** minimum (Morales & Kacher; cap $<1\text{M}$ ADV at $\le 0.5\%$ of ADV or 5% equity; O'Neil prefers **5–10M ADV** and bans **big dividend payers**; Weinstein banned $<15\text{k}$ shares/wk).
4. **Zero "Sucker Shorts" & Clear Air Pockets:** Ban **$\text{SIR} \ge 5\times$ ADV** ([Chapter 6](06-anchored-vwap-midas.md#framework-synthesis)), never short above a rising 30-week MA, and favor steep prior advances with **minimal nearby support** underneath.

---

### 3. The Core Stage 4 Short Archetypes (`H&S Top`, `LSFB`, `POD`)

Think of a major top like snow piling onto a steep ridge: the wider the shelf of trapped late buyers, the heavier the avalanche once the ledge snaps—**"the bigger the top, the bigger the drop"** (Weinstein).

Residual optimism takes **8–12 weeks** (**5–7 months** for mega-caps) to unwind. Nearly all elite shorts share three traits: **(1)** a major prior Stage 2 run, **(2)** a heavy-volume break below the **50-day (10-week) or 200-day (40-week) MA**, and **(3)** weak bounces into overhead moving averages:

1. **Head & Shoulders Top (`H&S Top` — Weinstein, O'Neil, Morales & Kacher):**
   - Left shoulder forms on heavy volume, a higher head rallies on lighter volume, and a sharp drop resets to support. A lower **right shoulder** then forms on light volume above a flat or **descending neckline**—*abort if the heaviest volume appears on the right shoulder* (`Weinstein`).
   - **Trigger Resolution:** Weinstein waits for the **neckline break** (~1/3 of partial H&S tops break upward); O'Neil and Morales & Kacher avoid obvious neckline breaks (undercut-and-rally traps) and short the **3rd or 4th weak right-shoulder bounce** into the **50/200-DMA** on **VooDoo (`VDU`) volume** (**-35% to -40%+ below ADV**). *Desk Rule:* Require an **initial heavy-volume 50-DMA/10-wk MA break first**, then short **50%** on a **`VDU` bounce** into declining 20/50-DMA/AVWAP resistance and **50%** on the neckline break.

2. **Late-Stage-Failed-Base (`LSFB` — O'Neil, Morales & Kacher):**
   - A **3rd- or 4th-stage base** fails its breakout and slices through its handle and **50-DMA** on heavy volume. Price often pauses 3–5 days in an inverted bear flag (**"walking the plank"**) on **`VDU` volume** (-35% to -40%+ below ADV) before diving toward the 200-DMA—accelerating on a bearish **"black cross"** (50-DMA $<$ 200-DMA).

3. **Punchbowl of Death (`POD` — Morales & Kacher):**
   - A hot leader plunges **$>50\%$**, then snaps **vertically back toward old highs** in weeks without proper base-building (a deep cup over ~20–40 weeks, or ~1 year with a ~4-week final surge). That rapid dash traps overhead bagholders and late buyers; a high-volume reversal off the right rim breaks the 20/50-DMA, turning **`VDU` rallies** into short entries.

!!! example "On the Chart: Shorting a Late-Stage-Failed-Base on a VooDoo (`VDU`) Bounce"
    In a confirmed bear market (NASDAQ below its 50-DMA after **5 distribution days in 16 sessions**), networking leader **NOVA** breaks out of a loose **4th-stage cup-with-handle** at **\$120** on weak volume. Within four days it plunges on **2.5× ADV** through its 50-DMA (\$108) to **\$98**.

    Gates check out: weak sector below 30-wk MA, falling RS, **4.2M ADV**, and **8.4M shares short** ($\text{SIR} = 2.0\times < 5\times$). Four days later, NOVA drifts up—**walking the plank**—to **\$106** beneath the declining **50-DMA (\$108)** on **-42% below-average (`VDU`) volume**, stalling red near its low.

    **Execution (\$50,000 account, risking $1R \approx \$500$):** Short **100 shares at \$105.00** (stop-limit, \$0.50 buffer) with a GTC buy-stop at **\$110.10** (4.9% stop above the \$110 round number; risk \$510). Add only on a fresh `VDU` flag after \$98 breaks, keeping total short exposure $\le$ **10%–15%**.

??? info "Under the Hood: Exploding Rocket Stocks, Reverse-Layering & Execution"
    **1. Exploding Rocket Stocks (Morales & Kacher Special Situation):**
    Weinstein and O'Neil treat climax runs strictly as **long exits**, never shorts. Morales & Kacher isolate one rare exception: **Exploding Rocket Stocks** surging **$\ge 4.5\times$ in $\le 4$ weeks** off a high-volume launch (any $>2$-week sideways pause resets the launch price). From 1991–2008, **95.7%** were profitable and **84.2%** fell $\ge 50\%$ from peak (65 of 66 surging $\ge 6.5\times$ fell $\ge 50\%$). Because stops sit at the **absolute pattern peak** (15.8% endured $>17\%$ heat) and borrow was available on only ~50% of names, *our desk keeps Rockets out of the core Stage 4 playbook*—if ever traded, cap risk at **$\le 0.5R$**, enter *only* below the **first down-day's intraday low**, and cover half at **-50%**.

    **2. Reverse-Layering Buy-Stops (Morales & Kacher):**
    Peel off risk in thirds against adverse squeezes—covering **1/3 at +3%**, **1/3 at +5%**, and **1/3 at +7%** (or 1/3 at +3%, 2/3 at +5%)—to prevent hesitation.

    **3. Short Execution:** Use **stop-limit orders** with a **\$0.25–\$0.50 limit buffer** (O'Neil / Weinstein) to avoid skipped fills, verify **"Easy to Borrow"** status in margin, and avoid ex-dividend dates (or substitute liquid puts / inverse ETFs).

---

### 4. Targets, Buy-Stops & Covering Into Weakness

Bear markets snap upward fiercely, so every short needs a pre-set target and mechanical trailing stop:

- **Downside Swing Rule (Weinstein):** Subtract the **Stage 3 peak-to-neckline height** from the **breakdown price** to project where responsive buying and short-covering spark a bounce.
- **Buy-Stop Placement (Unified Desk Rules):** Set GTC buy-stops slightly *above* round numbers (e.g., **\$84.10** vs. \$83.90; half-dollars under \$20). Use **3%–5%** stops on **`VDU` MA-rally shorts** (**3%** on heavy-volume surges; Morales & Kacher), capped at O'Neil's **8%** max. On **breakdown shorts**, use **4%–6%** (trader) or **8%–10% max** (investor peak), skipping setups needing 20%–40% stops.
- **Covering & Trailing:** Cover **half at +15%–20%** and the rest at **+20%–30%** (Morales & Kacher) or near the **Swing Rule target**, watching for **undercut-and-rally** traps and **Pocket Pivot** upside covers. Ignore **3%–4%** noise; lower buy-stops only after failed **$\ge 7\%$ trader** (**$\ge 8\%\text{–}10\%$ investor**) bounces—or trail the declining **20-DMA** (10-DMA in waterfalls), a **3-touch downtrend line** (cover half on break), or the **30-week MA** (traders *never* hold above it).

!!! example "On the Chart: Neckline Breakdown & Weinstein Downside Swing Rule"
    Industrial **IRON** builds a six-month **H&S Top**: left shoulder **\$94**, head **\$100**, neckline **\$80**, and light-volume right shoulder **\$90** before cracking \$80 on heavy volume.

    1. **Swing Rule Target:** $\$100 - \$80 = \$20$ height; $\$80 - \$20 =$ **\$60.00 target**.
    2. **Entry & Initial Stop:** Short **200 shares at \$79.50** (stop-limit, \$0.50 buffer) with a GTC buy-stop at **\$84.10** (5.8% above entry, clearing \$84; risk \$920).
    3. **Trail & Scale:** IRON drops to \$68, bounces **10%** to \$74.80 (below the \$80 neckline and declining 30-wk MA), and breaks \$68—lower buy-stop to **\$75.10**. At **\$61.00** near target, **cover half (100 shares)** for **+\$18.50/share (+23%)**, trailing the remaining 100 shares via the 20-DMA / 3-touch downtrend line until stopped at **\$63.10**.

<figure class="ctp-chart" markdown>
  ![IRON Head and Shoulders Top and Downside Swing Rule](../assets/charts/ch08_lsfb_hs_short_setup.svg){ loading=lazy }
  <figcaption><strong>Figure 8.2 — Head &amp; Shoulders Top &amp; Downside Swing Rule:</strong> Light-volume Right Shoulder (\$90) fails beneath the 30-week SMA; breaking the \$80.00 neckline projects a \$20.00 drop to the \$60.00 Swing Rule target as buy-stops ratchet lower. Click to expand.</figcaption>
</figure>

??? info "Show the Math: Weinstein's Downside Swing Rule"
    Let $P_{\text{peak}}$ be the Stage 3 peak, $P_{\text{low}}$ the support/neckline floor, and $P_{\text{breakdown}}$ the breakdown price:
    $$
    P_{\text{target}} = P_{\text{breakdown}} - \left(P_{\text{peak}} - P_{\text{low}}\right)
    $$
    For **IRON** ($P_{\text{peak}} = \$100$, $P_{\text{low}} = P_{\text{breakdown}} = \$80$): $P_{\text{target}} = 80 - (100 - 80) = \$60.00$.

---

### Stage 3 Long Exit vs. Stage 4 Short Archetypes

| Setup / Phase | Core Trigger | Volume Signature | Initial Stop / Exit Rule | Cover / Trailing Rule |
|---|---|---|---|---|
| **Stage 3 Climax / Top** *(Long Exit)* | Exhaustion Gap, Railroad Tracks, 7/8–8/10 up days, or 8–9 wks $<$ 10-wk MA | Heaviest volume stalling; 4–5 index Distribution Days | Traders exit **100%** into climax; investors sell **50%** & stop under support | Hold cash; wait for bear gate before shorting |
| **Head & Shoulders Top (`H&S`)** | High-vol 50-DMA break, then `VDU` right-shoulder bounce **or** neckline break | Light right-shoulder volume (*abort if heaviest volume*) | **3%–5%** above `VDU` peak (max 8%) or **4%–6%** above round number | Cover 50% at **15%–30%** / **Swing Rule**; trail 20-DMA or 30-wk MA |
| **Late-Stage-Failed-Base (`LSFB`)** | 3rd/4th-stage base fails; heavy break $<$ 50-DMA + "walking the plank" | Heavy break, then **-35% to -40%+ `VDU`** bear flag | **3%–5%** above `VDU` flag high (or **3/5/7%** reverse-layering) | Cover at **15%–30%**, Pocket Pivot, or 10/20-DMA trail |
| **Punchbowl of Death (`POD`)** | >50% deep cup snaps fast to right rim, then cracks 20/50-DMA | Heavy-vol rim reversal, then **`VDU`** rallies into 20/50-DMA | **3%–5%** above `VDU` rally (**3%** if heavy-vol rally against you) | Cover 50% at 200-DMA / **20%–30%**; re-short weak bounces |

---

## Practical Rules & Checklists

Run this 5-step operational gate before exiting Stage 3 leaders or opening a Stage 4 short:

- [ ] **Track Distribution Days Daily:** At **4–5 NASDAQ distribution days in $\le 20$ trading days**, halt new longs and tighten stops.
- [ ] **Exit Stage 3 Climaxes:** Sell into Exhaustion Gaps, Railroad Tracks, 4th-stage base failures, 2-quarter EPS decelerations ($\ge 2/3$), or 8–9 weeks below the 10-week MA.
- [ ] **Clear 4 Short Gates:** Confirm (1) indexes $<$ 30-week MA early in a bear cycle, (2) falling sector & RS line, (3) **ADV $\ge 1\text{–}2\text{M}$** with no big dividend, and (4) **$\text{SIR} < 5\times$ ADV**.
- [ ] **Wait for the 50-DMA Break:** Let heavy selling crack the 50-DMA first; split shorts across **`VDU`** bounces into declining 20/50-DMA/AVWAP resistance and clean neckline/flag breaks (**stop-limit buffer $\ge \$0.25\text{–}\$0.50$**).
- [ ] **Enforce Stops, Caps & Covers:** Cap short book at **10%–15%** (5%–10% if newer). Place GTC buy-stops at **3%–5%** on `VDU` bounces (**4%–6%**, max **8%**, above round numbers on breaks). Cover half at **15%–30%** or **Downside Swing Rule**, trailing via 20-DMA, 3-touch downtrend line, or 30-wk MA (cover on Pocket Pivots / undercut-and-rallies).

---

## Common Pitfalls

1. **Shorting Stage 2 Leaders on "High P/E" or "Up Too Far":** Valuation never triggers Stage 4; strong leaders routinely double while pricey. *Fix:* Never short above a rising 30-week (200-day) MA.
2. **Falling for Sucker Shorts ($\text{SIR} \ge 5\times$ ADV) or Thin/Dividend Names:** Crowded shorts fuel 40% squeezes. *Fix:* Enforce $\text{ADV} \ge 1\text{–}2\text{M}$, $\text{SIR} < 5\times$, and skip big dividend payers.
3. **Shorting Late in a Bear Market:** Shorting after months of brutal drops catches bottoming squeezes. *Fix:* Short only early in new bear down-legs after distribution clusters.
4. **Anticipating H&S Breaks or Trusting Heavy-Volume Right Shoulders:** ~1/3 of partial H&S tops break up, and heavy right-shoulder volume signals accumulation. *Fix:* Require a heavy-volume 50-DMA break, light/`VDU` right-shoulder volume, and clean rejection or neckline break.
5. **Choking Stops Inside 7%–10% Wiggles—or Ignoring Light-Volume Breaks:** Lowering stops on 3%–4% noise triggers early exits, while ignoring quiet cracks traps longs. *Fix:* Stocks **fall of their own weight** on light volume; trail stops only behind failed **$\ge 7\%\text{–}10\%$** bounces or the 20-DMA / 30-wk MA.

---

## Key Takeaways

- **Defense preserves bull-market wealth:** **4–5 NASDAQ distribution days**, **Climax Tops**, **Railroad Tracks**, and **80%-failing 4th-stage bases** warn you to raise cash before Stage 4 strikes.
- **Stage 4 runs on opposite volume physics:** Upside breakouts demand power, but broken Stage 4 stocks **fall of their own weight**—even on quiet volume.
- **Shorting is optional and strictly gated:** Short only early in bear markets, in weak sectors with falling RS, $\ge 1\text{–}2\text{M}$ ADV, $\text{SIR} < 5\times$, and a **10%–15% max short book**.
- **Focus on broken former leaders:** Trade **H&S Tops**, **LSFBs**, and **PODs** after an initial heavy-volume 50-DMA break, shorting **`VDU`** rallies into declining MAs or clean neckline breaks.
- **Respect short-side risk math:** Anchor GTC buy-stops (**3%–5%** `VDU` / **4%–6%** breakdown, **8%** max), cover half at **15%–30%** or the **Downside Swing Rule**, and never hold a short above a rising 30-week MA.

---

### Continue the Playbook

- Review the full four-stage cycle in [Chapter 2: The Four Stages & Wyckoff Cycles](02-four-stages-wyckoff-cycles.md#framework-synthesis).
- Sharpen bar-by-bar distribution reading in [Chapter 3: Institutional Footprints, Volume & VSA](03-institutional-footprints-volume-vsa.md#framework-synthesis).
- Pair distribution counting with macro breadth in [Chapter 5: Sector Rotation & Relative Strength](05-sector-rotation-relative-strength.md#framework-synthesis) and trapped-buyer cost basis in [Chapter 6: Anchored VWAP & MIDAS](06-anchored-vwap-midas.md#framework-synthesis).
- Integrate short-side $R$-sizing and long profit-taking in [Chapter 9: Expectancy, R-Multiples & Asymmetric Risk](09-expectancy-r-multiples-risk.md#framework-synthesis), [Chapter 10: Position Sizing, Pyramiding & Active Management](10-position-sizing-pyramiding-management.md#framework-synthesis), and the [Plain-English Glossary](../glossary.md).
