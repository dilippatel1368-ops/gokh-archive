# GoKh Technical Note TN08 — Tidal Comparison of the Two Barrier Lines, and Public Release of the Tide Simulator

**Date:** 11 September 2026
**Question put by:** Dilip D. Patel
**Analysis:** Claude (chat session, claude.ai). All working and judgements below are Claude's unless marked *[D.D.P.]*.
**Status:** Working note. Nothing here has been carried into the white paper (Edition 6 / 6.1) or the institutional submission.

---

## Part A — Tidal consequences of the Kalatalav–Aladar line and the A-B-C-D line

### A1. The question

*[D.D.P.]* M2 amplifies northward in the Gulf of Khambhat and peaks near Bhavnagar, where with the other constituents it produces the largest range. The Government's Kalatalav–Aladar line lies just north of Bhavnagar, east–west, at the latitude of maximum amplitude, and so meets the northward-propagating wave at right angles where it is largest. A-B-C-D lies on average 35.6 km south of it and crosses obliquely. Which is better, considering **consequences of tidal phenomena only**?

The first reply given that morning also compared non-tidal matters (ports, inflow, waves, foundations). That was set aside at his instruction and is not part of this note.

### A2. The two lines

| Line | Coordinates | Orientation |
|---|---|---|
| Kalatalav–Aladar | 21.8067°N 72.0598°E to 21.8071°N 72.6475°E | Near due east–west at 21.807°N |
| A-B-C-D | A 21.633947°N 72.302793°E; B 21.592459°N 72.325500°E; C 21.506212°N 72.387767°E; D 21.338400°N 72.623993°E | Legs at 153°, 146°, 127° |

Offset south of the Kalatalav–Aladar line (1° latitude ≈ 110.7 km):
- A: (21.807 − 21.634) × 110.7 = **19.2 km**
- D: (21.807 − 21.338) × 110.7 = **51.9 km**
- Mean of the ends ≈ **35.6 km**
- North–south span of A-B-C-D: (21.634 − 21.338) × 110.7 = **32.8 km**

### A3. The three premises tested

**Premise 1 — stopping the wave at its maximum is an advantage. Does not hold.**
- A barrier does not absorb the wave; it reflects it. The large tide is a response of the whole gulf. Shetye (1999) described the amplification as quarter-wavelength resonance in a frictional converging channel. Whichever line is built becomes the new head of the resonator, and the seaward range afterwards is set by the length, depth and friction of the gulf that remains. It is not set by whether the wall stands where the old maximum was.
- The latitude of maximum amplitude is not a node of current. Published modelling reports the maximum tidal height near Bhavnagar together with currents above 3 m/s, and a TELEMAC study gives about 10 m range and about 4.5 m/s in water under 20 m deep. The standing-wave picture, in which the highest level sits where the current is weakest, does not apply there. Kalatalav–Aladar is where both the level swing and the current are near their largest.

**Premise 2 — meeting the wave at right angles is an advantage. Does not hold.**
- Wave speed: c = √(gh). For h = 10 m, c = 9.90 m/s; for h = 20 m, c = 14.01 m/s.
- M2 wavelength: L = c × 44,712 s, giving **443 km** to **626 km**.
- The barriers, 47–61 km long, are about one-tenth of a wavelength. The tide acts on them almost as a uniform rise and fall across the gulf, and the angle hardly changes how much of the wave is reflected.
- The flow has no single direction. The gulf axis runs roughly NNE, and the Mandal et al. (2020) HF-radar record shows east–west flow dominating on the western side and north–south flow on the eastern side. Neither line is at right angles along its whole length.

**Premise 3 — the tide at A-B-C-D is smaller than at 21.807°N. Holds.**
- Measured M2 amplitude: Hazira 2.16 m, Bhavnagar 3.34 m.
- Linear interpolation by latitude to 21.5°N, near the permanent opening (Hazira taken at 21.08°N, Bhavnagar 21.77°N):
  2.16 + (21.50 − 21.08)/(21.77 − 21.08) × (3.34 − 2.16) = 2.16 + 0.609 × 1.18 = **2.88 m**
  (Taking Hazira at 21.10°N gives 2.86 m; the ratio is unchanged.)
- Ratio to Bhavnagar: 2.88 / 3.34 = **0.86**.
- The interpolation is crude. It mixes an east-coast and a west-coast station, and the high-water level on the A-B-C-D alignment is still undetermined. The ranking is probably robust; the 0.86 is not.

### A4. Tidal consequences, one by one

**1. Tidal range at the barrier face — favours A-B-C-D (large effect).**
- Closure stone scales with range cubed (TN04): 0.86³ = 0.64, so final-gap stone is about **one-third lighter**.
- Final-gap velocity scales with √range: √0.86 = 0.93, about **7% lower**.
- Reversing head across the barrier, tidal load on the spillway and lock gates, and piping head at the seaward toe fall roughly in proportion, about **14% lower**.
- Lower seaward high water gives more hours each cycle when the sea stands below the reservoir, so cycle-mean gravity discharge is higher. This bears on TN07's open action on spillway capacity.

**2. Seaward tidal range after closure — undetermined.** Two effects oppose each other:
- *Shortening:* a shorter remaining gulf sits further from resonance. A-B-C-D shortens it about 35.6 km more on average, which lowers the gain.
- *Loss of friction:* the reach between the lines, with currents of 3–4.5 m/s, is a main energy sink, and frictional loss grows with the cube of velocity. A-B-C-D removes it, so more incoming energy is reflected rather than dissipated, which raises seaward range.

TN07 found the two lines within a few per cent at the same downstream points, but with a simple model. The net direction needs the 2-D tidal model. No advantage may be claimed for either line.

A lower seaward range would not simply be favourable either. It shrinks about an unchanged mean sea level:
- lower high water reduces seaward flooding and overtopping;
- higher low water shrinks the intertidal zone, including mudflat and mangrove fringe;
- it reduces the spring high water on which Alang beaches ships;
- it shortens the high-water window for deep-draught port calls.

**3. Current along the barrier face from the oblique alignment — favours Kalatalav–Aladar (moderate, manageable).**
- High water does not reach both ends of A-B-C-D together. In a purely progressive wave the difference over the 32.8 km span would be 32.8/626 × 745 min = **39 min** to 32.8/443 × 745 min = **55 min**. The real gulf is partly standing, so the difference is less.
- During construction this drives flow along the line. TN02 finding C7: on the C-D leg about 60% of the current runs along the crest.
- After closure, the water in the wedge between the A-B leg (153°) and the shore towards Alang (roughly 206° from A, on approximate coordinates) fills and drains along the face. That is a permanent along-toe current needing scour protection.
- Kalatalav–Aladar is not free of this. If the western-side east–west flow extends to 21.8°N, its western end also meets flow along its face.

**4. Tidal prism cut off — favours Kalatalav–Aladar (moderate).**
- A-B-C-D encloses more tidal area and cuts off a larger prism.
- Flows through the gaps are larger in the intermediate stages of closure, while gap velocity still depends on gap area. The final gap is governed by tidal head, where item 1 applies.
- After closure the seaward gulf has more to readjust. On the Afsluitdijk precedent, that means a larger and longer landward sediment import.

**5. Seaward current change — larger under A-B-C-D; favourable or adverse by place.**
- This follows from continuity and does not need a model. The tidal current through any seaward section is carried by the tidal area landward of it. A-B-C-D removes more of that area, so at every seaward point (Alang, Hazira, the Tapi mouth) currents fall more than under Kalatalav–Aladar.
- Where weaker currents help: less erosion and scour, easier berthing, gentler water at the Alang yards.
- Where they harm: channels and harbour basins silt faster, less flushing and dilution in the Tapi estuary and off Hazira, and weaker currents for stationary bag-net (dol) fishing.
- TN07's pattern: about three-quarters reduction at Alang, a tenth to a third at Hazira. A-B-C-D gives a larger favourable change at Alang and a larger adverse change at Hazira and the Tapi.
- Impact assessment measures departure from the present state. On currents, A-B-C-D departs further.

**6. Overtide distortion and flood dominance — probably favours A-B-C-D (low confidence).**
- Overtides (M4 and others) grow where tidal amplitude is large relative to depth, and M4 at present strengthens towards the head of the gulf.
- A-B-C-D makes the new head a deeper, lower-amplitude section, while Kalatalav–Aladar leaves more of the shallow, strongly distorted reach tidal. That suggests weaker flood dominance seaward of A-B-C-D.
- Not tested: no depth profile along the Kalatalav–Aladar line was available.

**7. Common to both lines.**
- The tide and bores in the upper gulf and river mouths are extinguished.
- Amplification builds as the gap closes, so the worst tidal conditions come at the last gap. The neap-closure lever (TN04) matters equally for both.

### A5. His follow-up and the answer

*[D.D.P.]* Amplitude change and current change are the two crucial considerations; amplitude "points to A-B-C-D" and the current finding is neutral, so doesn't that make A-B-C-D the clear winner?

Answer: **no, not on those two.**
- On amplitude, the shortening effect is one half of an opposing pair; the removed friction sink pushes the other way. The seaward amplitude result is undetermined, and a lower seaward range is itself mixed in effect.
- On current, the direction is certain: A-B-C-D reduces seaward currents more. But a larger change is a trade, favourable at Alang and adverse at Hazira and the Tapi, not an advantage.
- A-B-C-D's clear tidal advantage lies **at the barrier** (item 1), not in the seaward gulf.

### A6. Verdict

| Tidal consideration | Verdict | Strength |
|---|---|---|
| Range at the barrier: closure stone, heads, gate loads, discharge window | A-B-C-D clearly better | Large |
| Seaward amplitude change | Undetermined; lines close | Needs 2-D model |
| Seaward current change | Larger under A-B-C-D: favourable at Alang, adverse at Hazira and the Tapi | Direction certain |
| Along-face current from the oblique alignment | Kalatalav–Aladar | Moderate, manageable |
| Prism cut off: intermediate closure flows, seaward readjustment | Kalatalav–Aladar | Moderate |
| Overtide distortion / flood dominance | A-B-C-D, probably | Low confidence |

On tidal grounds alone the southern line is better on balance, because the consequences that decide whether the barrier can be closed and held scale with the range at the line. The reason is not that it stops the wave before amplification, and not the angle.

**Arguments not to be used in the papers:** "the Government stops the wave at its maximum; A-B-C-D stops it before it amplifies", and any claim of advantage from meeting the wave at right angles or obliquely. A CWPRS reviewer would answer both with reflection and with the coinciding current maximum.

**Suggested wording** (Claude's draft, not yet adopted):

> "The A-B-C-D line meets a smaller tide, which reduces the closure difficulty and tidal loading of the works. Seaward of the closure, its effect on tidal range is of the same order as the Kalatalav–Aladar alignment; its effect on currents is larger, favourably near Alang and adversely near Hazira and the Tapi estuary, and requires quantification by the 2-D tidal model."

### A7. Limitations

- The 0.86 amplitude ratio rests on a linear latitude interpolation between stations on opposite coasts.
- The seaward amplitude direction depends on two opposing effects not quantified here.
- The wedge geometry at A uses an approximate Alang position.
- The overtide point is qualitative and untested.
- Literature figures below were taken from abstracts and search snippets and must be confirmed against the source pages before citation.

### A8. Sources

- Shetye, S. R. (1999), as cited in Nayak, R. K. & Shetye, S. R. (2003), "Tides in the Gulf of Khambhat, west coast of India", *Estuarine, Coastal and Shelf Science* — quarter-wavelength resonance in a frictional converging channel; about threefold semi-diurnal amplification from mouth to head.
- "Tidal characteristics in the Gulf of Khambhat, northern Arabian Sea — based on observation and global tidal model data", *Oceanologia* (2020) — measured M2: Daman 1.72 m, Hazira 2.16 m, Bhavnagar 3.34 m (harmonic analysis 3.33 m).
- Kumar, J. S. & Balaji, R., "Tidal Hydrodynamics along Gulf of Khambhat" (TELEMAC-2D) — composite tide range about 10 m at Bhavnagar in water under 20 m deep; currents about 4.5 m/s.
- "Circulation in the Gulf of Khambhat — A Lagrangian Perspective", *J. Mar. Sci. Eng.* 8(1):25 (2020) — maximum current speeds near Dahej and Bhavnagar; amplification attributed to resonance, geometry and friction.
- Mandal et al. (2020), HF radar — in `GoK_HFRadar_Tidal_Currents_Mandal2020.csv`.
- GoKh TN02, TN04, TN07 Rev 2.

---

## Part B — Public release of the GoKh Tide & Current Simulator

### B1. The question

*[D.D.P.]* If "on amplitude, the answer is not yet known", should the GoKh tide simulator not be made public, even free?

### B2. The answer

**No. It may be made public.** The two statements answer different questions.
- The simulator predicts **today's** tide at a place and time. It is built on harmonic fits to measured records: 12 constituents at Dahej, 14 at Hazira, with Schureman nodal factors. The regime it predicts exists and can be checked against gauges.
- "Not yet known" concerns the tide **after a barrier that does not exist**. Only a 2-D hydrodynamic model with the barrier in place can answer that. Uncertainty about it takes nothing away from present-day prediction.

*[D.D.P.]* Accepted, 11 September 2026.

### B3. Conditions to meet before public release

These are Claude's recommendations and have not yet been applied.

1. **Present-day conditions only.** If any view shows a with-barrier or post-closure case, remove it from the public version or label it plainly as illustrative.
2. **State validated accuracy per region.**
   - Hazira: 7.56 / 8.1 = 0.93, about 7% low.
   - Bhavnagar: 10.3 / 11.6 = 0.89, about 11% low.
   - North of Dahej it is weaker, because there is no Bhavnagar harmonic fit yet.
   
   Add a short plain-language note per region alongside the uncertainty collar.
3. **Label currents as indicative.** Level predictions are fitted to measured tides; current predictions are not yet calibrated against measured currents. Calibration input exists: the Green Buoy and South Buoy series in `Hazira_port_prediction_2025_2026.xlsm`. Until calibrated, state this or hold currents back.
4. **Not for navigation.** State that official tide tables and port notices govern safety of navigation.
5. **Keep it neutral.** Carry no GoKh project advocacy in the public tool.

The same five conditions apply to `Khambhat_Tide_App` (the fishermen's app), which is already reachable from its link.

---

## Part C — Entries to merge into the working files

This note was written in a claude.ai chat session, which cannot reach the author’s working folder. The entries below are to be merged in the next desktop session.

### C1. For GoKh_SESSION_LOG.md

> **11 Sep 2026 (claude.ai chat)** — Tidal-only comparison of the Kalatalav–Aladar and A-B-C-D lines, and public release of the tide simulator. Recorded as TN08.
> - Stopping the wave at its maximum, and meeting it at right angles, found to be no merit.
> - The lower tide at A-B-C-D (M2 ratio about 0.86) gives a clear advantage at the barrier: stone about one-third lighter, heads and loads about 14% lower, longer discharge window.
> - Seaward amplitude change is undetermined (shortening versus loss of the friction sink). Seaward current reduction is larger under A-B-C-D, favourable at Alang and adverse at Hazira and the Tapi.
> - Along-face current and larger prism count against A-B-C-D.
> - Verdict: better on tidal grounds on balance, not a clear winner in the seaward gulf.
> - Simulator may be published; five release conditions set out in TN08 Part B. D.D.P. satisfied.
> - The non-tidal comparison given first was set aside at his instruction.

### C2. For CLAUDE.md — decision log

> 11 Sep 2026 — Do not argue that A-B-C-D "stops the wave before it amplifies", or claim advantage from the angle at which a line meets the tide. A-B-C-D's tidal advantage is stated as the smaller range at the line and what follows at the works. Its seaward amplitude effect is stated as of the same order as Kalatalav–Aladar, and its seaward current effect as larger, favourable near Alang and adverse near Hazira and the Tapi (TN08).
>
> 11 Sep 2026 — The GoKh Tide & Current Simulator may be made public, free, subject to the five conditions of TN08 Part B.

### C3. For CLAUDE.md — open actions (next free numbers)

> - Measure the spring-range ratio between A-B-C-D and 21.807°N: paired tide gauges, one near the permanent opening (km 19–21) and one near Kalatalav, for at least one lunar month. *(Claude's recommendation, not yet adopted.)*
> - Scan Edition 6.1, Edition 6 and the institutional submission (including §5.2 and Table 13.5) for any claim of a resonance, amplification-position or orientation advantage for A-B-C-D; narrow it to the TN08 A6 wording.
> - Priority-1 2-D tidal model brief to run both alignments and report: seaward range; seaward currents at Alang, Hazira and the Tapi mouth; along-face current on the A-B leg; and the effect of removing the friction sink between the lines.
> - Before public release of the simulator and the fishermen's app: apply TN08 Part B conditions 1–5, and calibrate currents on the Hazira buoy series.

---

**Release copy, 11 December 2026.** This copy was prepared for the public archive from the author’s original of the date shown above. It differs from the original only as follows: a local computer folder path is replaced by a general reference to the author’s working folder. Nothing else has been changed.
