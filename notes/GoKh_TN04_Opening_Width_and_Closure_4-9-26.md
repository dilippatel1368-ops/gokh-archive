# TN04 — Width of the permanent opening, the closure sequence, and the eastern landfall

**Gulf of Khambhat Freshwater Reservoir Project · Kuda–Dandi (A–B–C–D) alignment**
Dilip D. Patel, B.E. (Civil), Surat — with numerical work by Claude
**4 September 2026**


---

## 1. What was asked

Following the reviewer's questions of 4 September 2026, the author proposed five changes and asked
for numerical analysis to support or reject each:

1. Increase the spillway width by a factor of 1.5 — **132 bays of 8 m** in place of 88.
2. Add a **second ship lock** alongside the first, as a standby during gate maintenance and repair.
3. Keep the **tidal creek at km 43–46 open during construction**, closing it last with rock boulders.
4. Provide a **controlled pipe structure at the eastern landfall** to pass seawater northward to
   sustain and extend prawn farming on the Olpad shore, with part of the eastern reservoir margin
   separated by a dyke and reserved as a saline pond area, so that the eastern opening serves both
   purposes.
5. Adopt a **project cost of the order of ₹2 lakh crore**, with an explicit note that the figure may
   differ and that the paper's purpose is to test technical viability.

Each is examined below. Three are supported by the numbers, two are not, and one is supported for
reasons other than the one given for it.

**Summary of verdicts**

| # | Proposal | Verdict |
|---|---|---|
| 1 | 132 bays / 1,056 m clear | **Supported, and for a stronger reason than a factor of safety** |
| 2 | Second ship lock | **Supported.** It also closes a declared §14 liability and makes the km 17–21 layout arithmetically feasible |
| 3a | Creek kept open during construction to ease tidal currents | **Rejected.** It has no measurable effect on closure velocities |
| 3b | Creek closed last with rock boulders | **Rejected as stated.** 30–35 t stone on springs. Close it early, or at neap, or by caisson |
| 4a | Pipe structure for prawn farming | **Supported on its own merits**, and it answers a gap in §18 |
| 4b | The same structure easing construction-phase currents | **Rejected.** Its area is 0.2 per cent of what would be needed to matter |
| 5 | ₹2 lakh crore | **Supported.** The comparative claim survives but its margin must be restated |

---

## 2. Method

A single-cell (0-D) tidal routing model was used throughout. The impounded basin is treated as a
tank of plan area **3,026.6 km²**; the gaps in the barrier are treated as submerged orifices,

    Q = C_d · A · √(2g·Δh)      C_d = 0.80

which is the same coefficient and the same form the white paper already uses for the drowned
opening. The sea outside is a sinusoid of range 10 m on springs (a = 5.0 m) and 5 m on neaps,
period 12.42 h. Integration is by explicit time-stepping at 5 or 10 s.

Stone size is by the Isbash relation, `d = V² / (C² · 2g · Δ)` with C = 0.86 (loose stone, high
turbulence) and Δ = 1.65, mass from a sphere at 2,650 kg/m³.

**Limitations, stated plainly.**

- The model has **no friction** in the approach channels. It therefore overstates velocities and
  understates the inside tidal range. The natural case below returns 4.5 m/s against the 3–4 m/s
  reported for the gulf, which is the size of the error.
- The basin plan area is held constant at its +5 m value. At lower levels the real area is smaller,
  so the drawdown cases in §3 are **optimistic** — a given drawdown holds less water than assumed.
  Correcting this needs the stage–area table and should be done before any of this is published.
- The tide is a single sinusoid; there is no M₄ overtide, no neap–spring modulation within a run,
  no river inflow during the closure runs and no wind setup.
- These are screening calculations. Every number here is superseded by the priority-1 two-dimensional
  model, which is where gap velocity properly comes from.

---

## 3. Proposal 1 — the width of the opening

### 3.1 The problem the reviewer raised

The existing hydraulic check computes discharge at a single head difference, Δh ≈ 2.0 m, and finds
the PMF of 1,05,000 cumecs passes at 5.0 m/s through 700 m. But the reservoir stands at +5.0 m and
the sea outside swings between about −5.3 m and +5.7 m MSL. **Discharge is possible only while the
sea is below the reservoir**, and the head varies continuously through that window. The correct
measure of capacity is therefore not the discharge at one head but the **mean discharge over a
whole tidal cycle**.

### 3.2 Cycle-mean capacity

Reservoir held at +5.0 m, spring tide, bays modulated to keep the velocity at or below 5 m/s:

| Clear width | Bays | Mean discharge over one cycle | Volume per cycle |
|---|---|---|---|
| 704 m | 88 | **69,900 cumecs** | 3.13 km³ |
| 880 m | 110 | 87,400 cumecs | 3.91 km³ |
| **1,056 m** | **132** | **1,04,850 cumecs** | **4.69 km³** |
| 1,232 m | 154 | 1,22,300 cumecs | 5.47 km³ |
| 1,408 m | 176 | 1,39,800 cumecs | 6.25 km³ |

**The present 88-bay design has a cycle-mean capacity of about 70,000 cumecs against a design flood
of 1,05,000.** It is short by a third. The deficit does not appear in the existing calculation
because that calculation is made at one instant and one head.

At 132 bays the cycle-mean capacity is 1,04,850 cumecs against a PMF of 1,05,000. The author's
factor of 1.5 is therefore not a factor of safety at all: **it is, to within 0.15 per cent, exactly
the width at which the opening can pass the design flood on a tidal average.** That is a much
stronger justification than a safety factor and it should be stated that way.

### 3.3 What it does to the flood routing

PMF sustained for 48 hours, worst tidal phase of twelve tested, reservoir starting at the stated
pre-monsoon drawdown. The test is whether the level stays at or below MWL +5.5 m.

| Clear width | Surge | Drawdown needed to stay ≤ +5.5 m | Peak level at FRL +5.0 with no drawdown |
|---|---|---|---|
| 704 m | none | **+3.0 m** (2 m of drawdown) | +6.57 m — exceeds MWL by 1.07 m |
| 704 m | 1.5 m | **+2.0 m** (3 m of drawdown) | +7.09 m |
| 1,056 m | none | **none** | +5.13 m — passes |
| 1,056 m | 1.5 m | **+4.0 m** (1 m of drawdown) | +5.90 m |
| 1,408 m | 1.5 m | none | +5.39 m — passes |

Two things follow.

**First, the widening is worth about two metres of drawdown, and two metres of drawdown over
3,026.6 km² is 6.05 km³** — a quarter of the live storage of 24.74 km³, forgone every monsoon under
the present design and largely recovered under the proposed one. Nothing in the document has yet
put a number on the cost of the drawdown, and this is it.

**Second, it changes the character of the nil-inundation claim.** At 88 bays the position that the
reservoir never rises above +5.5 m depends on an operating rule — a drawdown whose depth has never
been fixed. At 132 bays it depends on the structure. A reviewer can check a structure; an operating
rule has to be trusted.

### 3.4 Against the proposal

- **Sizing capacity to equal the design flood leaves no redundancy for a failed bay.** At 132 bays
  the cycle-mean capacity is the PMF exactly. Lose 10 per cent of the bays to a gate fault at the
  wrong moment and capacity falls to about 94,000 cumecs, and the drawdown has to make up the
  difference after all. Either carry a modest drawdown as the redundancy and say so, or add bays:
  154 bays would give about 17 per cent of margin. **This is a decision the note does not make.**
- The gate becomes **132 independent stacks** instead of 88, so the point already made at §6.3 —
  that flood-time availability is a property of a population of modules rather than of one module —
  gets stronger, not weaker.
- 131 piers stand in the flow instead of 87. Pier-nose form, pier-base scour and debris blockage
  across an 8 m bay were already design items; there are now half as many again of them.
- The opening runs **km 19.15 to 20.468** (1,056 m clear + 262 m of piers = **1,318 m** between
  abutments), extending about 640 m further towards Point D than the 88-bay arrangement. Over that
  extra length the GEBCO bed is nearer −22.4 m than −24.8 m, so roughly **0.22 Mm³** of additional
  excavation is implied to reach the −24.1 m floor, and the cut/fill balance of the km 17–21 reach
  shifts slightly. Both are small; neither is zero, and the balance should be recomputed.
- The road and rail tunnel beneath the opening lengthens in proportion. It is already the largest
  uncosted item in the arrangement.

---

## 4. Proposal 2 — the second ship lock

**Supported, on three grounds.**

1. It closes a liability the document itself declares. §6.5 currently states that a single chamber
   is a single point of failure on the only navigable route into the reservoir, and that maintenance
   of a sea lock of this size is measured in months. With Dahej inside the closure, that is not a
   theoretical exposure: it is the entire marine access of a national-scale port. A standby chamber
   removes it.
2. It is what world practice does at this scale for the same reason — a second chamber, not a
   longer maintenance window.
3. **It makes the km 17–21 layout arithmetically feasible for the first time.** Taking two chambers
   at 60 m and allowing 200 m for walls and transitions:

   | Structure | Chainage | Length |
   |---|---|---|
   | Deep-sea port frontage | km 17.00 – 19.15 | 2,150 m |
   | Ship locks (two chambers) | km 19.15 – 19.35 | 200 m |
   | Submerged spillway, 132 bays | km 19.35 – 20.67 | 1,318 m |
   | Spare within the levelled reach | km 20.67 – 21.00 | 330 m |

   Open action 29 records that no workable arrangement of port, lock and opening within the
   levelled reach had been demonstrated, because the port frontage ran to km 19.15 and the spillway
   began there, leaving the lock no space of its own. On the arrangement above **the lock has space
   and the reach still closes**, with 330 m in hand. That is a genuine gain and it should be carried
   into §5.4, §6.5 and §14.3.

**Against.** A second chamber at a seaward sill of −23.8 m is a second structure deeper than any
sea lock yet built — Zeesluis IJmuiden, opened January 2022 at 500 × 70 m, is the largest in the
world and its sill is some 6 m shallower. Two of them is a very large capital item that appears
nowhere in Table 17.1, and it is part of why the cost total has to rise (§7). The alternative a
reviewer will raise is one chamber plus a designed maintenance regime with traffic transferred to
Hazira during outages; the note does not test that alternative and should say so.

---

## 5. Proposals 3 and 4 — the closure sequence and the eastern landfall

### 5.1 The governing result: gap velocity is set by the tide, not by the gap

The basin is 3,026.6 km² and its natural prism is of the order of 10–15 km³ per tide. The whole
47.3 km line, at a mean bed of −10 m, presents about 473,000 m² of flow area. Anything much smaller
than that chokes the basin: the inside tide can no longer keep up with the sea, the head difference
across the line grows towards the full tidal amplitude, and the velocity through whatever gap
remains approaches `C_d·√(2g·Δh)` and then **stops increasing**, because the head cannot exceed the
tidal amplitude.

Spring tide, range 10 m:

| Remaining gap | Flow area | Inside range | Max head | Max velocity | Isbash stone |
|---|---|---|---|---|---|
| Whole line open (47.3 km × 10 m) | 473,000 m² | 9.67 m | 1.63 m | 4.52 m/s | 0.9 t |
| Half the line closed | 230,000 m² | 7.90 m | 3.32 m | 6.46 m/s | 7.3 t |
| 5 km of line still open | 50,000 m² | 2.25 m | 5.61 m | 8.39 m/s | 35.3 t |
| 2 km still open | 20,000 m² | 0.92 m | 5.76 m | 8.50 m/s | 38.2 t |
| Creek alone (700 m at −12 m) | 8,400 m² | 0.41 m | 5.58 m | 8.37 m/s | 34.7 t |
| Opening alone, 1,056 m at −24 m | 25,344 m² | 1.13 m | 5.31 m | 8.17 m/s | 30.0 t |
| Opening alone, 704 m at −24 m | 16,896 m² | 0.76 m | 5.33 m | 8.18 m/s | 30.3 t |

Three readings of that table, each of which decides one of the author's proposals.

**(a) Widening the opening does not ease the construction-phase current.** 704 m gives 8.18 m/s and
1,056 m gives 8.17 m/s. The velocity is the same because the head is the same, and the head is set
by the tide. The widening is justified by §3 above and by nothing in this table. *That part of the
rationale is rejected.*

**(b) Keeping the creek open during construction does not ease it either.** Adding 8,400 m² of creek
to 25,344 m² of opening raises the total gap by a third and leaves the velocity at 8.2 m/s, because
even 33,744 m² is an order of magnitude below the 473,000 m² the basin needs to stay in phase.
*Rejected.*

**(c) Closing the creek last, with rock boulders, does not work on a spring tide.** The last gap —
whichever gap it is — carries roughly 5.5 m of head at 8.2 to 8.4 m/s, which by Isbash needs stone
of about 2.8 m and **30 to 35 tonnes**. That is not boulder work; it is a caisson operation.
*Rejected as stated.*

### 5.2 What the numbers say to do instead

**Close the creek early, not last.** Velocity through any gap depends only on the *total* gap
remaining in the line, not on that gap's own size. While half the line is still open the velocity
everywhere is about 6.5 m/s (7 t stone); with the whole line open it is 4.5 m/s (0.9 t stone, which
is the 1 m³ boulder the document already specifies). The creek should therefore be closed in the
**first** part of the programme, while the rest of the line is still passing the prism — the exact
reverse of the proposal. Its shallow bed (−10 to −14 m) makes it one of the easier reaches to close
early, not a natural candidate for the last gap.

**Close at neap.** The single most effective lever in the whole analysis:

| Final closure at | Max head | Velocity | Isbash stone |
|---|---|---|---|
| Spring (range 10 m) | 5.3 m | 8.2 m/s | 30 t |
| Neap (range 5 m) | 2.6 m | 5.7 m/s | **3.4 t** |

A factor of nine in stone mass for choosing the fortnight. Any closure programme for this line must
be written around the neap cycle, and that is not stated anywhere in the project record.

**Reserve the gated opening as the final closure — which is already the design intent — but stop
describing it as a gate operation "at slack water".** The model gives a window of about **30 minutes
per half cycle** on springs during which the velocity through the opening is below 2 m/s, and about
**60 minutes** on neaps. Closing 132 bays inside those windows is not possible; the bays will be
closed progressively over many cycles, and each closure raises the velocity through the bays that
remain. **The caisson gate must therefore be designed to close under flow, against a head of up to
about 5 m on springs and 2.6 m at neap.** No document in the set states that requirement, and it
governs the gate design.

### 5.3 The eastern landfall and the prawn farms

The proposal is a controlled pipe structure through the barrier near Point D, passing seawater
northward to a diked saline pond area on the Olpad shore reserved for prawn farming, the shore
having a growing industry — Olpad is reported as the second-largest tiger-shrimp export area in the
country.

**Sizing.** For an assumed 2,000 ha of ponds at 1.2 m working depth — *this figure must be replaced
by a real one from the Gujarat Fisheries Department or MPEDA before anything is published* — the
pond volume is 24 Mm³. At a conventional 10 per cent daily exchange that is 2.4 Mm³/day, a mean of
**27.8 cumecs**. Gravity intake is possible only while the sea stands above pond level, say six to
eight hours a day, so the peak duty is 85–110 cumecs. At a pipe velocity of 1.5 m/s that is **55 to
75 m² of pipe — eight barrels of 3.0 m diameter, or six of 3.5 m.** Entirely conventional, and small
against the works around it.

**It has no effect whatever on construction-phase currents.** Seventy square metres against the
25,000 to 473,000 m² of §5.1 is between 0.02 and 0.3 per cent of the flow area. *That part of the
proposal is rejected;* the pipes must be justified on livelihood and ecological grounds, where they
stand up well.

**Two requirements the proposal must carry, both quantified.**

1. **The pond circuit must return its water to the sea, not to the reservoir.** Pond effluent at
   25 ppt returned into the reservoir at 2.4 Mm³/day would deliver about 21.9 Mt of salt a year into
   43.8 km³ of water — roughly **0.5 ppt per year** before flushing, against an irrigation target
   that is itself below 1 ppt. A seaward return conduit is not optional, and it doubles the pipe
   structure.
2. **The separating dyke needs a cutoff.** Seepage at 1 cumec from a 25 ppt pond area into the
   reservoir carries about 0.8 Mt of salt a year, or 0.018 ppt/yr — tolerable and flushable, but it
   is the leakage rate that decides whether this stays true, and the dyke stands on the same soft
   ground as everything else.

**What the proposal is genuinely worth.** The reviewer's fifth question was that the words *fishing*,
*fisheries* and *livelihood* do not appear anywhere in the submission, while "no acquisition, no
involuntary displacement" is defended entirely in terms of land. A designed saline supply that keeps
an existing coastal livelihood in being — and expands it — is a direct and concrete answer to that
gap, and is worth more to the document as an answer to the social question than as a hydraulic
feature. It should be written into §18 in those terms. It does not by itself close the fisheries
question, which still needs a baseline for capture fishing inside the closure line.

---

## 6. What all this does to the flood-passage argument, taken together

The reviewer's first question was whether the flood routing had been done against the tide. It had
not. Doing it produces a result that is unfavourable to the design as it stood and favourable to the
author's proposed change:

- The 88-bay opening cannot pass the design flood on a cycle average at FRL. It needs 2 m of
  drawdown without surge and 3 m with one.
- The 132-bay opening can, with no drawdown at all in the no-surge case and 1 m of drawdown with a
  1.5 m surge.
- The drawdown recovered is worth about 6 km³ of live storage availability each monsoon.
- The routing must in every case be redone on the real stage–area curve, because holding the basin
  area constant at its +5 m value flatters every drawdown case in the table.

---

## 7. Proposal 5 — a project cost of the order of ₹2 lakh crore

**Supported.** It is more defensible than ₹1.6 lakh crore, and the changes in this note — half as
much spillway again, a second sea lock, a pipe structure and its return, the breakwater already
identified as uncosted — all push the same way.

What must change with it:

| Statement | At ₹1.6 lakh crore | At ₹2 lakh crore |
|---|---|---|
| Capital cost per km³ of live storage | ₹6,467 crore | **₹8,083 crore** |
| Ratio against Kalpasar (₹17,068 cr/km³) | 2.64 × | **2.11 ×** |
| Same, after a Kalpasar-equivalent dead storage of 4.886 km³ | 2.12 × | **1.69 ×** |
| Same, after a further 15 per cent for GEBCO intertidal uncertainty | 1.80 × | **1.44 ×** |
| Barrier cost per km, on the present apportionment | ₹1,903 crore | **≈ ₹2,378 crore**, against ₹898 crore |
| Study programme as a fraction of project value | ~0.03 % | **0.02 – 0.03 %** |

The honest form of the comparative claim is therefore: **on the figures available the capital cost
per unit of live storage is between about 1.4 and 2.1 times better than the officially selected
scheme, and the range is dominated by two things this study cannot yet settle — the dead-storage
provision and the bathymetric uncertainty.** Stating a single factor of 2.6 is no longer tenable,
and stating a range with its reasons is a stronger position in front of a reviewer than a point
estimate that invites the sensitivity analysis to be done by someone else.

The note the author asked for should be added at §13.4 and §17.1: *the total is an order-of-magnitude
working figure and may differ materially; the purpose of this document is to test technical
viability, and no financial conclusion is drawn from the total beyond the comparative ratio, which
is stated as a range.*

---

## 8. Adverse findings raised by this note

| # | Finding |
|---|---|
| E1 | The existing flood check is made at a single head and overstates capacity. On a cycle average the 88-bay opening passes about 70,000 cumecs against a PMF of 1,05,000 |
| E2 | The pre-monsoon drawdown the present design silently depends on is 2 m without surge and 3 m with one — 6 to 9 km³ of live storage forgone annually, never previously quantified |
| E3 | At 132 bays the cycle-mean capacity equals the PMF exactly, leaving no redundancy for a failed bay. Either add bays or retain a drawdown as the redundancy and say so |
| E4 | Gap velocity during closure is fixed by the tidal amplitude, not by the width of the gap. Widening the opening does not ease the construction-phase current, and neither does keeping the creek open |
| E5 | The last gap in the line, whichever it is, carries 8.2 m/s on springs and needs 30 t stone. Rock closure of the creek as the final gap is not feasible |
| E6 | Closing at neap instead of spring reduces the required stone from about 30 t to about 3.4 t. No closure programme in the project record is written around the neap cycle |
| E7 | The slack-water window at the opening is about 30 minutes per half cycle on springs. The caisson gate must be designed to close **under flow** against up to 5 m of head; this requirement is stated nowhere |
| E8 | Prawn-pond effluent returned into the reservoir would add of the order of 0.5 ppt of salinity a year. The pond circuit needs its own seaward return conduit |
| E9 | The routing in this note holds the basin area constant at its +5 m value and so flatters every drawdown case. Redo on the stage–area curve before publication |
| E10 | Two sea locks at a −23.8 m sill are a very large capital item absent from Table 17.1, and the one-chamber-plus-maintenance-regime alternative has not been tested against them |

## 9. What is recommended, and what is not decided

**Adopt:** 132 bays; the second lock; the layout of §4.3 that follows from it; the pipe structure and
the reserved pond area, justified on livelihood grounds and carrying its own seaward return; ₹2 lakh
crore with the comparative ratio restated as a range.

**Reverse:** close the creek early rather than last, and drop the claim that either the widening or
the creek eases construction-phase currents.

**Not decided here:** whether to carry redundancy in bays or in drawdown (E3); the closure method
itself, which remains a matter for the priority-1 model and open action 17; the real prawn-farm area
and therefore the real pipe duty; and whether the second lock survives a comparison against a single
chamber with a managed maintenance regime.

**Nothing in this note has yet been carried into the technical submission or the white paper.**

---

*Prepared 4 September 2026. All numerical work in this note is screening-level and is superseded by
the priority-1 two-dimensional hydrodynamic study. Material added on Claude's initiative rather than
at the author's instruction: §5.2 (close early, close at neap, close under flow), §3.4 (redundancy at
132 bays), §5.3 requirements 1 and 2 (seaward return, dyke cutoff), and findings E1–E10.*

---

**Release copy, 11 December 2026.** This copy was prepared for the public archive from the author’s original of the date shown above. It differs from the original only as follows: a link to a private online copy is removed. Nothing else has been changed.
