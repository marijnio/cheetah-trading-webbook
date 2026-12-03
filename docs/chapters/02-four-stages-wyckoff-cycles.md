# Chapter 2: The Four Stages & Wyckoff Cycles

*Part I: Market Structure & The Macro Cycle*

!!! tip "In Plain English: What This Chapter Covers"
    - **Tell a genuine bargain from a falling piano**, so you stop buying "cheap" downtrending stocks or locking cash in sleepy sideways chop.
    - **Spot when big institutions finish loading up**, combining weekly/daily moving averages with inside-the-base price and volume clues right before trends launch.
    - **Recognize when a winner is running out of gas**, protecting your gains before glowing news headlines turn into a brutal crash.

---

## Core Thesis

Walk past a shop with a "40% Off Everything" banner and you feel tempted to grab a deal. Walk past two weeks later and see "70% Off—Lease Terminated" on the glass, and you understand why it was cheap. Stock buyers make that exact mistake weekly: a former darling falls from \$80 to \$45, looks "on sale" against its old peak, and keeps sliding to \$20 because institutions already see the business cracking.

In [Chapter 1](01-auction-process-mgi.md#framework-synthesis), we saw that stocks spend **70%–80% of the time sideways in balance** and **20%–30% trending in imbalance**. Those boxes and trend legs follow one continuous four-part cycle: institutions quietly accumulate shares (**Stage 1 / Accumulation**), ride the uptrend (**Stage 2 / Markup**), sell into excited latecomers (**Stage 3 / Distribution**), and step aside as price collapses (**Stage 4 / Markdown**).

Two traditions map this same lifecycle from complementary angles. **Stan Weinstein** (*Secrets for Profiting in Bull and Bear Markets*) and **Mark Minervini** (*Trade Like a Stock Market Wizard*) track the macro tide with moving averages (**4-Stage Cycle** and **Stage 2 Trend Template**). **Richard Wyckoff**—modernized by **David H. Weis** (*Trades About to Happen*) and **Rubén Villahermosa Chaves** (*Wyckoff 2.0*)—reads inside every range via **Phases A–E** and bar-by-bar volume (see the [Plain-English Glossary](../glossary.md)). Because funds act **months before reported earnings turn**, unifying both prevents dead-money Stage 1 traps and brutal Stage 4 holds.

---

## Framework Synthesis

### 1. The Macro Life Cycle: Four Stages Meet Accumulation–Distribution

Think of a stock's cycle like climbing a mountain. You pack gear in the flatlands (**Stage 1**), hike up the left ridge pausing at base camps to catch your breath (**Stage 2**), mill around a crowded summit (**Stage 3**), and slide fast down the icy cliff (**Stage 4**).

To keep all authors aligned, this playbook uses one standardized mapping:

- **Stage 1 = Accumulation:** After a sharp decline, selling exhausts itself and price moves sideways around a flattening moving average as institutions absorb shares.
- **Stage 2 = Markup:** Demand breaks resistance on heavy volume. Moving averages stack upward as earnings accelerate and funds accumulate. *(Minervini calls Stage 2 "Advancing: Accumulation" because institutions keep adding; our playbook reserves "Accumulation" for Stage 1 bases and "Markup" for Stage 2 trends.)*
- **Stage 3 = Distribution:** Momentum stalls into choppy, high-volume swings as early buyers sell into glowing news and the moving average flattens.
- **Stage 4 = Markdown:** Support breaks and price stair-steps down under a falling moving average—often on light volume, as stocks *"fall of their own weight."*

```mermaid
stateDiagram-v2
    state "Stage 1: Accumulation (Phases A-C)" as S1
    state "Stage 2: Markup (Phases D-E, Bases 1-3)" as S2
    state "Stage 3: Distribution (Bases 4-5 / Churn)" as S3
    state "Stage 4: Markdown (Decline / Capitulation)" as S4
    [*] --> S1
    S1 --> S2 : "SOS Breakout (>= 2x Vol)"
    S2 --> S3 : "30-wk SMA Flattens / Churn"
    S3 --> S4 : "SOW Breakdown Below Ice"
    S1 --> S4 : "Failed Accumulation (BUEC Fails)"
    S4 --> S1 : "SC + AR Stops Downtrend"
```

#### Base Counting, Virgin Territory, and Pullback Odds

Imagine two runners leaving town: one hits open highway, while the other fights through six crowded intersections. **Stan Weinstein** checks **2.5 to 10 years** of chart history before buying any breakout. Prior congestion creates **overhead supply** from trapped buyers eager to "get out even." A stock breaking to multi-year or all-time highs enters **Virgin Territory**—zero trapped sellers overhead, fueling explosive runs.

During Stage 2, stocks pause every few months in 5-to-26-week **re-accumulation bases**. **Mark Minervini** (crediting William O'Neil and David Ryan) tracks trend maturity via **Base Counting**:

- **Bases 1–2 (Prime):** Fresh off a Stage 1 turn or market correction; institutional buying is early.
- **Base 3 (Tradable):** Well recognized, yet strong earnings and sector leadership still fuel solid runs.
- **Bases 4–5 (Failure-Prone):** Crowded and obvious. Swings widen, breakouts fail abruptly, and the stock rolls into **Stage 3** or a blow-off top.

**Pullback Odds Rule:** Roughly **80% of initial Stage 1 → 2 breakouts** pull back to test the breakout line on light volume, whereas **under 50% of Stage 2 continuation breakouts** ever look back. Buy **50%** on an initial Stage 1 → 2 break (adding **50%** on the calm retest), and buy **100%** on Base 1–3 continuation breaks above a rising 30-week SMA.

!!! example "On the Chart: Full Four-Stage Cycle & Base Counting in APEX"
    Software stock **APEX** drops from **\$80.00 to \$40.00** in Stage 4 beneath a falling 30-week SMA.

    1. **Stage 1 (Accumulation):** For five months, APEX ranges between **\$38.00 and \$46.00** while the 30-week SMA flattens near \$43.00. Earnings look dull; you stay in cash.
    2. **Stage 1 → 2 Breakout (Base 1):** APEX clears **\$46.00** on **2.4×** 4-week avg volume into Virgin Territory. A buy-stop fills **100 shares at \$46.20** (stop **\$41.80** under the right-side pivot and \$42). Two weeks later, APEX retests **\$46.40** on half volume; you add **100 shares**.
    3. **Stage 2 (Bases 2–3):** APEX pauses at **\$60–\$66** (Base 2) and **\$78–\$86** (Base 3) above its rising 30-week SMA as you trail stops beneath each higher low and the SMA.
    4. **Stage 3 (Base 4 Churn) → Stage 4:** At **\$100–\$114**, earnings look terrific, yet APEX whips violently on heavy volume as the 30-week SMA flattens at \$103.00. You raise your stop to **\$99.80** (above the flat SMA, under range support) and exit when \$100 cracks—avoiding the Stage 4 slide to \$58.00.

<figure class="ctp-chart" markdown>
  ![APEX Four-Stage Cycle and Base Counting](../assets/charts/ch02_four_stages_base_counting.svg){ loading=lazy }
  <figcaption><strong>Figure 2.1 — Four-Stage Cycle &amp; Base Counting:</strong> Weekly HLC chart tracing APEX from Stage 4 through Stage 1 accumulation (\$38–\$46), Stage 2 Bases 1–3 above the rising 30-week SMA, and Stage 3 Base 4 churn before breakdown. Click to expand.</figcaption>
</figure>

---

### 2. Inside the Trading Range: Wyckoff Phases A–E as a Functional State Machine

To reverse a freight train, five physical steps occur in order: apply the brakes, load new cargo, check that sellers are gone, pull out of the yard, and cruise. That is **Wyckoff Phases A–E**, codified by **Rubén Villahermosa Chaves** (*Wyckoff 2.0*). Meanwhile, **David H. Weis** (*Trades About to Happen*) cautions against treating schematics as rigid *"cookie prints."*

**Unified Resolution:** Treat Phases A–E as a **5-step functional state machine**, verified objectively by Weis's three chart facts—**bar range, closing position, and volume**—against support/resistance lines (*"the story of the lines"*):

1. **Phase A — Stop the Trend:** Panic selling (**Selling Climax / `SC`**) hits bids, triggering a bounce (**Automatic Rally / `AR`**) and retest (**Secondary Test / `ST`**) that frame the box. *(Tops use `BC`, `AR`, `ST`.)*
2. **Phase B — Build Cause:** Institutions absorb supply. **Volume Divergence:** Villahermosa prefers shrinking Phase B volume (vs. heavy churn in distribution), while Weinstein finds left-side Stage 1 volume often erratic. *Desk Rule:* Ignore noisy **left-side** volume; demand **supply dry-up on the right-side pivot** before breakout.
3. **Phase C — Test Opposition:** Big players probe below support (**Spring**) or above resistance (**`UTAD`**) to sweep stops. In strong accumulation, price turns early from a higher low (**`LPS`**)—what Villahermosa calls a **Structural Failure** (failing to revisit the opposite wall proves buyer control).
4. **Phase D — Break & Confirm:** Wide, strong-closing up bars on heavy volume (**`SOSbar`**) break the ceiling (**Creek** / **Jump Across the Creek / `JAC`**), then calmly retest it on light volume (**`BUEC`**). *(In distribution, a **`SOWbar`** breaks **Ice** and fails on a weak **`LPSY`**.)*
5. **Phase E — Trend:** Price leaves the box cleanly into Stage 2 stair-steps.

??? info "Under the Hood: Complete Wyckoff Phase A–E Event & Structure Reference"
    Focus on the **function** (Stop → Cause → Test → Break → Trend) rather than textbook symmetry:

    | Event / Concept | Accumulation | Distribution | Key Visual & Volume Clue |
    |---|---|---|---|
    | **Preliminary (`PS` / `PSY`)** | First buyers slow drop | Early sellers slow rally | Brief pause before climax |
    | **Climax (`SC` / `BC`)** | Panic washout floor | Euphoric blow-off peak | Wide bars, huge volume, closes off extreme |
    | **Automatic (`AR`)** | Short-covering snap-back | First sharp drop | Sets opposite box boundary |
    | **Secondary Test (`ST`)** | Retests `SC` zone | Retests `BC` zone | Confirms stop; narrower spread/vol |
    | **Phase B Probes (`UA` / `mSOW`)** | `UA` peeks over ceiling | `mSOW` probes floor | Early clue of urgency |
    | **Phase C Shakeout (`Spring` / `UTAD`)** | Fake break below floor | Fake break above ceiling | Sweeps stops; snaps back inside |
    | **Last Point (`LPS` / `LPSY`)** | Higher-low pivot | Lower-high bounce | **Structural Failure** of losing side |
    | **Breakout (`SOSbar` / `SOWbar`)** | Wide green, top-third close | Wide red, bottom-third close | High volume confirms initiative |
    | **Retest (`BUEC` / `LPSY`)** | Calm dip to **Creek** | Weak bounce to **Ice** | Low volume + tight bars = confirmation |
    | **Sloping Boxes & `SOT`** | Rising = strong; falling = weak | Falling = weak; rising = sneaky | **Shortening of the Thrust (`SOT`)**: shrinking distance between extremes warns of exhaustion |

#### Springs, Upthrusts, Absorption, and Hinges

**David Weis** distills inside-the-box reading to four repeatable daily/weekly stock clues:

1. **Springs (Depth & Retest):** A Spring is a brief washout **$\le 10\%$–$15\%$** below support (never a 50%+ crash). Low-volume Springs show supply is spent; high-volume Springs closing off the low show **absorption** and typically trigger a calm **Secondary Test**. A deep washout ending a multi-year box is a **Terminal Shakeout**.
2. **Upthrusts & Context:** A failed breakout above resistance is an **Upthrust**. Trend context rules: **Springs work in Stage 1/2 uptrends**, while Stage 4 downtrends turn Springs into *"a bottom picker's nightmare."* Upthrusts work in Stage 3/4 tops and fail in strong Stage 2 runs.
3. **Absorption ("Battering Ram" vs. "Bag-Holding"):** Buyers absorbing overhead supply build rising lows while threatening red bars fail to follow through—like a **battering ram** at a gate. Sellers absorbing buyers at support (**bag-holding**) pin price to the floor before breakdown.
4. **Hinges & Narrow Ranges:** Wyckoff's **Hinge**—codified by **Toby Crabel** as **`2Bar NR`, `3Bar NR`**, and **`ID/NR4`**—marks tight volatility compression right before an explosive swing.

!!! example "On the Chart: Genuine Spring & BUEC vs. Failed Accumulation in KOVA"
    Medical-device stock **KOVA** bases four months between **\$38.00 (support)** and **\$46.00 (Creek)**.

    - **Scenario A — Genuine Accumulation & `BUEC`:** KOVA dips under \$38.00 to **\$36.20** (**4.7%** undercut), reverses to close at **\$38.40** (**Spring**), and drifts to **\$38.30** on a tight **ID/NR4 Hinge** with 40% lower volume (**Secondary Test**). Next week, KOVA breaks **\$46.00** on **2.3× volume** closing at **\$47.50** (**`SOSbar` / `JAC`**), then calmly retests **\$46.10** on light volume (**`BUEC`**) before doubling.
    - **Scenario B — Failed Accumulation:** Same **\$36.20** Spring and **\$47.20** pop—*but* on the **`BUEC`** retest at **\$46.00**, heavy red bars slice straight back through **\$45.00** to **\$40.00** on surging volume. Under Villahermosa's **Failed Accumulation** rule, larger sellers overwhelmed the `BUEC`. Exit immediately.

<figure class="ctp-chart" markdown>
  ![KOVA Wyckoff Phases A-E Spring and BUEC](../assets/charts/ch02_wyckoff_spring_buec.svg){ loading=lazy }
  <figcaption><strong>Figure 2.2 — Wyckoff Phases A–E (Spring &amp; BUEC):</strong> Phase A stops the slide (`SC` + `AR` + `ST`), Phase C undercuts \$38.00 to \$36.20 (`Spring` + dry `ID/NR4 ST`), and Phase D breaks the \$46.00 Creek (`SOSbar`) with a calm `BUEC` retest. Click to expand.</figcaption>
</figure>

---

### 3. Moving-Average Alignment & Resolving Entry Timing

Moving averages act like highway guardrails—revealing whether the road climbs, flattens, or drops off a cliff:

- **Weinstein's Weekly Regime:** Uses the **30-week SMA** (~150 trading days) for major trend direction and **10-week SMA** (50 days) for active swing exits. **Never buy below a declining 30-week SMA.**
- **Minervini's Daily Precision:** Minervini found **99% of historic superperformers** traded above their **200-day SMA** and **96%** above their **50-day SMA** before their giant runs. His **8-Point Stage 2 Trend Template** requires stacked **50 > 150 > 200-day SMAs**, a rising 200-day SMA, strong Relative Strength (**`RS` $\ge 70$**), and price within 25% of 52-week highs.

??? info "Show the Math: 8-Point Stage 2 Trend Template & Weinstein Stop Rules"
    **A. Minervini's 8-Point Stage 2 Trend Template (All 8 Required for Core Momentum):**

    1. **Price $>$ 150-day (30-wk) SMA** and **Price $>$ 200-day (40-wk) SMA**.
    2. **150-day SMA $>$ 200-day SMA**.
    3. **200-day SMA rising** for $\ge 1$ month (ideally **4–5+ months**).
    4. **50-day (10-wk) SMA $>$ 150-day** and **50-day $>$ 200-day SMA**.
    5. **Price $>$ 50-day SMA**.
    6. **Price $\ge 30\%$ above 52-week low** (top leaders are often $+100\%$ to $+300\%$ off the low).
    7. **Price within $25\%$ of 52-week high**.
    8. **Relative Strength (`RS`) rank $\ge 70$** (ideally **80s–90s**; see [Chapter 5](05-sector-rotation-relative-strength.md#framework-synthesis)).

    **B. Weinstein's 30-Week SMA & Round-Number Stop Math:**

    $$\text{30-Week SMA} = \frac{\sum_{i=1}^{30} \text{Weekly Close}_i}{30}$$

    - **Buy-Stop Orders:** Enter on a Good-Til-Canceled (`GTC`) **buy-stop** just above resistance (e.g., **\$46.15** above a \$46.00 ceiling) so you buy *only* when demand proves itself.
    - **Round-Number Sell-Stops:** Tuck stops just under round numbers—whole dollars above \$20 (e.g., **\$39.85** under \$40) and half-dollars below \$20 (e.g., **\$14.35** under \$14.50).
    - **Raising Stops:** Wait until an $\ge 8\%$–$10\%$ pullback ends and price rallies back near its prior peak, *then* raise the stop beneath the **rising 30-week SMA**. Once the SMA **flattens in Stage 3**, tighten the stop *above* the SMA directly under the latest support floor.

#### Resolving the Entry-Timing Divergence by Account Sleeve

**Weis and Villahermosa** enter Phase C Springs inside Stage 1; **Weinstein** buys the Stage 1 → 2 breakout above a flat/rising 30-week SMA; **Minervini** bans Stage 1 entirely ("dead money") until 8/8 Trend Template rules pass.

**Unified Sleeve Resolution:** Split your playbook by sleeve:

- **Core Momentum Sleeve (70%–80% of risk):** Demands **8/8 Stage 2 Trend Template** (or an explosive Stage 1 → 2 breakout above a *flat/rising* 30-week SMA in an A+ sector).
- **Tactical Swing Sleeve (20%–30%):** May probe Phase C Springs or early `BUEC` pivots *only* in healthy sectors, with smaller size and tight stops beneath the Spring low ([Chapter 7](07-high-probability-entries.md#framework-synthesis)).

!!! example "On the Chart: Core Momentum vs. Tactical Swing on VELO"
    Industrial stock **VELO** bases four months between **\$38.00 and \$46.00** in a Stage 2 sector.

    - **Tactical Swing (Phase C Spring):** VELO undercuts \$38.00 to **\$36.80**, closes back at **\$38.60**, and prints an inside bar at **\$38.50**. The Tactical trader buys **100 shares at \$38.75** (stop **\$36.65**, \$210 risk).
    - **Core Momentum (Stage 2 Breakout):** Two weeks later, the 50-day SMA crosses above rising 150/200-day SMAs, and VELO clears **\$46.00** on **2.2× volume** (8/8 Template). The Core buy-stop fills at **\$46.20** (stop **\$42.80** under the right-side pivot)—skipping chop to catch the main institutional wave.

#### Unified Cross-Framework Mapping Matrix

| Wyckoff Phase | Key Events | Weinstein Stage & 30-wk SMA | Minervini Template & Base Count | Volume Signature | Allowed Stock Action |
|---|---|---|---|---|---|
| **Phase A** *(Stop)* | `PS`, `SC`, `AR`, `ST` | Late Stage 4 → Stage 1 *(SMA falling)* | Fails 8/8 *(under 200-day SMA)* | Climax spike on `SC`, calmer `ST` | **No longs.** Wait for stop. |
| **Phase B** *(Cause)* | `ST`, `UA`, `mSOW`, `Hinge` | Stage 1 Base *(SMA flattening)* | Fails Template *(flat 200-day)* | Left erratic; right tightens/dries | **Watchlist only.** Track sector & right-side pivot. |
| **Phase C** *(Test)* | `Spring`, `LPS`, or `UTAD` | Late Stage 1 *(reclaiming flat SMA)* | 5–7/8 *(50-day turning up)* | Dry Spring, or absorption + quiet `ST` | **Tactical Swing only** on Spring/`ST` in strong sector. |
| **Phase D** *(Break)* | `SOSbar`, `JAC`, `BUEC` | **Stage 1 → 2 Breakout** *(SMA flat/up)* | **8/8 Confirmed** (**Base 1**) | **$\ge 2\times$ 4-wk avg** ($\ge 1.5\times$ daily); dry `BUEC` | **Core Momentum BUY** (50% break / 50% `BUEC`). |
| **Phase E** *(Trend)* | `LPS` pivots, Re-accum. | **Stage 2 Advancing** *(above rising SMA)* | **8/8 Confirmed** (**Bases 1–3**; **4–5** risk) | Heavy up-weeks; light pullbacks | **Core Continuation Buys** (100% on Base 1–3 breaks). |
| **Top / Decline** | `BC`, `UTAD`, `SOWbar`, `LPSY` | **Stage 3 → Stage 4** *(SMA flat → down)* | **Breaks 8/8** *(biggest down bar on vol)* | Heavy churn; `SOW` breaks **Ice** | **Exit longs.** Sell half in Stage 3; all on `Ice`/SMA break ([Ch 8](08-trading-both-sides.md#framework-synthesis)). |

---

## Practical Rules & Checklists

Run this weekly and daily checklist before committing capital:

- [ ] **Filter "Forest to the Trees" First:** Confirm the market index is not in Stage 4, then select **Stage 2 sectors** (or fresh Stage 1 → 2 sector breaks) before picking stocks ([Chapter 5](05-sector-rotation-relative-strength.md#framework-synthesis)).
- [ ] **Enforce the 30-Week SMA Gate:** Never buy beneath a **declining 30-week SMA**, no matter how low the P/E ratio or glowing the story.
- [ ] **Verify 8/8 Trend Template & Base Count ($\le 3$):** Core Momentum longs require **50 > 150 > 200-day SMAs**, rising 200-day SMA, price within 25% of 52-week highs, and **Base 1–3**.
- [ ] **Check Overhead Supply ("Virgin Territory"):** Scan 2.5–10 years of history; favor **Virgin Territory** and skip heavy nearby congestion.
- [ ] **Demand Right-Side Dry-Up & Breakout Volume:** Ignore erratic left-side Stage 1 volume; require tight right-side bars (`Hinge`/`NR`) on light volume, plus **$\ge 2\times$ 4-week avg weekly volume** (**$\ge 1.5\times$ daily**) on the `SOSbar`.
- [ ] **Use Buy-Stops & Pullback Splitting:** Enter with **Buy-Stop orders** (50% on initial Stage 1 → 2 break + 50% on calm `BUEC`; 100% on Base 1–3 continuations).
- [ ] **Trail & Exit Mechanically:** Keep trailing stops beneath the rising 30-week SMA (under round numbers); tighten under range support when the SMA flattens in Stage 3, and **"shoot first, ask questions later"** on the largest high-volume drop.

---

## Common Pitfalls

1. **Buying "Cheap" Stage 1 Breakouts Under a Falling 30-Week / 200-Day SMA:** A stock drops from \$70 to \$35, bounces past \$40, yet the 30-week SMA still slopes down. *Fix:* Wait until the SMA flattens or turns up and price clears it on volume.
2. **Trusting Failed Accumulation (`Spring` + `SOS` Crashing Through `BUEC`):** Holding blindly after the `BUEC` retest slices back inside the box on heavy volume. *Fix:* Respect the latest balance shift—exit immediately when `BUEC` fails.
3. **Chasing Base 4–5 Churn or Catching "Broken Leader Syndrome":** Buying wide, late-stage bases on glowing earnings, or averaging down on former winners down 60% in Stage 4. *Fix:* Institutions exit *before* earnings crack ([Chapter 4](04-fundamental-technical-superperformance.md#framework-synthesis)). Never touch Stage 4 stars until a full Stage 1 rebuild completes.
4. **Fading Stage 4 Downtrends as "Springs":** Calling every undercut inside an ugly downtrend a Spring and stepping in front of a train. *Fix:* Trade Springs only in Stage 1 accumulation or Stage 2 uptrends.

---

## Key Takeaways

- **Stage 1–4 and Wyckoff A–E are one unified lifecycle:** moving averages define the macro tide, while Phases A–E map institutional absorption inside the base.
- **Price and volume lead earnings by months:** never ignore Stage 3 churn or Stage 4 breaks because fundamentals still look strong.
- **Separate sleeves by setup:** Core Momentum demands **8/8 Stage 2 Trend Template** (or Stage 1 → 2 break over a flat/rising 30-week SMA); Tactical Swing probes Phase C Springs only in strong sectors with tight structure stops.
- **Volume is asymmetric:** ignore noisy left-side Stage 1 volume, require tight right-side dry-up plus **$\ge 2\times$ breakout volume**, and respect Stage 4 breakdowns even on light volume.
- **Hunt Bases 1–3 in Virgin Territory:** early leaders with clean overhead air drive the biggest asymmetric gains.

---

### Continue the Playbook

- Revisit fair-value balance boxes, LVNs, and absorption in [Chapter 1: The Auction Process & Market-Generated Information](01-auction-process-mgi.md#framework-synthesis).
- Master bar-by-bar **Effort vs. Result** and **Weis Wave** volume in [Chapter 3: Institutional Footprints, Volume & VSA](03-institutional-footprints-volume-vsa.md#framework-synthesis).
- Pair Stage 2 trends with accelerating earnings in [Chapter 4: Fundamental & Technical Superperformance](04-fundamental-technical-superperformance.md#framework-synthesis) and rank leading groups in [Chapter 5: Sector Rotation & Relative Strength](05-sector-rotation-relative-strength.md#framework-synthesis).
- Execute **VCP**, **Pocket Pivot**, and **Spring** triggers in [Chapter 7: High-Probability Entries](07-high-probability-entries.md#framework-synthesis) and handle Stage 3/4 exits and shorts in [Chapter 8: Trading Both Sides](08-trading-both-sides.md#framework-synthesis).
