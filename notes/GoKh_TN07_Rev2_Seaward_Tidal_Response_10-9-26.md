# GoKh TN07 Rev 2 — Seaward tidal response of the closure, station by station

**Date:** 10 September 2026
**Supersedes:** TN07 Rev 1, same date. Rev 1 §9 is withdrawn and replaced by §9 below;
Rev 1 §8's judgement is qualified by §7A. Rev 0's §4 and §5 remain withdrawn.
**Status:** Working note. Not in the white paper and not in the institutional submission.
**Authorship:** Drafted by Claude. All calculation is Claude's. The calibration targets
are his harmonic fits of 4 August 2026; the alignment coordinates, the 3,026.6 km²
reservoir area and the −10.0 m MSL mean bed are his. The gulf plan widths in §7A are
Claude's estimates and are the weakest input in this note. §9 is Claude-initiated.

---

## 1. Origin

His question of 10 September 2026: why S₂ does not appear in the technical submission of
9 September 2026, and whether a recollected split of about +34 per cent on S₂ against
+11 per cent on M₂ can be substantiated. The work extended to the seaward consequences,
then to the communities on both shores, then to three named stations.

## 2. Method

    ∂u/∂t = −g ∂η/∂x − (r/h)·u ;  ∂η/∂t = −h ∂u/∂x
    k² = (ω²/gh)·(1 − i·r/(ω·h)) ;  η(x)/η(0) = cos[k(L−x)] / cos(kL)

Linear friction set physically, not fitted: r = (8/3π)·C_d·U, C_d = 0.0025,
U = 1.0 to 3.0 m/s. Along-axis distance from a mouth at 20.60° N, 111 km per degree:
Hazira 56, Alang 89, A–B–C–D mean 99, Dahej 124, Kalatalav–Aladar 134, present head 189 km.
Calibration targets, Dahej/Hazira amplitude ratio: M₂ 1.4877, S₂ 1.1769.

## 3. The calibration fails, and that is the first result

Best fit reproduces the two ratios only to about 15 per cent, and reverses the ordering:
the model gives M₂ and S₂ nearly equal with S₂ slightly ahead, where the gulf gives
M₂ 1.49 against S₂ 1.18. The likely cause is that estuarine friction is quadratic —
total current is dominated by M₂, so the drag S₂ experiences is set largely by M₂'s
velocity, suppressing S₂. Transfer into M₄ and MS₄ acts the same way. Neither is in a
linear model.

**No constituent-level percentage from this class of model should be published.**
The +34 / +11 recollection is withdrawn: it is not reproducible here, and a model that
cannot reproduce the present-day split has no standing to predict a future one.

## 3A. Linearity test

Linear long-wave theory requires amplitude small against depth. At the barrier line:

| h (m) | spring range | HW above MSL | η/h | verdict |
|---|---|---|---|---|
| present day | 7.39 m | +3.69 m | 0.137 | — |
| 17.5 | 20.79 | +10.40 | 0.594 | **invalid — struck** |
| 22.3 | 15.64 | +7.82 | 0.351 | **invalid — struck** |
| 27.0 | 12.79 | +6.40 | 0.237 | marginal |
| 32.0 | 10.84 | +5.42 | 0.169 | marginal |
| 37.8 | 9.22 | +4.61 | 0.122 | acceptable |

A 20.79 m range on a mean depth of 17.5 m is self-contradictory. Linear models run away
near resonance; estuaries do not. The two upper rows are struck, and Rev 0 was wrong to
quote them as a band. Note the squeeze: the depths at which the model stays valid, 32 to
38 m, are not this gulf's depths, his corrected profile giving a mean bed of −10.0 m MSL
along the line. This is consistent with M₄/M₂ reaching 0.5 at the head (Mandal et al.,
cited in the submission).

## 4. What survives: the sign, and only the sign

For M₂ the quarter wavelength is 175 km at h = 25 m and 207 km at h = 35 m; the present
basin is about 189 km. The frictionless crossover is 29 m, and 23 to 33 m for heads
between 22.1° and 22.4° N. An effective depth above 30 m is not credible here.

**The present gulf is above quarter-wave resonance. Shortening it moves the system toward
resonance. Seaward tidal range rises, it does not fall.** Magnitude is not answerable by
this class of model. Everything below is sign-only.

## 5. The S₂ effect, isolated

Counterfactual: both constituents scaled at the M₂ gain; the difference is S₂'s own share.

| | spring range | neap range |
|---|---|---|
| S₂'s share of the change | +0.09 to +0.52 m | −0.09 to −0.52 m |
| fraction of the total change | 2 to 5 per cent | 2 to 5 per cent |

S₂ deepens the spring–neap modulation and does essentially nothing else. At the barrier
the spring/neap ratio moves from 1.88 to between 1.93 and 2.02, S₂/M₂ from 0.306 to
0.318–0.337. Three places it still changes an answer: the neap closure window (neap range
is 2(M₂−S₂), so S₂'s excess gain takes 0.1 to 0.5 m off the neap — marginally favourable
to TN04); the age of the tide (differential phase −1.9° to +2.0°, spring tides arriving
1.8 h earlier to 2.0 h later after syzygy, sign undetermined); and design spring high
water (S₂ adds 0.05 to 0.26 m above the bulk rise).

**The direction of his recollection was right — S₂ does gain more — but by 4 to 10 per
cent of its own gain, not by a factor of three.** The 34 per cent appearing at h = 37.8 m
sits beside +28 per cent on M₂, not +11 per cent. That is coincidence, not confirmation.

## 6. Consequences for the works

- **Crest.** +13 m was set by the seaward regime, which the barrier itself alters upward.
  Compounds TN02 finding C3.
- **Reversing head.** Designed for a permanent outward head, with C6 flagging piping at
  the seaward toe. If seaward spring high water exceeds FRL +5 m the head reverses each
  cycle, changing filter and cutoff design.
- **Flood routing.** TN04's cycle-mean 1,01,200 cumecs, 96.4 per cent of PMF, assumes a
  10 m spring range. A larger seaward range widens the part of each cycle in which the sea
  stands above the reservoir and nothing discharges. **This figure needs recomputing**,
  and it was already the tightest number in the scheme.
- **Closure stone.** Gap velocity goes as √head and Isbash mass as V⁶, so mass scales as
  range cubed. Amplification builds as the line closes, so the worst case arrives at the
  last gap — the moment the neap lever exists to protect.

## 7. Comparison with the Government's alignment

Kalatalav–Aladar leaves a 134 km basin against A–B–C–D's 99 km, so it sits closer to
quarter-wave resonance in kL terms. At common downstream points the two are within 2 to
6 per cent — spring range at Hazira ×1.83 against ×1.71, at Alang ×1.81 against ×1.83.
That is inside the model's error. **This follows from closing the Gulf of Khambhat, not
from the alignment selected.**

*Caution:* if §5.2 and Table 13.5 argue that A–B–C–D holds a materially better resonance
position, this analysis supports a tie, not an advantage. Settle Table 13.5's basis first.

## 7A. Station analysis — and it is not uniform

Tidal discharge past a station scales as the rate of level change times the plan area
still landward of it. Closure removes 3,026.6 km² of that area, but how much a station
loses depends on how much gulf remains between it and the line.

Plan widths used, Claude's estimates: Hazira 88 km, Alang 58 km, A–B–C–D 47.3 km (his).
Segment areas: Hazira to the line 2,909 km²; Alang to the line 526 km².

**Levels** — M₂+S₂ only; mean sea level is unchanged, so low water falls by the same
amount high water rises:

| station | present MHWS | post-closure MHWS | rise | present MLWS | post MLWS |
|---|---|---|---|---|---|
| Hazira | +2.99 m | +4.13 to +5.49 m | +1.1 to +2.5 m | −2.99 m | −4.13 to −5.49 m |
| Alang | +3.52 m | +4.56 to +6.38 m | +1.0 to +2.9 m | −3.52 m | −4.56 to −6.38 m |

**Currents:**

| station | area factor | range factor | net current | change |
|---|---|---|---|---|
| Hazira | 0.490 | 1.38 to 1.84 | 0.68 to 0.90 | **−10 to −32 %** |
| Alang | 0.148 | 1.30 to 1.81 | 0.19 to 0.27 | **−73 to −81 %** |

Sensitivity of the Hazira result to the assumed gulf width there — the weakest input:

| width at Hazira | 60 km | 70 km | 80 km | 88 km | 100 km | 120 km |
|---|---|---|---|---|---|---|
| current change | −21 % | −17 % | −13 % | −10 % | −6 % | −0 % |

**This qualifies §11.2 of the submission**, which states the seaward horizontal reduction
as large with the sign certain. It is large at Alang. At Hazira it may not be detectable,
and on the wider width assumptions it vanishes. The claim should be restated as varying
with distance from the line rather than as a uniform seaward benefit.

## 8. Judgement, station by station

**Alang. Probably net positive for the operation, negative for fixed assets.**
Beaching works to the highest spring tide, and beaching position on the plot is the
binding constraint on which vessels can be taken; 1 to 2.9 m of extra lift is
commercially significant. Currents fall by roughly three-quarters, and the beaching run
and tow are presently made in strong cross-current — a safety gain, not a marginal one.
Lower low water adds dry cutting time at the seaward end of the plot. Against this,
winch houses, yard walls, plot offices, the shore road and the labour settlements are set
to present HAT and would need raising across roughly 150 plots. That is a one-time
capital cost, not a permanent loss of function. **Rev 1 treated Alang as the sharp
adverse point. On this analysis that is wrong.**

**Hazira. Mildly adverse, and the paper over-claims here.**
Gains: deeper approach at high water, widening the tidal window for laden draft. Losses:
jetty deck levels and topsides set to present datums, with reduced air gap and deck-slam
exposure at extreme high water; saline intrusion further up the Tapi; and the current
reduction the paper claims does not arrive at this station.

**Singanpore Weir. Adverse at the peak, better at the trough, near-neutral sustained.**
The tide grows both ways about an unchanged mean sea level. A Ukai release of the
August 2006 kind lasts days, so sustained backwater is governed by the mean tidal level,
which does not move; the harm concentrates in individual high-water peaks, and there is a
real compensating gain in the troughs, where the river and the city's khadis drain better
than at present. What remains genuinely adverse is the coincidence case — Surat's
embankment freeboard is set on peak stage, not mean — and saline intrusion reaching
further upstream past the weir. **Rev 1 called this "worse, because of Surat". That
overstated it and is corrected here.**

**Overall.** Bad for the works (§6), mixed for the stations, not fatal, and not
differential against the alignment already before Government (§7). The one item that
could still move a headline number is TN04's routing capacity.

## 9. Drafted section for the white paper — Conditions seaward of the closure

*Claude-initiated. Written as present position, with no drafting history and no
self-correction language, so that it can enter Edition 6.1 as it stands. It must also be
entered in Edition 6. Because 6.1 no longer carries a Change Record, the record that this
section originated with Claude belongs in the removal-record file kept outside the paper,
not inside either edition. Magnitudes are deliberately not asserted.*

> **Conditions seaward of the closure**
>
> The barrier changes tidal conditions on the two shores between it and the mouth of the
> gulf. The communities there lie outside the project footprint and receive no allocation
> from the reservoir, and the conditions they work in are therefore recorded separately.
>
> Two changes are expected. Tidal currents fall, because the storage area behind the
> barrier no longer fills and empties through the gulf. Tidal range rises, because the
> shortened residual gulf lies closer to its quarter-wave resonance than the present gulf
> does. The direction of both is established. The magnitude of neither is, and a
> two-dimensional model is required to supply it; this is carried as a study item in
> Section 15.
>
> The reduction in current is not uniform. It is largest close to the barrier, where most
> of the tidal prism has been withdrawn, and falls away seaward, where the remaining gulf
> continues to fill and empty as before. At the southern end of the affected reach the
> reduction may not be measurable. Any benefit attributed to weaker currents should
> therefore be stated for a location, not for the seaward regime as a whole.
>
> The rise in range is about an unchanged mean sea level. High water rises and low water
> falls by a comparable amount. Consequences follow in both directions and neither should
> be presented alone.
>
> On the western shore, from Point A south past Alang, Gopnath and Talaja to Mahuva, the
> balance appears favourable to operations and unfavourable to fixed structures. Ship
> recycling at Alang–Sosiya beaches vessels on the highest spring tides, and beaching
> position on the plot governs which vessels can be taken; a higher spring high water
> raises that limit. Currents on this reach fall substantially, which bears directly on
> the safety of the beaching run. A lower spring low water lengthens dry working time at
> the seaward end of the plots. Against this, yards, winch houses, plot offices, the shore
> road and the labour settlements are set to the present highest astronomical tide, and
> would require raising. Net yards, drying grounds and boat parking at the fishing
> villages on this reach stand in the same relation. These are capital works, and the
> assessment of them belongs with the studies in Section 15.
>
> On the eastern shore, from Point D south through Hazira, Suvali, Dumas, Bhimpore and
> Dandi, the same two changes apply, with the reduction in current smaller here than on
> the western shore. Marine structures at Hazira are set to present datums, and a higher
> high water reduces the clearance beneath jetty decks while a lower low water widens the
> tidal window for laden draft.
>
> The Tapi requires separate treatment. It is tidal to the Singanpore weir, and flood
> behaviour at Surat is governed by the coincidence of releases from Ukai with high tide,
> as in August 2006. Because mean sea level is unchanged, sustained backwater during a
> release of several days is not expected to alter greatly; the change falls on the
> individual high waters, which rise, and on the low waters, at which the river and the
> city's khadis drain more freely than at present. The exposure is therefore to the
> coincidence case rather than to the sustained condition, and freeboard at Surat is set
> on peak stage. A higher high water would also extend saline ingress upstream, on the
> Tapi and on the coastal aquifer of the western shore. Both require study before any
> conclusion is drawn.
>
> The provision made at the eastern landfall for prawn-farm water exchange is affected in
> both directions: a higher spring high water eases gravity exchange but may overtop pond
> bunds set to present levels.
>
> No displacement arises from these changes. They are changes to working conditions for
> communities that receive nothing from the project, and they are recorded so that they
> are examined rather than assumed absent. The same analysis applied to the
> Kalatalav–Aladar alignment gives results within a few per cent at the same locations,
> so the effect follows from closing the gulf and not from the alignment chosen.

## 10. Open actions

1. **Recompute TN04's cycle-mean spillway capacity on a raised seaward spring range.**
   The 96.4 per cent of PMF figure is at risk. Highest priority.
2. Qualify §11.2 so the current reduction is stated as varying with distance from the
   line, not as uniform.
3. Settle the basis of Table 13.5 and check it against §7.
4. Enter §9 in both Edition 6 and Edition 6.1, with the Section 15 study entry, and record
   the Claude origin in the removal-record file outside the paper.
5. Add to the priority-1 brief for IIT Bombay: per-constituent harmonic analysis of the
   post-closure run, M₂ and S₂ separately; the spring–neap consequence; and a statement
   that linear analysis cannot resolve it because quadratic friction governs.
6. Add seaward water level to the priority-1 brief as a question in its own right, not
   only current.
7. Look for post-closure tidal response in the 2022 Kalpasar PFR (Arup, Royal
   HaskoningDHV). If treated there, it is directly comparable.
8. Revisit the crest derivation once the seaward regime is bounded.
9. Develop the Alang finding separately. A scheme that improves the operating envelope of
   the largest constituency able to obstruct it is worth understanding properly before it
   is relied on.

## 11. What this note does not establish

The barrier is not a perfect reflector; the spillway is open for part of every cycle.
Radiation damping at the mouth is absent, overstating every gain. Width convergence is
not represented — a convergent-channel version was built and rejected, driving the fit to
unphysical depths of 4 to 5 m. Coriolis, barrier-face orientation and the two-dimensional
structure of the gulf are absent. The gulf plan widths in §7A are estimates and the
Hazira current result is sensitive to them. The 111 km per degree conversion ignores the
tilt of the gulf axis. Above all, the governing physics is nonlinear and this model is not.
