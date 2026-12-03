# Chapter 6: Anchored VWAP & MIDAS (The Institutional Anchor)

*Part III: Precision Timing, VWAP & Order Flow (Execution)*

!!! tip "In Plain English: What This Chapter Covers"
    - **Track what buyers and sellers actually paid since a real turning point** (an earnings gap, IPO, or breakout), instead of trusting arbitrary 50-day calendar averages.
    - **Wait for proof before risking capital** by treating anchored cost-basis lines as alert zones—entering only when price coils tight and momentum flips back in your favor.
    - **Ride winners without giving back big gains** by layering stops up each new acceleration point and spotting when a vertical run is out of fuel.

---

## Core Thesis

Suppose a quiet coffee shop changes owners on July 1st, and the new roaster triples traffic. To gauge what new regulars consider fair value, would you average the last 50 calendar days—including three slow weeks under the old owner? Of course not. You measure from July 1st forward, weighting each price by cups sold.

Rolling averages (`SMA`, `EMA`, even `VWMA`) make that exact error on stock charts: every morning they drop the oldest bar regardless of *when* a company shocked Wall Street or broke out. In [Chapter 1](01-auction-process-mgi.md#framework-synthesis), we saw funds benchmark single-day orders against **Volume-Weighted Average Price (`VWAP`)**, where every share gets one vote. In reality, funds slice orders across weeks—an ITG study of 243,772 parent orders averaged **55 child fills** apiece—to minimize **Market Impact Cost (`MIC`)**.

To track those multi-week footprints, Brian Shannon (*Maximum Trading Gains with Anchored VWAP*) and Andrew Coles & David G. Hawkins (*MIDAS Technical Analysis*, built on Paul Levine's 1995 MIDAS system) anchor VWAP to the catalyst that shifted psychology. Like Dollar-Cost Averaging—where investing \$1,000 monthly buys *more shares* at lows and *fewer* at highs—true cost basis is weighted by **volume**, not calendar days. Above an event anchor, buyers are profitable and defend turf; below it, trapped longs sell to break even.

For swing traders hunting [Stage 2 leaders](02-four-stages-wyckoff-cycles.md#framework-synthesis) with strong [Relative Strength](05-sector-rotation-relative-strength.md#framework-synthesis), anchoring VWAP replaces arbitrary calendar lines with real institutional supply and demand.

---

## Framework Synthesis

### 1. Anchored VWAP vs. MIDAS Mathematics (And Why Curves Are Zones)

Rolling averages always lag more as their window widens. **Anchored VWAP (`AVWAP`)** starts at one meaningful "zero point" and accumulates `Price × Volume` forward—barely budging in quiet chop, then **speeding up** sharply whenever heavy volume hits at a new price tier.

While Shannon's **AVWAP** and Levine's **MIDAS Support/Resistance (`S/R`) Curves** share the same foundation, they differ on two inputs that our playbook unifies:

- **Price Input & Launch-Bar Subtraction:** Shannon uses `OHLC/4` and *includes* the anchor bar; Levine used `(H+L)/2` and *subtracted* the launch bar's volume ($d = V_n - V_s$) to strip out the dying prior trend; Hawkins feeds `Low` into support ($S$) and `High` into resistance ($R$) curves so wicks kiss the line cleanly.
- **Desk Resolution (Curves Are Zones):** Use **`OHLC/4` (or `HLC/3`) inclusively** for standard daily/weekly anchors. **Exclude the opening/launch bar** only on Day-1 IPOs and huge climax/gap bars where one giant print pins the line flat. Always treat curves as **zones**: minor pokes (**price porosity**) and bounces hovering above a line (**price suspension / levitation**) are normal range artifacts.

| Tool | Weighting Method | Bar Price Input | Launch Bar Handling | Primary Stock Swing Edge |
|---|---|---|---|---|
| **Standard Intraday VWAP** | Resets daily at 9:30 a.m. | Typical (`HLC/3`) or tick | Included | Gauges intraday fair value & Day-2 continuation |
| **Shannon AVWAP** | Cumulative from chosen catalyst | `OHLC/4` | Included (except Day-1 IPO Min-2) | Pinch coils, Handoffs, gaps & short-squeeze pain points |
| **Levine / Hawkins MIDAS S/R** | Displacement $d = V_n - V_s$ | `(H+L)/2` or `L`/`H` | Subtracted ($V_s$ removed) | Fractal hierarchies ($S_1 \dots S_n$), Foothills & $R_g$ down-gaps |
| **MIDAS Topfinder / Bottomfinder (`TB-F`)** | Parabolic burnout $e = d(1 - d/D)$ | `Low` (`TF`) / `High` (`BF`) | Subtracted & fitted to first pullback | Warns when a $45^\circ$–$75^\circ$ parabolic run hits its final 10% of fuel |

??? info "Show the Math: AVWAP, MIDAS Launch-Bar Subtraction & TB-F Burnout Equations"
    **1. Standard Anchored VWAP (Shannon):** From anchor bar $s$ to bar $t$ with $P_i = \frac{O_i + H_i + L_i + C_i}{4}$ and volume $V_i$:

    $$
    \text{AVWAP}_t = \frac{\sum_{i=s}^{t} (P_i \times V_i)}{\sum_{i=s}^{t} V_i}
    $$

    **2. Levine's MIDAS S/R Equation (Launch-Bar Subtraction):** With cumulative volume $V_k$, cumulative dollar-volume $Y_k = \sum_{i=1}^{k} (P_i \times V_i^{\text{bar}})$ using $P_i = \frac{H_i + L_i}{2}$ (or Hawkins' $L_i$ / $H_i$), and displacement $d = V_n - V_s$:

    $$
    \text{MIDAS}_n = \frac{Y_n - Y_s}{V_n - V_s} = \frac{Y_n - Y_s}{d}
    $$

    **3. MIDAS Topfinder / Bottomfinder (`TB-F`) Burnout:** For parabolic runs that refuse to touch $S_1$, Levine replaced $d$ with parabolic lookback $e$ tied to projected volume "fuel" $D$:

    $$
    e = d\left(1 - \frac{d}{D}\right)
    $$

    Early on ($d \ll D$), $e \approx d$ (`TB-F` hugs $S_1$); at midpoint ($d = D/2$), $e = D/4$; as $d \to D$, $e \to 0$ and the curve collapses onto price, signaling fuel exhaustion. (As $D \to \infty$, `TB-F` reduces to $S_1$.)

??? info "Under the Hood: Porosity, Suspension, Equivolume & Fractal Dimension (`FDI`)"
    - **Porosity vs. Suspension:** `(H+L)/2` curves let candle tails poke past support (**Price Porosity**); `Low` curves fix bottom pokes yet cause shallow dips to hover above the line (**Price Suspension / Levitation**). Fixes: step up one timeframe, anchor the **Left Side** of flat bases, treat the `Average`-to-`Low`/`High` band as a **reversal window**, or confirm with `OBV` divergence.
    - **Equivolume & `FDI`:** Richard Arms' **Equivolume / Candlevolume** scales bar width by volume so MIDAS curves plot smoothly (fit `TB-F` to the box's *lower-right corner*). From H. E. Hurst's `R/S` analysis, random walks have Hurst $H = 0.5$ (fractal dimension $2 - H = 1.50$) and chop scores $> 1.50$; `TB-F` requires persistent acceleration with **`FDI` $\le 1.40$**.

---

### 2. Anchor Selection Taxonomy & The Polarity Flip ("Tap and Crap")

Do not anchor VWAP to random dates just to make a line touch yesterday's low. Anchor only where **institutional memory** actually reset—separating **Structural Anchors** (event-driven swings) from **Benchmark Anchors** (institutional clocks).

- **Desk Resolution on Calendar Anchors:** Shannon monitors Daily Open, Week-to-Date (`WTD`), Month-to-Date (`MTD`), Quarter-to-Date (`QTD`), and Year-to-Date (`YTD`) VWAPs because fund managers are evaluated against them. Coles rejects time-open anchors unless they coincide with a swing extreme. **Our unified rule:** Trade off **Structural Anchors**, and keep **Benchmark Anchors (`WTD`–`YTD`)** as a clean background gauge of institutional accumulation or distribution.

| Anchor Family | Specific Chart Trigger | Why Institutions Care | Daily / Weekly Stock Action |
|---|---|---|---|
| **1. Volume Shock ($\ge 1.5\times$)** | Breakout or breakdown day on $\ge 1.5\times$ 50-day avg. volume | Heavy volume creates strong cost-basis memory | Watch first pullback to defend (or reject) the shock AVWAP |
| **2. Fundamental Catalyst** | Earnings, FOMC/CPI, FDA, M&A | Resets valuation; post-news price beats headlines | Anchor to catalyst bar; stay out if price holds below it |
| **3. Swing Extremes, Left-Side & $R_g$** | Major swings; **Left Side** of flat/double bases; **$R_g$** bar before down-gap | Tracks committed buyers or trapped supply | Use **Highest $R$ / Lowest $S$** for multi-year extremes; avoid longs below $R_g$ |
| **4. Day-1 IPO ("Zero Point")** | **Minute-2** on IPO Day 1; **Day-1 bar** ($S$ & $R$) for years | Strips Day-1 opening print distortion; marks birth basis | Never hold below IPO AVWAP; watch IPO $S$/$R$ retests years later |
| **5. Calendar Benchmarks** | `WTD` (Mon), `MTD`, `QTD`, `YTD` (Jan 2) | Fund managers are paid relative to period cost basis | Read background trend bias; do not buy blind touches |

**Polarity Flip ("Tap and Crap"):** Buy at \$50.00, watch price drop to \$44.00, and you pray to break even at \$50.00. Once price breaks below a rising AVWAP, bounces back to that line hit trapped longs selling even plus aggressive shorts—Shannon's **"AVWAP Tap and Crap"** (**"Thump and Dump"**). Reclaiming a falling resistance AVWAP flips trapped shorts into forced buyers, turning ceiling into floor (**"AVWAP Tap and Snap"** / **"Kiss and Run"**). **Repeated-Test Decay:** On the **3rd or 4th test** of the same AVWAP with shrinking bounces, tighten stops—the level is eroding.

---

### 3. Entries, The AVWAP Pinch & AVWAP Handoffs (Plus Foothill & TB-F)

- **Desk Resolution — Option A vs. Option B:** Coles enters on reversal candles *at* the touch (**Option A**); Shannon waits **3–5 bars** for momentum away (**Option B**—"buy strength after the dip, short weakness after the rip"). **Our unified rule:** Treat an AVWAP/MIDAS touch as an **alert zone**. Drop one timeframe lower and buy only when price reclaims micro-VWAP or breaks a tight reversal bar high, setting stops beneath the **most recent relevant higher-low**. Always set/adjust stops **after the opening 5 minutes** using the **first 5-minute low** buffer to dodge opening stop-hunts.

#### Multi-Timeframe Alignment: `50-DMA`, `5-DMA` & `D = LT`

Below a falling **50-day moving average (`50-DMA`)**, a stock is *"guilty until proven innocent"*—skip long dips. Above a rising `50-DMA` (*"innocent until proven guilty"*), drop to a **65m** (30-period MA) or **30m** (65-period MA) chart plotting the **5-day moving average (`5-DMA`)** ($5 \times 390 = 1{,}950$ min) and buy only when the `5-DMA` turns up in sync. This pairs Hawkins' **Triple Screen** (Weekly $\to$ Daily $\to$ 65m) with Coles' **`D = LT` ("Displacement equals Lower Timeframe")**: when price rockets far from a daily curve, drop one timeframe lower to map tighter sub-curves.

```mermaid
flowchart TD
    A["1. Anchor Selection (Shock, Gap, Swing, IPO)"] --> B{"2. Check Stage 2 & MTF Alignment"}
    B -->|"Pinch Coil (Converging AVWAPs)"| C["Wait Outside Coil; Set Breakout Alert"]
    B -->|"Trending (Handoff Acceleration)"| D["Alert at Latest Handoff / S Curve Zone"]
    C --> E["3. Option B Trigger (3-5 Bar Momentum Reclaim)"]
    D --> E
    E --> F["4. Stop Below Higher-Low (5-Min Buffer); Trail Handoffs / TB-F 90%"]
```

#### The AVWAP Pinch (Compression Before Expansion)

Like water backing up behind a narrowing dam, an **AVWAP Pinch** forms when price gets squeezed between a longer-term AVWAP from a major swing low (or high) and a newer counter-trend AVWAP from the pullback peak (or trough). Ranges and volume contract inside the coil ([VCP](07-high-probability-entries.md#framework-synthesis) setups often nest right inside a Pinch) until price bursts out.

!!! example "On the Chart: The AVWAP Pinch (Coil Before Expansion)"
    Software leader **APEX** trends above a rising 50-DMA at **\$48.00**. It rallies from a **\$40.00** base low (**green support AVWAP**) to **\$60.00**, then pulls back for three weeks (**red resistance AVWAP** from **\$60.00**).

    As APEX coils between the rising green AVWAP (**\$51.50**) and falling red AVWAP (**\$53.00**), **you do not buy inside the Pinch**—Pinches can break down if catalysts sour. Instead, set an alert at **\$53.00**. When APEX clears the red AVWAP on $1.6\times$ volume, holds a higher-low at **\$51.50**, and triggers an **Option B** higher-high at **\$53.50**, you buy **500 shares at \$53.50** with a **\$2.00** stop at **\$51.50** (**\$1,000** = $1R$). Shannon's **AVWAP Cross Purchase** gets you in **\$6.50 cheaper** than waiting for a traditional **\$60.00** breakout, with a far tighter stop.

<figure class="ctp-chart" markdown>
  ![APEX Anchored VWAP Pinch and Option B Breakout](../assets/charts/ch06_avwap_pinch.svg){ loading=lazy }
  <figcaption><strong>Figure 6.1 — The AVWAP Pinch:</strong> Support AVWAP anchored to the \$40.00 base low and resistance AVWAP anchored to the \$60.00 swing high compress price before Option B clears \$53.50 on 1.6x volume. Click to expand.</figcaption>
</figure>

#### AVWAP Handoffs, MIDAS Hierarchies & The Foothill Pattern

Trends surge, pause, and accelerate like a relay team passing the baton. Anchor a new curve at each acceleration bounce off the prior curve—Shannon's **AVWAP Handoff (Layering)** and Hawkins' **MIDAS Hierarchy ($S_1 \dots S_n$)**. Often an explosive run begins from Levine's **Foothill Pattern**: quiet, tight bounces along an initial support curve ($S_{\text{foothill}}$) beneath a descending $R_{\text{foothill}}$ before breaking out. Most trends print **3 to 4 Handoff layers** before snapping.

!!! example "On the Chart: AVWAP Handoffs & The MIDAS Foothill Pattern"
    **VOLT** spends five weeks bouncing three times along its **\$28.00** support curve ($S_{\text{foothill}}$) below resistance ($R_{\text{foothill}}$)—a textbook **Foothill Pattern**. On the breakout above **\$30.00**, you buy **400 shares at \$30.50** with a stop at **\$28.00** (**\$2.50** risk = **\$1,000** or $1R$), anchoring $S_1$ at **\$28.00**.

    1. **Handoff $S_2$:** VOLT rallies to **\$42.00**, bounces sharply off $S_1$ at **\$38.00**, and hits new highs. Anchor **$S_2$ at \$38.00** and raise your stop to **\$37.50**.
    2. **Handoff $S_3$:** VOLT surges to **\$55.00**, bounces off $S_2$ at **\$50.00**, and reaches **\$64.00**. Anchor **$S_3$ at \$50.00** and trail remaining shares beneath $S_3$ (or stagger exits across $S_3$ and $S_2$).
    3. **Clean Exit:** When VOLT closes below $S_3$ at **\$56.50**, you lock in **+\$26.00/share** (**+\$10.4R**) instead of giving back gains to $S_1$ near **\$41.00** ([Chapter 10](10-position-sizing-pyramiding-management.md#framework-synthesis)).

<figure class="ctp-chart" markdown>
  ![VOLT MIDAS Foothill Pattern and AVWAP Handoffs](../assets/charts/ch06_avwap_handoffs_foothill.svg){ loading=lazy }
  <figcaption><strong>Figure 6.2 — MIDAS Foothill &amp; AVWAP Handoffs ($S_1 \to S_3$):</strong> Anchoring new VWAP layers at each structural bounce (\$28.00 → \$38.00 → \$50.00) tightens trailing protection so closing below $S_3$ at \$56.50 locks +10.4R. Click to expand.</figcaption>
</figure>

#### Parabolic Warning: MIDAS Topfinder (`TB-F`) Exhaustion

When a Stage 2 leader goes vertical at **$45^\circ$–$75^\circ$** without touching $S_1$, fitting a **Topfinder (`TB-F`)** curve ($e = d(1 - d/D)$) to its first small ($n-1$ degree) pullback estimates remaining cumulative volume "fuel" $D$.

- **Desk Resolution on `TB-F`:** Levine required prior displacement from $S_1/R_1$; Coles uses a **$45^\circ$–$75^\circ$ slope and `FDI` $\le 1.4$**; Hawkins warns **Bottomfinders fail on one-third of equity downtrends** due to panic up-thrusts, and fitting oversized $n$-th pullbacks corrupts $D$. **Our unified rule:** Never use `TB-F` to catch falling knives. Use **`TB-F` strictly as a parabolic Topfinder warning**—at **90% of $D$** (final 10%), expect volatility or an **Overhead Consolidation**, drop one timeframe lower, trim partials, and tighten stops under the nearest Handoff.

---

### 4. Multi-Day Momentum, Gaps, IPOs & Short Squeezes

#### The Four Gap Archetypes & Day-2 Entries

1. **Common Gaps:** Routine imbalances inside a range that fill within days; trade only with the Stage 2/4 trend.
2. **Breakaway Gaps:** High-volume escapes from Stage 1/3 bases that **rarely fill**; anchor AVWAP to the gap and buy the Day 2–5 reclaim instead of waiting for a fill.
3. **Continuation (Measuring) Gaps:** Mid-trend gaps near the move's midpoint (\$160 breakaway to \$210 continuation implies $\ge$ \$260, though trailing stops beat targets).
4. **Exhaustion Gaps:** Late-stage "good news" gaps that immediately reverse weak as institutions sell into FOMO demand.

*Day 2–3 Tactic:* Missed Day 1? Let profit-takers and market makers create a morning shakeout, then buy once price holds **above Day-1 AVWAP** and reclaims **Day-2 VWAP**—entering *ahead* of "red-to-green" buyers. Skip daily-gapping **ADRs**, **commodity ETFs**, and **ex-dividend gaps**.

#### Day-1 IPO Minute-2 & Structural Short Squeezes (`SIR` $\ge 5$)

With zero 50-DMA history, an IPO's birth bar is the purest anchor on Wall Street. On **Day 1**, anchor an intraday AVWAP at **Minute 2** to strip out the giant opening auction print; from **Day 2 onward**, keep both **IPO $S$ and $R$** plotted on daily/weekly charts for years.

For short squeezes, separate fleeting Stage 4 **Knee-Jerk Squeezes** from **Structural Short Squeezes**, which require four conditions: (1) a **Stage 2 uptrend** above a rising `50-DMA` (ideally near highs); (2) **`SIR` $\ge 5$ Days to Cover** ($\text{Short Interest} \div \text{ADV}$) with rising short interest; (3) **few hedging vehicles** (options/convertibles); and (4) price trading **above the short-buildup AVWAP ("pain point")**, putting shorts underwater and fueling double demand.

!!! example "On the Chart: IPO Minute-2 & Structural Short Squeeze (`SIR` $\ge 5$)"
    - **IPO Minute-2 (`NOVA`):** Cloud IPO **NOVA** opens at **\$25.00** on a 4M-share opening print that pins 1-minute VWAP near **\$25.20** while price surges to **\$28.00**. Anchoring at **Minute 2** tracks real post-open buyers; when NOVA dips to **\$27.00** at 10:15 a.m., you buy the 3-bar reclaim at **\$27.30** with a **\$26.40** stop. From Day 2 on, switch to the full Day-1 IPO anchor.
    - **Structural Short Squeeze (`BLITZ`):** Biotech **BLITZ** coils between **\$38.00** and **\$42.00** while short interest climbs from 2M to **12M shares** on 2M ADV (**`SIR` = 6.0 days**). Anchoring AVWAP across that buildup puts shorts' **pain-point cost basis at \$40.00**. When BLITZ gaps to **\$43.00** on Phase 3 news and holds above the gap AVWAP on Day 2, buying the reclaim at **\$43.50** with a **\$41.50** stop (**\$2.00** risk = $1R$) rides forced covering to **\$58.00** ([Chapter 7](07-high-probability-entries.md#framework-synthesis), [Chapter 8](08-trading-both-sides.md#framework-synthesis)).

---

## Practical Rules & Checklists

- [ ] **Enforce Top-Down MTF Alignment:** Buy only above a rising daily **50-DMA** ("innocent until proven guilty") when the **65m or 30m 5-DMA** turns up in sync.
- [ ] **Use Valid Institutional Anchors:** Anchor only to **$\ge 1.5\times$ volume shocks**, **earnings/macro catalysts**, **swing extremes / Left-Side edges** (or **$R_g$** pre-down-gap), **Breakaway/Continuation gaps**, **Day-1 IPO Minute-2** (then Day-1 $S$/$R$), or **`WTD`–`YTD`** background benchmarks.
- [ ] **Stay Out of the Pinch:** Never buy inside converging AVWAPs; set an alert at the opposing curve and enter only on a higher-high (or lower-low) break out.
- [ ] **Trigger on Option B + 5-Minute Buffer:** Treat touches as alerts; enter after **3–5 bars** of momentum away from the zone and set stops **after the first 5 minutes** beneath the most recent higher-low.
- [ ] **Trail Handoffs & Count Tests:** Layer new anchors at each bounce acceleration; tighten stops by the **3rd–4th test** of a flat AVWAP or when **`TB-F`** hits **90% of $D$**.
- [ ] **Require `SIR` $\ge 5$ & Pain-Point AVWAP:** Hunt squeezes only in Stage 2 stocks with **`SIR` $\ge 5$**, rising short interest, and price above shorts' accumulation AVWAP.

---

## Common Pitfalls

1. **Expecting the 3rd–4th Touch to Hold:** Repeated tests without strong bounces drain demand/supply. *Fix:* Tighten stops by test three.
2. **Curve-Fitting Anchors & Buying Inside a Pinch:** Random start dates and premature Pinch entries invite whipsaws. *Fix:* Anchor to objective catalysts and wait for the break.
3. **Buying Dips in Stage 4 Downtrends:** Stocks below a falling 50-DMA and $R_g$ gap curve are broken, not cheap. *Fix:* Stay out until price reclaims dominant resistance AVWAP.
4. **Getting Hunted at 9:31 a.m. or Trading Daily-Gapping Tickers:** Opening noise triggers rigid stops, while **ADRs**, **commodity ETFs**, and **dividend gaps** break anchor logic. *Fix:* Use the **5-minute low** buffer on liquid U.S. stocks.
5. **Misreading Porosity or Misusing `TB-F` Bottomfinders:** Minor wick pokes (**porosity**) are normal, while Bottomfinders fail on **1/3 of equity crashes** (and oversized $n$-th pullback fits fail completely). *Fix:* Check one timeframe higher and restrict `TB-F` to parabolic Topfinder warnings.

---

## Key Takeaways

- **Anchor to institutional memory, not calendars:** Start VWAP at $\ge 1.5\times$ shocks, earnings gaps, swings, and IPOs to track real dollar-weighted cost basis.
- **Broken levels flip polarity ("Tap and Crap" / "Tap and Snap"):** Trapped traders create breakeven walls until **3–4 repeated tests** exhaust the level.
- **Touches are alerts, not triggers:** Enter on **Option B** momentum (3–5 bars away) aligned with the **`50-DMA` + `5-DMA`**, protected by a post-open **5-minute low** buffer.
- **Pinches launch trends; Handoffs protect them:** Trade breakouts from converging coils, trail stops up layered **Handoffs**, and heed **`TB-F`** only in the final 10% of parabolic runs.
- **Trade gaps and squeezes with structure:** Use Day 2–3 AVWAP reclaims on **Breakaway/Continuation gaps**, **Minute-2** on Day-1 IPOs, and **`SIR` $\ge 5$** above shorts' pain-point AVWAP.

---

### Continue the Playbook

- Review single-day VWAP and Value Area basics in [Chapter 1: The Auction Process & Market-Generated Information](01-auction-process-mgi.md#framework-synthesis).
- Pair AVWAP setups with Stage 2 structure in [Chapter 2: The Four Stages & Wyckoff Cycles](02-four-stages-wyckoff-cycles.md#framework-synthesis).
- Execute Pinch, VCP, Pocket Pivot, and Buyable Gap-Up entries in [Chapter 7: High-Probability Entries](07-high-probability-entries.md#framework-synthesis) and Stage 3/4 shorts in [Chapter 8: Trading Both Sides](08-trading-both-sides.md#framework-synthesis).
- Scale and trail stops across Handoff layers in [Chapter 10: Position Sizing, Pyramiding & Active Trade Management](10-position-sizing-pyramiding-management.md#framework-synthesis), or check definitions in the [Plain-English Glossary](../glossary.md).
