# GoKh — TN12
## Maximum current and closure stone at a 500 m final gap on a −10 m bed

**Date: 22 September 2026**
**Author's question; analysis by Claude. All quantities below are Claude's unless marked
"author". Nothing here has been carried into the white paper or the institutional submission.**

---

### 1. The question as put

> For the construction of the A-B-C-D dam it is decided to fill the deeper sections of the
> alignment and the spillway / ship-lock section first, and to raise the whole alignment
> simultaneously except a 500 m wide section with a bottom level at −10 m. At the final stage
> the tide no longer overtops the alignment and passes through the 500 m opening only. A
> spillway of 700 m effective hydraulic opening and a 100 m ship lock are available, and their
> gates will be opened and closed to reduce the current. Find the maximum tidal current
> velocity over the 500 m opening, and the size of rock needed to close it, for a tidal range
> of 7 m at the face of the dam.

One premise is out of date and has been computed both ways. The **700 m effective opening**
was superseded on 5 September 2026: the adopted spillway is **1,056 m clear at a 28 m opening
(crest −24 m, soffit +4 m), 29,568 m² of flow area**. The difference does not change the
answer — see §4.

---

### 2. Answer in short

| Quantity | Value |
|---|---|
| **Maximum current through the 500 m gap** | **6.8 – 6.9 m/s, on the ebb**, at a head of 3.7–3.8 m |
| Flood-phase maximum | 6.4 m/s, at a head of 3.2 m |
| Peak discharge through the gap | ~22,500 cumecs |
| **Isbash stone, exposed (as tipped)** | **D₅₀ ≈ 2.0 m, W₅₀ ≈ 11 t** at 6.9 m/s |
| Same stone once embedded in the body | D₅₀ ≈ 1.0 m, ~1.5 t |
| **Recommended design class for the leading edge** | **D₅₀ 2.1–2.3 m, 13–18 t nominal, graded 5–25 t** |
| Upper bound if the sill runs free (choked) in the last lifts | 7.8 m/s → D₅₀ 2.5 m, ~23 t |
| Effect of opening the spillway and lock | **velocity falls from 6.91 to 6.79 m/s — 1.7%** |

**The managed opening and closing of the spillway and lock gates cannot reduce the current in
the gap.** It has a different and larger value, which is not the one stated in the question —
see §5.

---

### 3. Why the current is what it is

Single-cell (0-D) routing of the impounded basin, the same framework as TN04: basin area
3,026.6 km², sinusoidal tide of 7 m range and 12.42 h period, openings treated as submerged
sills with `q = C_d·h_d·√(2g·Δh)`, C_d 0.80, with a free-flow (broad-crested) cap
`q = 1.62·H^1.5` applied whenever it is the smaller of the two. Time step 2 s, eight cycles to
a settled state.

The controlling fact is a mismatch of two orders of magnitude:

| | |
|---|---|
| Flow needed to make the basin follow a 7 m tide | **0.95 M cumecs mean, 1.49 M cumecs peak** |
| Opening area needed to pass that at ≤ 4 m/s | **~370,000 m²** |
| 500 m gap on a −10 m bed, at the governing instant | 4,200 m² |
| Adopted spillway, fully open | 29,568 m² |
| Ship lock, both gates open | ~1,700 m² |
| **Total available** | **~35,000 m² — 9% of what is required** |

So at this stage of construction the gulf inside the line **is already cut off**. The inside
level barely moves (it settles at about +0.2 to +0.3 m MSL and swings a few tenths of a metre),
while the sea outside continues to swing ±3.5 m. The head across the line therefore reaches
**almost the full tidal amplitude twice a day**, and

```
V_max = C_d·√(2g·Δh) = 0.80 × √(2 × 9.81 × 3.80) = 6.9 m/s
```

The ebb governs rather than the flood because the inside level settles slightly **above** MSL
(the orifice is more open at high water, so the stage is weakly flood-filling), giving 3.80 m
of head on the ebb against 3.20 m on the flood.

**Three consequences that follow from the same arithmetic.**

1. **Velocity is independent of the width of the gap.** In the submerged regime the velocity is
   `C_d√(2gΔh)` and the depth cancels. Widening the gap to 1,000 m gives 7.02 m/s; narrowing it
   to 50 m gives 6.67 m/s. This is the same saturation TN04 found at the permanent opening, and
   it means the gap cannot be made safer by making it wider.
2. **Velocity is independent of the sill level too.** A sill raised from −10 m to −5 m gives
   6.96 m/s instead of 6.91 m/s. What the sill level does change is the **discharge** (22,500
   cumecs at −10 m against 5,200 at −5 m), and with it the scour, the closure volume and the
   plant rate.
3. **The decision to put the last gap on a −10 m bed rather than in the −24 m channel is
   right, and remains right** — on discharge, scour and volume. It buys nothing on velocity,
   and the note should not be read as saying otherwise.

**The maximum current is reached long before the last gap.** Because 35,000 m² is already only
9% of the demand, the basin is effectively sealed from the moment the line approaches its final
height everywhere else. The gap therefore carries 6–7 m/s **twice a day for the whole of the
period it stands open**, not for a few hours at the end. Duration, not the closing operation,
is what exposes the bed.

---

### 4. What the spillway and the lock actually do

| Case | V at the gap | Stone |
|---|---|---|
| Gap alone, spillway and lock shut | 6.91 m/s | 11.0 t |
| Gap + lock open | 6.92 m/s | 11.1 t |
| Gap + 700 m spillway open (the question's premise) | 6.83 m/s | 10.3 t |
| Gap + 1,056 m spillway open (adopted) | 6.79 m/s | 9.9 t |
| Gap + 1,056 m spillway + lock open | 6.79 m/s | 9.9 t |

Fully open, the adopted spillway passes 0.20 M cumecs at 3.7 m of head — 14% of the peak
prism demand. The 700 m version passes 0.13 M cumecs, 9%. The lock contributes 0.009 M cumecs,
under 1%, and a lock chamber with two gate sets in series will in practice pass less than that.
Adding all of it together moves the gap velocity by a tenth of a metre per second.

**So the premise fails: the gates cannot be worked to reduce the current in the gap.** The
reason is capacity, and no gate programme can supply capacity that the structure does not have.

---

### 5. What the gates *are* worth — the standing level, not the tidal swing

The spillway's real function during this stage is to hold the impounded basin **down** against
river inflow. With the basin sealed, every cumec of river flow raises the inside level, and the
inside level adds directly to the ebb head.

| Steady river inflow | Spillway and lock open | Spillway shut |
|---|---|---|
| 0 | basin −0.36/+0.79 m, **6.78 m/s, 9.9 t** | basin +0.43/+0.60 m, **7.10 m/s, 12.9 t** |
| 5,000 cumecs | +0.89 m, 6.88 m/s, 10.7 t | +1.31 m, **7.71 m/s, 21.2 t** |
| 20,000 cumecs | +1.19 m, 7.15 m/s, 13.5 t | +3.02 m, **9.01 m/s, 54.2 t** |
| 40,000 cumecs | +1.56 m, 7.48 m/s, 17.7 t | — |
| 1,05,000 cumecs (PMF) | +2.65 m, 8.41 m/s, 35.9 t | — |

Two conclusions:

- **Keep the spillway gates fully open throughout this stage, and keep them open.** Not to
  reduce the tidal current — it will not — but to stop the basin standing high. Shutting them
  with 20,000 cumecs coming down the rivers quadruples the closure stone.
- **Do not leave the final gap open through a monsoon.** At PMF the required stone is 36 t even
  with the spillway open, and the unfinished embankment is being asked to retain a rising
  basin. The gap should be opened and closed inside one dry season.

---

### 6. Closure stone

Isbash, as used in TN04:

```
D₅₀ = V² / (C² · 2g · Δ)        W₅₀ = (π/6)·ρ_s·D₅₀³
C = 0.86 (exposed / isolated stone), Δ = 1.65, ρ_s = 2,650 kg/m³
```

| V | D₅₀ | W₅₀ (C = 0.86, exposed) | W₅₀ (C = 1.20, embedded) |
|---|---|---|---|
| 4.82 m/s (3.5 m range) | 0.97 m | **1.3 t** | 0.2 t |
| 5.80 m/s (5 m range, neap) | 1.40 m | **3.8 t** | 0.5 t |
| **6.91 m/s (7 m range)** | **2.00 m** | **11.0 t** | 1.5 t |
| 7.42 m/s (8 m range) | 2.30 m | 16.8 t | 2.3 t |
| 7.80 m/s (free-flow bound) | 2.54 m | 22.8 t | 3.1 t |
| 8.35 m/s (10 m spring) | 2.91 m | 34.1 t | 4.7 t |

Notes on the number:

- **The 11 t governs placement, not the finished section.** C = 0.86 is the exposed stone at
  the advancing edge, which is the condition that matters while closing. Once the same stone is
  embedded in the mass (C = 1.20) it is stable at 1.5 t. Stone specified on the embedded figure
  will be lost during placement.
- **Seawater density.** Δ = 1.65 is carried from TN04 for continuity. On ρ_w = 1,025 kg/m³ the
  true Δ is 1.585 and the stone becomes D₅₀ 2.08 m, **12.4 t**. The 11 t figure is 13%
  optimistic on that account alone.
- **The 10 m spring value, 34 t, reproduces TN04's 30–35 t** — the two analyses are consistent,
  and the 7 m figure is simply the same calculation at a smaller head. Stone weight scales
  close to **Δh³**, i.e. to the cube of the tidal range.
- **The neap lever stands, and is the largest single saving available.** 7 m range → 11 t;
  5 m → 3.8 t; a 3.5 m neap → 1.3 t. This repeats TN04's recommendation and reinforces it: the
  closure programme should be written around the neap cycle, not around a calendar date.
- **Is the sill choked?** At the governing instant the free-flow capacity of the sill is
  53.6 m²/s against the submerged 45.0 m²/s, so the flow stays submerged — but only just
  (submergence ratio 0.63). If the closure bund is narrow-crested, or as the sill rises in the
  last lifts, the gap will run free and the velocity at the control section rises to about
  7.8 m/s. **Design the final lifts on 7.8 m/s and ~23 t**, not on 6.9 m/s.

**Recommended specification for the leading edge: D₅₀ 2.1–2.3 m, nominal 13–18 t, graded
5–25 t,** with the heaviest class reserved for the last 100 m of gap and the upper lifts.
Where quarry yield of 10 t-plus unfractured blocks is limited, concrete cubes or interlocking
units of equivalent stability may substitute; that should be priced, because the block size is
at the top of what most Indian quarries deliver in quantity.

---

### 7. Quantities, method and the item most likely to govern

**Closure volume through the gap.** Bed −10 m to a working crest of +8 m (above the 7 m tide),
12 m berm, 500 m long: **0.43 Mm³ at 1:2 side slopes, 0.59 Mm³ at 1:3.** The two exposed faces
total about 40,000 m²; a 2 m armour layer of 11 t class is roughly **19,000 blocks**.

**There is no slack window.** With the basin sealed, the current at the gap falls below

| 1.0 m/s | for 5 minutes per half cycle |
|---|---|
| 1.5 m/s | 12 minutes |
| 2.0 m/s | 21 minutes |
| 3.0 m/s | 49 minutes |

Five minutes twice a day is not a closure window. **The gap must be closed under continuous
flow at 5–7 m/s.** This is the same conclusion TN04 reached for the caisson gate, arrived at
independently here.

**Method.** At 6.9 m/s sustained, horizontal end-tipping from both abutments will lose material
over the advancing nose, though it will not run away — the velocity is head-limited, not
width-limited, so the flow does not accelerate as the gap shrinks. Two methods have precedent
at this scale: **vertical closure from a temporary bridge or cableway over the full 500 m**, so
the sill is raised uniformly and no nose is exposed; and **prefabricated caisson closure**
(Veerse Gat 1961, Brouwersdam 1971), already named in TN02. A 500 m temporary bridge in 7 m/s
is itself a major work and must be costed, not assumed.

**The likely governing item is scour, not stone weight.** The bed at −10 m on this alignment
is silty sand of varying density (the Government's own PFR), not rock. Under 6–7 m/s twice a
day for the months the gap stands open, an unprotected gap will deepen itself, and both the
closure volume and the stone size are then set by a section nobody designed. **The gap must be
bottom-protected — filter mattress, falling apron, or both — before the rest of the line is
raised**, on the Eastern Scheldt precedent already adopted for the deep reach. This is the item
to settle first.

---

### 8. Caveats on the model

Carried forward from TN04 and applying equally here:

- Single-cell 0-D routing. **No friction** — this overstates velocity and understates the
  inside range. TN04's natural case returned 4.5 m/s against 3–4 m/s observed, so the figures
  here are likely 10–20% high in the same direction.
- Basin area held at its FRL value, 3,026.6 km². Testing 2,000–3,600 km² moves the velocity
  only between 6.83 and 6.91 m/s, so this assumption is not load-bearing for the answer.
- Sinusoidal tide of constant 7 m range at the face, no surge, no wave action, no overtides.
- Single-cell routing takes the basin as a level pool; in reality the inside will have its own
  slope and local currents near the gap.
- C_d 0.80 throughout, and 0.60 for the lock chamber.

---

### 9. Open items raised by this note

1. **Bottom protection at the final gap** — specify the mattress or apron, and place it before
   the line is raised. Governs.
2. **Confirm the dry-season programme** — the gap opened and closed within one dry season, and
   the closing operation scheduled on the neap cycle.
3. **Price the closure method** — vertical closure from a 500 m temporary bridge, or caissons,
   against end-tipping with accepted losses.
4. **Reconcile the 700 m premise** with the adopted 1,056 m clear spillway wherever the 700 m
   figure still appears in the author's working assumptions.
5. **Restate Δ on seawater** (1.585) across TN04 and this note, or record explicitly that 1.65
   is a deliberate continuity choice.

---

*Model, sensitivity runs and tables: Claude, 22 September 2026. The question, the construction
sequence and the decision to place the final gap on a −10 m bed are the author's.*

---

### 10. Addendum, 22 September 2026 — the same gap at 250 m

Author's follow-up question: what changes if the final gap is 250 m wide instead of 500 m?
Same bed level (−10 m), same 7 m range, spillway and lock open.

| | 500 m gap | 250 m gap |
|---|---|---|
| Maximum current (spillway open) | 6.78 m/s | **6.77 m/s** |
| Maximum current (spillway shut) | 7.09 m/s | 7.04 m/s |
| Head at the governing instant | 3.67 m | 3.65 m |
| Discharge per metre of gap | 44.3 m²/s | 44.2 m²/s |
| **Total gap discharge** | 22,150 cumecs | **11,050 cumecs** |
| Isbash stone, exposed | D₅₀ 1.92 m, 9.9 t | **D₅₀ 1.92 m, 9.8 t** |
| Closure volume, 1:2 slopes | 0.43 Mm³ | **0.22 Mm³** |
| Armour blocks, 2 m layer | ~19,400 | ~9,700 |
| Bed to be protected | ~2.0 ha in the gap | ~1.0 ha |
| Slack, under 1 m/s | 5.5 min per half cycle | 5.5 min |

**The velocity does not change, and neither does the stone.** This is the same result as §3:
in the submerged regime the velocity is `C_d√(2gΔh)`, the flow area cancels, and the head is set
by the tide because the basin cannot follow. Halving the gap halves the discharge and leaves the
velocity where it was. The discharge per metre of gap is likewise unchanged, so the scour
intensity in the gap is unchanged — there is simply half as much of it.

**What halving the gap does buy.** Half the closure volume, half the armour, half the bed to
protect, half the plant-days at 6.8 m/s, and a 250 m temporary bridge or cableway instead of a
500 m one. Since there is no slack window and the whole operation runs under flow, halving the
duration of the exposure is a real gain. **On these grounds a 250 m gap is preferable to a
500 m gap, provided the alignment is raised leaving 250 m from the start** — narrowing 500 m to
250 m is itself closure work done at the same 6.8 m/s and the same stone class, so it buys
nothing when done that way.

**What it costs, and this is the constraint that matters.** The gap is also the reservoir's only
relief while the spillway gates are shut or unavailable, and halving it doubles the penalty:

| Steady river inflow, spillway SHUT | 500 m gap | 250 m gap |
|---|---|---|
| 5,000 cumecs | basin +1.30 m, 7.70 m/s, 21 t | basin +1.72 m, 8.07 m/s, **28 t** |
| 20,000 cumecs | basin +3.01 m, 9.01 m/s, 54 t | basin +4.88 m, 10.25 m/s, **117 t** |

With the spillway open the two widths are indistinguishable at every inflow tested up to PMF
(6.8 → 8.4 m/s at 500 m, 6.8 → 8.5 m/s at 250 m). So the narrower gap is safe **only** on the
condition already stated in §5 — spillway fully open throughout, and the gap not carried into a
monsoon. A 250 m gap with the spillway unavailable and 20,000 cumecs coming down the rivers is
not a closure problem, it is a dam-safety problem: the basin stands at +4.9 m against an
unfinished embankment.

**Two second-order effects that favour caution at the narrower width.**

1. **Contraction.** Flow converging out of a 47 km line into 250 m is a more severe contraction
   than into 500 m. C_d = 0.80 is then optimistic, and more to the point the jet contracts
   harder: local velocity at the shoulders and in the vena contracta will exceed the
   section-average figure, plausibly by 10–20%. **Armour the flanks of the gap and the first
   50 m downstream of them on 7.5–8 m/s — D₅₀ 2.4–2.7 m, 19–27 t** — rather than on the 9.8 t
   section average. This applies at 500 m too, less strongly.
2. **End scour.** The scour hole is narrower, so the end eddies occupy a larger share of it and
   the abutment toes are relatively more exposed. The abutments of the gap — the ends of the
   raised alignment — stand in 6.8 m/s for the whole period the gap is open, and they are the
   likeliest place for the closure to be lost.

**How narrow could it go?** On velocity, there is no floor: 50 m gives 6.67 m/s. The width is
therefore a **programme and relief decision, not a hydraulic one** — set by how much river inflow
must be passed if the spillway is out, by the contraction and end-scour effects above, and by the
span the closure plant can work across. **A 250 m gap is a sound choice on those grounds; the
reason to choose it is halved volume and halved exposure, not a lower current.**

**Author's decision, 22 September 2026: the closure is to be made in winter, when river inflow
is negligible.** That removes the relief-capacity objection to the 250 m gap and settles the
dry-season half of open action 59. Two things it does not settle. (1) **Winter is not neap.** The
stone is set by the tidal range, not by the season — a winter spring of 10 m still requires 34 t.
The closing operation must still be timed on the neap cycle *within* the winter window; that is
now the largest saving left on the table. (2) **The period the gap stands open is not the same as
the day it is closed.** Given the staged-lift programme on the soft reaches, a gap left open from
one dry season to the next passes through a monsoon, and the relief argument of §5 and §10 returns
in full. The requirement is that the gap should not *exist* outside the dry season — the line
raised to its final height either side, and the gap opened and closed, inside one winter.

*Addendum: Claude, 22 September 2026. The question and the winter decision are the author's.*

---

### 11. Addendum, 22 September 2026 — velocity over the unfinished alignment, before overtopping stops

Author's question: during the construction phase, while the tide still passes over the rising
embankment, what is the maximum possible velocity over the alignment?

Modelled as the 45.5 km of line (47.3 km less the 1,318 m spillway and the 500 m gap) acting as
one broad-crested weir at a crest level `z_c` that rises through the tidal band, with the spillway
and the gap open alongside it. Each crest level is quasi-steady — the fill takes months to climb a
metre — so the model is run to a settled state at each level. 7 m range, all other assumptions as
in §8.

| Crest level | V over the crest | Regime | Max head across the line | Ideal velocity at the d/s toe | Time overtopping |
|---|---|---|---|---|---|
| −10 m | 3.2 m/s | submerged | 0.81 m | 4.0 m/s | 100% |
| −8 m | 3.9 m/s | submerged | 1.20 m | 4.9 m/s | 100% |
| −6 m | 4.7 m/s | submerged | 1.74 m | 5.8 m/s | 100% |
| −5 m | 5.2 m/s | submerged | 2.17 m | 6.5 m/s | 100% |
| **−4 to −3.5 m** | **5.8 – 6.3 m/s** | submerged | 2.8 – 3.3 m | 7.5 – 8.0 m/s | 100% |
| −2 m | 6.0 m/s | submerged | 3.66 m | 8.5 m/s | 100% |
| −1 m | 5.6 m/s | submerged | 3.99 m | 8.9 m/s | 100% |
| **0 m** | 5.9 m/s | submerged | 4.11 m | **9.0 m/s** | 97% |
| **+0.5 m** | 5.8 m/s | submerged | **4.18 m** | **9.1 m/s** | 77% |
| +1.0 m | 4.9 m/s | submerged | 4.07 m | 8.9 m/s | 62% |
| +1.5 m | 3.4 m/s | **free** | 2.52 m | 7.0 m/s | 44% |
| +2.0 m | 3.0 m/s | free | 2.79 m | 7.4 m/s | 30% |
| +3.0 m | 1.7 m/s | free | 3.20 m | 7.9 m/s | 17% |
| +3.5 m | — | — | — | — | 0% |

**Answer to the question as put: about 6.3 m/s, reached when the crest is at roughly −4 to −3.5 m
MSL.** Testing the result against the minimum sheet thickness counted — 0.3 m, 0.5 m, 1.0 m — moves
it between 6.26 and 5.83 m/s and does not move the crest level at which it occurs. Stone on the
crest at that condition: D₅₀ 1.4–1.6 m, **4–6 t**, lighter than the closure stone.

**But the maximum crest velocity is not the governing condition.** Two things happen as the crest
climbs past about −2 m:

- The velocity **over** the crest falls, because the flow goes free and the sheet thins.
- The head **across** the line keeps rising — to 4.18 m at a crest of +0.5 m, larger than the
  3.80 m at the final gap — because the line is now sealing the basin, and the overtopping becomes
  a **free overfall down the downstream face**.

The ideal velocity at the downstream toe, √(2g·Δh), therefore peaks at **about 9.1 m/s with the
crest near +0.5 m** — higher than anything computed for the 500 m final gap, and higher than
anything in TN04. Taken as loose stone on Isbash that would imply D₅₀ 3.4 m and 56 t, which is not
a practical armour size. The conclusion is not "use bigger rock" but **the overtopped embankment
cannot be protected by stone size alone in the band from about −4 m to +3.5 m**; it needs a
protected crest and a downstream apron — mattress, interlocking block, or an equivalent system
with a designed energy dissipator at the toe. (√(2g·Δh) neglects friction and spreading, so the
real toe velocity will be lower — perhaps 7–8 m/s — but the ranking of the conditions is not
sensitive to that.)

**The shape of the exposure.** Below a crest of about −6 m the line barely obstructs: the basin
still follows the tide within a few tenths of a metre, heads stay under 1.7 m, and 3–5 m/s is
ordinary for this gulf. From about −5 m upward the basin begins to decouple and the head climbs
fast. The band **−4 m to +3.5 m is the dangerous one**: 100% of the time overtopping at the bottom
of it, falling to 17% at +3 m, but every event more erosive than the last. The design requirement
that follows is a programme one — **armour must lead the fill through that band, not follow it**,
and the band should be crossed as quickly as the staged-lift consolidation programme allows.

**Two qualifications on the model, in opposite directions.**

1. **It treats the 45.5 km as a uniform crest, which is the most favourable case.** Spreading the
   flow over the full length is what holds the crest velocity to 6.3 m/s. The author's premise of
   simultaneous raising is therefore not incidental — it is what produces this answer.
2. **For the early phase it understates local velocity.** A uniform 45.5 km section is not how the
   natural gulf flows; the discharge concentrates in the channels, where 3–4 m/s is observed today
   against the 1.3 m/s this model returns for an unobstructed section. Until the fill is above the
   channel beds, the local figure to design to is the observed channel velocity, not the model's.

**What an uneven crest does.** Tested with a low reach 0.5–4 m below the rest: the velocity in the
low reach rises only from 5.8 to about 6.1–6.35 m/s — again because the velocity is head-controlled
— but the low reach carries **the entire flow of the line** for the part of the cycle when it alone
is overtopping. So the penalty for an out-of-tolerance reach is not a higher velocity, it is the
whole discharge and the whole scour concentrated there, for longer each cycle than anywhere else.
**Crest-level tolerance during the rise is a safety item, not a quality item.**

*Addendum: Claude, 22 September 2026. The question is the author's.*
