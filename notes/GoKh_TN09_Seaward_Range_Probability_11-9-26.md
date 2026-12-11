# GoKh Technical Note TN09 — Will the Seaward Tidal Range Rise or Fall after Closure? A Probability Assessment

**Date:** 11 September 2026
**Question put by:** Dilip D. Patel — *"Now we are in dilemma whether tidal range will rise or fall after the dam. Assess the situation in probability term."*
**Analysis:** Claude (desktop session). All modelling, calculation and judgement below is Claude's. The data behind it are named where used.
**Status:** Working note. Nothing here has been carried into the white paper (Edition 6 / 6.1) or the institutional submission.
**Figure:** `GoKh_TN09_Fig1_Spring_Range_Profile_11-9-26.png`

---

## 1. Answer first

| Place (seaward of A-B-C-D) | Probability the spring range **rises** | Most likely change in mean spring range (90% range) |
|---|---|---|
| Hazira | about **85%** | **+1.0 m** on 6.0 m (+0.3 to +1.8 m) |
| Gopnath | about **85%** | +1.2 m on 6.1 m (+0.2 to +2.3 m) |
| Alang | about **85%** | **+1.5 m** on 6.7 m (+0.2 to +2.9 m) |
| Permanent opening (km 19–21, ~21.49°N) | about **80%** | **+1.4 m** on 7.1 m (+0.2 to +2.7 m) |
| Western landfall near Point A (Kuda) | about **70%** | +0.9 m on 7.7 m (−0.3 to +2.1 m) |
| Gulf mouth (Pipavav–Daman latitude) | about **70%** | 0 to +1 m on 5.3 m; the least certain place |

The model itself puts the probability of a rise at 97–99.8% for Hazira, Gopnath, Alang and the opening. The figures in the table are lower because they allow for what a one-dimensional model cannot represent, and for a mixed record from other closures (§7). **A rise is the expected outcome. A fall cannot be ruled out, but it is now the less likely case, at roughly one chance in six or seven.**

The dilemma arose because two effects of the closure pull in opposite directions. The present-day tide records show which one dominates.

---

## 2. Why the record is divided

- **TN07 Rev 0–2 (10 Sep):** rise. It used a linear model with one depth for the whole gulf. It could not reproduce the present S₂/M₂ pattern, and its magnitudes were struck.
- **The 10 Sep test (not adopted as a note):** fall. It varied depth with basin length and used the white paper's prismatic formula, gain = 1/|cos kL|, with the mouth amplitude held fixed. It found the gain falling from 2.25–4.64 (present) to 1.11–1.99 (A-B-C-D).
- **TN08 (11 Sep):** undetermined. It named the two opposing effects: shortening the gulf moves it away from resonance, which lowers the gain; and the closure removes the upper gulf's friction sink, which raises it.

**What TN09 adds:** a test that uses the present-day tide records to decide which effect wins.

---

## 3. The quantity that decides the sign

The two effects are:

1. **Resonance position.** In the undamped limit the gulf sits close to quarter-wave resonance. Cutting it short moves it off the peak, and the range falls.
2. **Removal of the energy sink.** At present, much of the tidal energy entering the gulf is dissipated over the shallow upper gulf north of Dahej and Bhavnagar. After closure that energy is reflected at the barrier instead. The residual gulf becomes a standing wave with its antinode at the barrier, and the range rises.

Which effect wins depends on **how strongly the present gulf is damped**:

- A lightly damped gulf sits on a sharp resonance peak, so effect 1 wins.
- A heavily damped gulf has no sharp peak to fall from, so effect 2 wins.

The degree of damping is not a free choice. The present tide fixes it: how much the tide grows from Hazira to Dahej, how late it arrives, how much less S₂ grows than M₂, and whether the tide keeps growing north of Bhavnagar.

The white paper already makes the relevant assertion on its own account. The FRL +5 m basis (§8.2) rests on the statement that the gulf shoals above Bhavnagar and friction damps the tide there, and cites Mitra et al. (2020) for amplitude peaking at Bhavnagar. A tide that stops growing at Bhavnagar is a damped tide. **That same damping is what makes the closure raise the seaward range.**

---

## 4. Method

**Model.** A nonlinear one-dimensional tidal model of the gulf, written for this note:

- Cross-sections every 2 km from 20.75°N to the head at 22.35°N.
- Each section built from the GEBCO 2026 15-arc-second tile, including the intertidal flats. Water surface area, storage width and conveyance are all computed as functions of water level, so flats flood and dry.
- Quadratic (Manning) friction.
- Forcing by M₂ and S₂ together, so that S₂ experiences the drag set by M₂'s currents. This is the effect TN07's linear model lacked.
- At the mouth, a boundary that admits the incoming ocean tide and lets a chosen fraction *r* of the outgoing wave return:
  - *r* = −1 holds the mouth level fixed (the white paper's assumption);
  - *r* = 0 lets the reflected wave leave the gulf freely.
- **Closure geometry:** the actual A-B-C-D polyline. Every cell north of the line is removed. The oblique line therefore leaves a tapering tidal wedge on the western side, past Alang, closing at Point A.
- Check on the closure geometry: area enclosed below +5 m on GEBCO = 2,928 km², against his 3,026.6 km².

**Present-day observations used to test each run:**

| Target | Value | Source |
|---|---|---|
| Hazira M₂ / S₂ amplitude | 2.20 m / 0.78 m | His 4 Aug 2026 fit to official Hazira predictions 2025–26 |
| Dahej / Hazira M₂ amplitude ratio | 1.488 | Same package, Dahej official tables 2025–26 |
| Hazira → Dahej M₂ phase lag | 39.2° | Same |
| Dahej / Hazira S₂ amplitude ratio | 1.177 | Same |
| Tide stops growing north of Dahej | amplitude at 22.0°N ≤ Dahej | Mitra, Sanil Kumar & Jena (2020); white paper §8.2 |

A fit made here to the Bhavnagar 2026 extrema (M₂ 3.52 m) agrees with the pattern. It was not used as a target.

**Uncertain inputs sampled** (2,880 model runs in all):

- Manning *n* in three zones: south of 21.30°N, 21.30–21.75°N, and north of 21.75°N. Two prior boxes were used, one of them deliberately covering the lightly damped regime, so that the result a fall would require was given a fair chance.
- Under-resolution of the upper-gulf channels in GEBCO: depths north of 21.65°N scaled by 1.0 to 2.0 (his calibration package notes this problem).
- Mouth reflection *r*, from −1 (clamped) to 0 (free).

For each run, the incoming M₂ and S₂ were tuned so that Hazira matches exactly. The run was then scored against the other targets. The closure was then imposed with **the same incoming ocean tide and the same mouth behaviour**, and the change was read **at the same places**.

---

## 5. Results

**Present-day fit.** The runs that score well reproduce the observed pattern:

| Diagnostic | Model | Observed |
|---|---|---|
| Dahej / Hazira M₂ ratio | 1.42 | 1.49 |
| Hazira → Dahej phase lag | 44° | 39° |
| Dahej / Hazira S₂ ratio | 1.23 | 1.18 |
| Head / Dahej M₂ ratio | 0.97 | about 1 or less |

S₂ growing less than M₂ is reproduced. TN07 failed that test.

The fit requires low friction in the middle gulf (*n* ≈ 0.012) and high friction north of 21.75°N (*n* ≈ 0.043). **The upper gulf is a strong energy sink.**

**Lightly damped settings are rejected by the data.** Runs with upper-gulf *n* below 0.015 receive 0.3% of the total weight. They cannot reproduce the observed Hazira–Dahej pattern: their Dahej/Hazira ratios run from 0.26 to 3.3, and their phase lags scatter widely.

**Change at fixed places.** The probabilities below are within the model; the table in §1 is the overall judgement.

| Station | P(spring range rises) | P(M₂ rises) | Ratio after/before, 5 / 50 / 95% | Present → after (median) |
|---|---|---|---|---|
| Mouth, 20.76°N | 1.00* | 1.00* | 1.01 / 1.10 / 1.20 | 5.26 → 5.81 m |
| Hazira | 0.998 | 0.986 | 1.04 / 1.16 / 1.30 | 5.96 → 6.94 m |
| Gopnath | 0.997 | 0.982 | 1.04 / 1.19 / 1.38 | 6.12 → 7.28 m |
| Alang | 0.993 | 0.977 | 1.03 / 1.21 / 1.46 | 6.66 → 8.16 m |
| Opening, ~21.50°N | 0.976 | 0.932 | 1.02 / 1.19 / 1.39 | 7.08 → 8.44 m |
| Near Point A, 21.60°N | 0.869 | 0.765 | 0.97 / 1.11 / 1.28 | 7.71 → 8.57 m |

\*At the mouth the result depends almost entirely on *r*. The data do not constrain *r*, and with *r* = −1 the change there is zero by construction.

S₂ gains 1–15% more than M₂, so the spring–neap contrast deepens slightly. This agrees with the direction found in TN07.

**Absolute levels at the permanent opening** (M₂+S₂ only):

- Mean spring range: 7.1 m now; about 8.4 m after closure (95th percentile 9.4 m).
- Largest range in a 15-day window after closure: median 8.6 m, 95th percentile 9.6 m.
- Mean high water springs: +3.5 m now; about +4.2 m after closure (95th percentile +4.7 m).

---

## 6. Checks

| Check | Result |
|---|---|
| Finer grid (1 km, 30 s), 30 best runs | Same sign everywhere. Rise about 2–3 percentage points smaller (Hazira ×1.15 against ×1.18) |
| Mouth moved to 20.90°N | Same sign; Hazira ×1.17 |
| Closure as a straight wall at 21.49°N (same area) instead of the oblique line | Same sign at Hazira (×1.17). Weaker near the wall: Alang P = 0.91, wall face P ≈ 0.5–0.9 |
| Mouth reflection pushed positive (*r* = +0.3, +0.6) | Larger rise (×1.36 at Hazira). Clamped (*r* = −1) is the least favourable case for a rise, and still gives one |
| Head-of-gulf constraint removed | No change (Hazira 0.998) |
| All tolerances doubled | Hazira 0.989, Alang 0.971, opening 0.95 |
| Independent linear model (frequency domain, same GEBCO geometry, clamped and free mouth, five friction settings) | Rise at every station in all ten combinations: Hazira +9 to +24%, Alang +19 to +58% |
| The same linear model with friction reduced towards zero | Present basin resonant at 12.7 h against M₂ at 12.42 h. **The range then falls** at Alang (×0.49) and near A (×0.32), while Hazira still rises slightly. But such a gulf would show Dahej/Hazira ≈ 4.9, and the tide would still be growing at the head. The observations show neither |

The last line is the whole dilemma in one test. The resonance argument for a fall is correct for a gulf with almost no friction. The Gulf of Khambhat is not that gulf.

---

## 7. Why the 10 Sep test gave a fall

It compared **two different places**: the amplification at the present head (Khambhat, about 190 km in) against the amplification at the new barrier face (about 95 km in).

A fall in that ratio does not mean the tide falls at Hazira, Alang or anywhere else seaward. For a fixed seaward station, the comparison has to be made at that station, before and after. The prismatic, lightly damped formula with a clamped mouth also excluded the dissipation that §3 shows to be the deciding factor.

§11.5's other use of the same formula, comparing A-B-C-D with Kalatalav–Aladar at their own barrier faces, is a separate question. TN08 has already narrowed that one.

---

## 8. Evidence from other closures

| Closure | What happened seaward | Relevance |
|---|---|---|
| Afsluitdijk, Zuiderzee, 1932 (measured) | Tidal range in the remaining Wadden basins **rose**; inlet prisms ended slightly larger than before | Head of a near-resonant basin cut off, as here |
| Minas Passage, Bay of Fundy (modelled; system period 13.3 h) | Blocking or extraction **raises** tides across the Gulf of Maine | Removal of an inner energy sink, as here |
| Severn barrage B3 (modelled, UK Government SEA) | High water **up** 0.2–0.3 m in the far field | Ebb-generating barrage, not a wall |
| Saemangeum, 2006 (measured) | Range outside **fell** slightly | Open-coast dike, not the head of a gulf |
| Isahaya, Ariake Sea, 1997 (measured) | **Mixed**: fall at Oura (inner), none at Misumi, rise at Kuchinotsu (mouth); the dike accounts for about a quarter of the Oura fall | Side embayment, not the head |

The record leans towards a rise where the closed-off part is the dissipative head of a near-resonant gulf. It does not settle the question alone, and it is one reason the overall probability in §1 sits below the model's.

---

## 9. What this bears on (for his decision; nothing has been changed)

1. **Editions 6 and 6.1, §9.6 "Conditions seaward of the closure."** Per the record of 10 Sep, this section states that the range falls. On this assessment that is the less likely outcome. Consider restating it as an expected rise, of the order of 1 to 1.5 m on mean spring range near the barrier and less towards the mouth, with the magnitude left to the 2-D model.
2. **The 9-9-26 submission.** §11.2 says the seaward vertical tide "changes by a modest amount whose sign and magnitude require the two-dimensional model." That position survives. The word "modest" may understate a change of 15–20% in spring range, but no correction to the institutes is needed on this ground. §11.1's "moves the gulf away from resonance" is true as a statement about resonance position. It should not be read as a fall in range.
3. **TN04 spillway capacity (TN07 open action 1).** TN04 assumed a 10 m seaward spring range. This assessment puts the post-closure mean spring range at the opening at about 8.4 m (95th percentile 9.4 m). **The 10 m assumption is on the safe side, and the 1,01,200 cumecs / 96.4% of PMF figure is not undermined by the range change.**
4. **Reversing head across the barrier.** Mean high water springs at the opening stays below FRL +5 m (95th percentile +4.7 m). The highest tides, with N₂, K₂ and K₁ added, may reach or pass +5 m. The C6 filter question therefore stays open for extreme tides only. Compute HAT with the full constituent set before relying on this.
5. **Alang.** A higher spring range means more beaching lift. TN07 §8's judgement of Alang as probably net positive was set aside with the range rise, and it becomes live again, in qualified form.
6. **Closure stone.** Stone mass scales as range cubed, and the rise builds as the line closes. TN08's advantage from the smaller tide at A-B-C-D, and the neap lever in TN04, matter more on this reading, not less.

---

## 10. Limitations

- A one-dimensional model has no Coriolis, no cross-gulf structure, no advective acceleration, and no explicit shelf. The shelf is represented only through *r*, which the data barely constrain.
- The oblique barrier is represented as a tapering channel. That is why results near Point A are the weakest.
- The calibration targets come from official predicted tables, not raw gauge records. The Hazira–Dahej phase lag carries about ±10° of method uncertainty (a fit made here to the Dahej 2024 table lies 12° later than his 2025–26 fit).
- GEBCO intertidal and upper-gulf depths are the weakest geometry. The 21.77°N section is an artefact.
- The spillway is treated as shut to the tide. After closure the residual gulf will infill over decades (Afsluitdijk precedent), which is likely to damp the rise over time.
- The overall probabilities in §1 are a judgement laid over the model result. They are not an output of it.

---

## 11. Proposed open actions

- **Seaward range.** Restate the direction of the seaward range change in Editions 6 and 6.1 §9.6 as an expected rise, magnitude to the 2-D model. His decision.
- **Priority-1 brief.** Ask for the seaward range to be reported **at fixed stations** (Hazira, Gopnath, Alang, the opening, Pipavav, Daman), before and after, with the upper-gulf dissipation calibrated against Dahej and Bhavnagar. Ask for the gain at the new head not to be compared with the gain at the old head.
- **Data.** Obtain one measured tide station north of Dahej (Khambhat, Kamboi or Ambheta) and one at the mouth (Pipavav, Jafrabad or Diu). The first tests the upper-gulf damping on which the sign rests; the second constrains *r*, which controls the far field.
- **HAT.** Compute post-closure HAT at the opening with the full constituent set, to settle the reversing-head question.

---

## Sources

- His 4 Aug 2026 calibration package `GoK_2DH_Boundary_Calibration_Package` (Hazira and Dahej harmonic constants from official 2025–26 predictions).
- `GoK_Bhavnagar_2026_Annual_Extrema.csv` (from `alangshipping-tidetable.pdf`); `GKDT_Tide_Validation_Database_v0.2.xlsx` (Dahej 2024).
- GEBCO 2026 grid, tile n22.5 s20.0 w71.0 e73.0.
- Mitra, Sanil Kumar & Jena, "Tidal characteristics in the Gulf of Khambhat…", *Oceanologia* 62(4), 2020 — amplitude maximum at Bhavnagar.
- Unnikrishnan, Shetye & Michael, "Tidal propagation in the Gulf of Khambhat, Bombay High, and surrounding areas", *Proc. Indian Acad. Sci. (Earth Planet. Sci.)* 108(3), 1999.
- Bosboom & Stive, *Coastal Dynamics*, App. E.3.1 (Zuiderzee closure).
- Garrett, "Tidal resonance in the Bay of Fundy and Gulf of Maine", *Nature* 238, 1972; Hasegawa, Sheng, Greenberg & Thompson, *Ocean Dynamics* 61, 2011.
- DECC, Severn Tidal Power SEA, Hydraulics and Geomorphology topic paper.
- Lee et al., *Journal of Oceanography* 64(5), 2008 (Saemangeum).
- "Decrease in Tide and Tidal Current in Ariake Bay", *Umi no Kenkyu* 13(4) (Isahaya).
- GoKh TN04, TN07 Rev 2, TN08; White Paper Edition 5.1 §§9, 11; Technical Submission 9-9-26 §11.

*Model code and run outputs are held in the session workspace and can be supplied on request.*
