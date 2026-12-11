# GoKh — Technical Note TN02
## Composition of the ABCD barrier across the Gulf of Khambhat

**Dated 31 August 2026.** Prepared by Claude at Dilip D. Patel's request.
**Status: draft for challenge. Nothing in this note has been carried into the white paper.**

> **Claude-initiated material.** Per the working convention in `CLAUDE.md` §7, everything
> below is added on Claude's initiative in response to the question "suggest the composition
> of the barrier ABCD". Six adverse findings are raised against parameters currently in
> `CLAUDE.md` §2. They are listed in §9 and none has been accepted.

**Sources used:** `CLAUDE.md` (29 Aug 2026), `bathymetric_profile_dam_alignment_abcd.html`
(GEBCO 2026 per-km bed levels along the alignment), `GoK_HFRadar_Tidal_Currents_Mandal2020.csv`
(Mandal et al. 2020), `DAM AND SPILLWAY.docx`, and the 2022 Kalpasar PFR findings recorded at
`CLAUDE.md` §4b.

---

## 1. The premise, examined

The question contains two propositions:

1. the Gulf of Khambhat has a soft foundation;
2. over a soft foundation one should build a light and flexible structure.

**Proposition 1 is true in places and not in others**, and the places matter. The 28 kN/m²
net SBC in `CLAUDE.md` §2 comes from BH-4, soft marine silty clay. But the Government's 2022
PFR (finding B2, §4b) describes the marine reach on its own line as *silty sand of varying
density down to −28 m MSL*, with clay only in pockets and at the intertidal margins. If that
also holds on ABCD — and ABCD crosses a deeper, faster channel than the Kalpasar line does —
then the deep reach is **not** soft-clay ground, and the governing problems there are
liquefaction and scour, not bearing capacity. The soft clay is real, but it is most likely
on the **intertidal flats at both ends**, not in the middle.

**Proposition 2 is half right.** "Flexible" is correct without qualification. "Light" cannot
be achieved by choosing a lighter material, and the arithmetic shows why.

### 1.1 What the foundation is actually asked to carry

Take the deep reach: bed −24 m MSL, crest +13 m MSL (`CLAUDE.md` §2). That is 37 m of fill,
24 m of it submerged. The increase in effective vertical stress at foundation level is

```
Δσ' = 24 m × (20 − 10.25) kN/m³   +   13 m × 20 kN/m³
    = 234 + 260
    = 494 kPa
```

and even in the shallowest marine reach (bed −5 m):

```
Δσ' = 5 × 9.75 + 13 × 20 = 309 kPa
```

Against a net allowable of 28 kPa these are **18× and 11×**.

No change of fill material closes a gap of that size. Placed rockfill is ~21 kN/m³, hydraulic
sand ~19–20, compacted clay ~19. Even an exotic lightweight fill at 8 kN/m³ — foamed glass,
expanded clay — would still deliver ~200 kPa over 37 m once the part above water is counted,
and would float, erode under a 3–4 m/s current and cost more than the whole project. Lightweight
fill is a road-embankment-on-peat technique. It does not scale to a 47.3 km marine barrier.

### 1.2 Why the "SBC" number is the wrong criterion anyway

A net safe bearing capacity to IS 6403 is a **shallow-footing** number: a footing of stated
width, a stated depth, FOS 3. It is not the right check for a 200 m wide embankment, and
carrying it into the white paper as though it were invites a reviewer to make exactly the
comparison in §1.1 and conclude the scheme is impossible.

The correct checks for an embankment on soft ground are four, and none of them is "SBC":

| Check | Governs |
|---|---|
| Undrained stability of each construction stage | how fast you may build |
| Consolidation settlement and its rate | crest over-build, and when the rail can be laid |
| Liquefaction | the sand reaches, under seismic and cyclic wave loading |
| Scour at the toe | the whole structure, in a 3–4 m/s tide |

**Recommendation: retire "net SBC 28 kN/m²" from the white paper's embankment discussion**
and replace it with an undrained shear strength (c<sub>u</sub>) profile. Back-figuring from
the number you already have:

```
q_net,allowable = 28 kPa,  FOS 3   →   q_net,ultimate ≈ 84 kPa
undrained strip bearing:  q_net,ult = 5.14 c_u
                          c_u ≈ 84 / 5.14 ≈ 16 kPa
```

16 kPa is very soft clay — consistent with intertidal Khambhat mud, and a defensible starting
value until real borelogs arrive.

### 1.3 The number that actually controls the design

From that c<sub>u</sub>, the height of fill that can be placed **in one go** before the
foundation fails:

```
H_first lift = 5.14 c_u / (γ_fill × FOS)
             = 5.14 × 16.3 / (19 × 1.3)
             = 3.4 m
```

**About three metres.** Then you stop, and wait for the clay underneath to consolidate and
gain strength, and place another three.

This is the honest translation of "light". You cannot make the finished structure light.
You can only make it **arrive slowly**, in lifts the ground can accept, with drainage that
lets the clay convert each lift into strength for the next. Over the soft reaches, a 19 m to
25 m embankment is six to eight stages. With prefabricated vertical drains at 1.2–1.5 m
triangular spacing each stage consolidates in roughly 3–6 months, so **3–4 years of staged
construction per soft reach**, running in parallel along the line. That is the schedule
driver for the whole project, and it should be stated as such.

"Flexible", by contrast, is free and you should take all of it — see §4.

---

## 2. The line is not one structure — reach segmentation

Read off the per-km GEBCO bed levels in `bathymetric_profile_dam_alignment_abcd.html`
(mean bed over the 47.3 km = **−10.0 m MSL**):

> **Corrected 1 Sep 2026.** The km 43–47 values in that profile file were wrong: the series
> ended at −11.1 m, showing the line finishing under water. Re-extraction from the GEBCO 2026
> tile along the same polyline gives −5.5, −10.7, −10.8, −2.2, +3.0 — a tidal creek at km 43–46
> and then landfall at Point D at about +3 m MSL. km 0–42 are confirmed unchanged to 0.32 m
> RMSE, so R1 to R6 below and every conclusion drawn from them stand. R7 is restated. Mean bed
> over the line corrects from −10.3 to −10.0 m MSL.

| Reach | Chainage from A | Bed level | Height to crest +13 | Ground expected | Governing problem |
|---|---|---|---|---|---|
| **R1** shore tie, Kuda | 0–2 km | +7.6 to +1.6 | 5–11 m | land / high flat | conventional; nothing special |
| **R2** west intertidal flats | 2–6 km | −3.7 to −9.2 | 17–22 m | **soft clay** | staged loading, settlement |
| **R3** mid subtidal | 6–16 km | −10.7 to −16.3 | 24–29 m | mixed silty sand / clay | staged loading + scour |
| **R4** deep channel | 16–26 km | −15.2 to **−24.8** | 28–38 m | **silty sand**, dense-ish | **liquefaction, scour, closure** |
| **R5** eastern ramp | 26–33 km | −15.2 to −5.4 | 18–28 m | mixed | as R3 |
| **R6** eastern shoal flats | 33–43 km | −6.3 to +2.1 | 11–19 m | **soft clay** | as R2; shallowest reach |
| **R7** Dandi approach | 43–47.4 km | −5.5 to −10.8, then **+3.0 at D** | 10–24 m | mixed, mobile; tidal creek km 43–46 | shoreline dynamics at D; **a second deep gap at closure** |

Note the shape of the line: two soft, shallow, *cheap* reaches (R2 and R6 — these are the two
amber "start rockfill here" bands on your own profile chart), a single deep channel between
km 16 and 26 that contains almost all of the difficulty, and ramps either side.

### 2.1 Fill volume — the reason material choice matters

Taking crest +13 m, a 45 m crest (4-lane divided highway plus twin rail), and combined side
slopes 1V:3H seaward / 1V:2.5H landward, integrated km by km over the real bed profile:

```
V = Σ [ 45·H + 2.75·H² ] × 1000 m
  = 1000 × [45 × 1,119.6  +  2.75 × 28,678.7]
  ≈ 129 × 10⁶ m³
```

Add 10–15% for over-placement, settlement compensation, scour-fill, toe berms and stabilising
berms on R2/R6: **≈ 145–150 Mm³**. For scale, the Saemangeum seawall (33.9 km) used about
123 Mm³ — so ABCD is the same order, about 20% larger, on worse ground and a much larger
tidal prism.

Now split it. The armour, underlayer and filter form a shell about 4 m thick over both slopes:

```
rock shell ≈ Σ [(√10 + √7.25) · H · 4.0 m] ≈ 26 Mm³
plus toe aprons, scour protection and closure stone      ≈  8 Mm³
                                                    rock ≈ 34 Mm³  (≈ 90 Mt)
                                            core (sand)  ≈ 100–115 Mm³
```

**That split is the single most important design decision in the barrier.** A "full-body
rockfill dam" — the description currently in `CLAUDE.md` §1 — asks for 130+ Mm³ of quarried
rock. A sand-cored, rock-armoured section asks for about 34 Mm³ and takes the other
100 Mm³ from dredged marine sand, which can be won from inside the future reservoir (where
removing it *adds* storage) and placed hydraulically at a fraction of the cost.

90 Mt of quarried rock over a ten-year build is still 9 Mt/yr and remains the largest single
supply-chain risk in the project. This is precisely what GERI activity 1/14 (construction
materials for the Kalpasar dam) covers — it strengthens open action 14.

**Recommendation: change the project's own description of itself from "rockfill dam" to
"sand-cored embankment barrier with rock armour".** It is the Afsluitdijk and Saemangeum
form, it is cheaper, it is lighter per cubic metre, it drains freely so pore pressure does
not build in the fill, and it is what the material availability actually permits.

---

## 3. The recommended composition, by cross-section type

Four types cover the seven reaches.

### Type A — soft-clay flats (R2 and R6; ~14 km of the line)
*This is the reach where your "light and flexible" instinct is exactly right.*

From the bed upward:

1. **Strip and displace.** Where the soft mud is less than ~4 m thick, displace it entirely
   by end-tipping a rock toe bund and letting the mud wave squeeze out. Cheaper and more
   reliable than trying to float on it. Where it is deeper, do not attempt displacement.
2. **Basal reinforcement.** A high-strength woven geotextile (300–800 kN/m, both directions)
   over the full base width, with an overlying geogrid, laid before any fill. This is what
   stops the embankment splitting laterally on 16 kPa clay, and it is the cheapest FOS you
   will ever buy.
3. **Fascine / willow mattress** over the geotextile in the tidal zone — the Afsluitdijk
   detail, still the best answer to a mattress that must be laid in a current and then
   ballasted.
4. **Prefabricated vertical drains (PVDs)** at 1.2–1.5 m triangular spacing to 15–25 m depth,
   driven through a 1.0 m sand blanket that acts as the horizontal drainage layer.
5. **Core: hydraulically placed dredged marine sand**, in lifts of ~3 m (§1.3), with
   settlement plates, piezometers and inclinometers on every 500 m and a stop-go rule tied to
   measured pore pressure — not to a programme date.
6. **Wide stabilising berms** at about +1 m and −4 m, giving effective outer slopes of
   1V:5H to 1V:8H. Berms are how you keep the *stress* down even though the *weight* cannot
   come down.
7. **Graded filter and armour**, sized in §5.
8. **Consider geotextile sand containers / geotubes** for the working platform and the
   temporary bund in the tidal zone. Indian precedent exists: the Pentha (Odisha) geotube
   seawall, built by NIOT — the same NIOT that holds the Kalpasar dam-corridor bathymetric
   surveys (open action 14). Worth one letter that asks for both.

### Type B — mid subtidal (R3, R5, R7; ~22 km)

As Type A but: PVDs only where clay thickness demands them; core placed by trailing suction
hopper dredger, pipeline or rainbow; prefabricated **filter mattresses** (geotextile-and-gravel,
or bitumen-bonded) in place of fascine, laid from a mattress vessel and overlapping, extended
well beyond both toes; slopes 1V:3H with a single berm.

### Type C — deep channel (R4; ~10 km)
*Here "light" is actively wrong. Mass is what holds the structure against a 3–4 m/s current.*

1. **Dredge off the loose surface mantle** to a competent horizon.
2. **Ground improvement against liquefaction** — vibro-compaction of the in-situ silty sand
   to a relative density of 70–80%, or stone columns where it is too silty to densify by
   vibration alone (stone columns do double duty as drainage). This is the Eastern Scheldt
   method and the reason that barrier's piers stand on dredged marine sand in a tidal
   current. `CLAUDE.md` open action 13 already points at it; this note is the design content
   that action was asking for.
3. **Prefabricated filter mattresses**, ballasted, laid across the full footprint plus
   100–200 m aprons on both sides against the ≥12 m design scour.
4. **Rockfill core, bottom-dumped from split-hopper barges** — not hydraulic sand. Sand will
   not stay put at these velocities during construction.
5. **Graded transition layers** satisfying the filter rule D₁₅(filter) / D₈₅(base) < 4–5,
   in two stages, quarry-run 5–300 kg.
6. **Heavy armour**, §5.
7. **The permanent opening — spillway, ship lock and road/rail tunnel — belongs in this
   reach.** See §6; this is the most consequential recommendation in the note.

### Type D — shore ties (R1 at Kuda, R7 tail at Dandi)

Conventional zoned earthfill: rolled clay or clay-silt core with sand shells, cut-off trench
to a competent stratum, rock armour on the reservoir face above +2 m, and a generous
transition wedge into the marine section. At D the Surat shoreline is mobile (Tapi, Kim and
Mindhola outfalls) and the tie-in needs its own erosion study.

---

## 4. Making it flexible — the part of the premise that holds completely

Concrete detailing rules that follow from a foundation that will settle 1–3 m over decades:

- **No continuous rigid element along the axis.** No structural-concrete core wall, no
  continuous sheet-pile spine. If a cut-off is used it must be **plastic concrete**
  (cement–bentonite, low modulus, high strain capacity), and only where it can key into
  something.
- **Every rigid structure gets a transition.** At the spillway, the lock and the tunnel
  portals, a 100–200 m graded transition wedge, a separation membrane or diaphragm wall
  between embankment and structure, and approach slabs on the road and rail.
- **Rail is the intolerant element**, not road. Options: build the embankment 3–5 years
  ahead of the track and surcharge it; or carry the rail on a piled slab through R2 and R6,
  accepting that this reintroduces the rigidity you were avoiding. This trade-off is not
  currently anywhere in the project record and should be.
- **Design the crest to be topped up.** Carry a sacrificial 1.5–2 m of crest fill and plan
  re-levelling campaigns at 5, 10, 20 and 40 years. The Afsluitdijk has been raised
  repeatedly; that is not a failure of the original design, it is the design.
- **Free-draining shell.** The head across the barrier reverses in magnitude twice a day
  (§7); a shell that cannot shed pore pressure at that frequency will fail on the outer
  slope regardless of armour size.

---

## 5. What the NW–SE orientation does

Computed from the A–B–C–D coordinates in `CLAUDE.md` §2:

| Leg | Length | Azimuth | Note |
|---|---|---|---|
| A–B | 5.15 km | **153°** | SSE — the most nearly north–south leg |
| B–C | 11.51 km | **146°** | |
| C–D | 30.72 km | **127°** | SE — nearly two-thirds of the whole line |
| A–D chord | 46.8 km | 135° | polygonal length 47.4 km |

Now set that against Mandal et al. (2020), HF radar, in the file you already hold: *"zonal
(east–west) current amplitudes exceed meridional on the western side of the gulf; meridional
exceed zonal on the eastern side."*

**Consequence — the two ends of the barrier are attacked differently.**

- Near **A** (west), the current is predominantly east–west. The A–B leg lies at 153°, so the
  flow meets it close to **normal**. Normal attack is the easier case: full head difference,
  but no systematic along-crest drag.
- Along **C–D** (east), the current is predominantly north–south. Against a crest at 127°,
  a north–south flow makes an angle of about **53°**, giving

  ```
  normal component      = sin 53° = 0.80 × V
  along-crest component = cos 53° = 0.60 × V
  ```

  **A 60% along-crest component over 30.7 km.** That is a real and specific design driver
  and I have not seen it stated anywhere in the project record. It means: during construction,
  placed material migrates along the line before it settles; scour holes form asymmetrically
  and obliquely rather than as a symmetric trench; the toe apron must be wider on the
  downstream-oblique side; and the closure gap jet will not be square to the line.

  It is also an argument in favour of the alignment, not against it: an oblique line converts
  part of the flow energy into along-crest flow that never has to be resisted head-on, and
  47.4 km on this bearing crosses the gulf where the Government's near-east–west line needs
  60.7 km.

### 5.1 Wave climate and armour size — both faces

**Seaward (SW-facing) face.** The PFR quotes Hs 5.2 m in the outer channel, 2.98 m central,
at 21.807°N. ABCD is 35.6 km *south* of that and more exposed, so **do not transfer** the
figures — but a design band of Hs 3–5 m is the right order for a first sizing. Hudson, rough
angular rock, two layers, K_D = 4, slope 1V:3H, ρ_r 2650, Δ = 1.585:

```
W = ρ_r Hs³ / (K_D Δ³ cot α)

Hs 3.0 m →  1.5 t
Hs 4.0 m →  3.6 t
Hs 5.2 m →  7.8 t
```

So **3–8 t primary armour** on the seaward face. Where rock of that size cannot be won
economically, concrete armour units (cubes, Accropode, tetrapods) — with the honest note that
a 47 km line of precast units is a very large casting programme in its own right.

**Reservoir (NE-facing) face.** This face is *not* sheltered. The impounded reservoir is
3,334.7 km² and gives a fetch of order 80 km down onto the dam under a winter northerly.
Fetch-limited (SMB):

```
Hs = 0.0016 √(gF/U²) · U²/g
F = 80 km, U = 15 m/s → Hs 2.2 m
F = 80 km, U = 20 m/s → Hs 2.9 m
```

giving armour of **0.9–1.5 t** on the inner face. Not nominal riprap — real armour, with a
berm at about +2 m and protection carried well below the drawdown level. This is the
mechanism §8.3 of the white paper already flags for the new lake's soft-clay banks; the dam's
own inner face is subject to the same thing and needs sizing for it.

### 5.2 Freeboard — and why crest +13 m is probably not enough

`CLAUDE.md` §2 lists crest +13 m "to be reviewed against revised FRL". The review should note
that the crest is not set by the FRL at all — it is set by the **seaward** side:

```
HAT (say)                     +6.0 m      (or +5.5 — open action 12)
1-in-100 cyclone surge        +3.5 m      Gulf of Khambhat funnels surge
sea-level rise to 2100        +0.7 m
                              ------
design still-water level      +10.2 m
wave run-up Ru2%, 1V:3H rough permeable, Hs 4 m
  ≈ 1.0–1.5 Hs                +4 to +6 m
                              ------
crest, no wave wall           +14 to +16 m
```

The reservoir side gives only +6.0 + ~3.6 = +9.6 m, so it does not govern.

**And freeboard is the most expensive parameter in the section.** Re-running the volume
integral at crest +16 instead of +13:

```
crest +13 → 129 Mm³
crest +16 → 155 Mm³      (+26 Mm³, +20%, for 3 m)
```

Which is the case for a **recurved concrete wave wall** on the crest: 2–3 m of wall buys
the same overtopping performance as 3 m of fill across 47.3 km, at perhaps a twentieth of the
volume. It is also a rigid element on a settling embankment, so it must be built in short
articulated panels with re-levelling joints — buildable, but it must be designed as a
maintained item from day one.

---

## 6. The problem that outranks composition: closing the line

This is the finding I would put first if the note were reordered by importance.

The Gulf of Khambhat has one of the largest tidal prisms in the world, and the barrier has to
be closed **against** it. Order of magnitude, using the water spread at FRL and a spring range
at the line of 9–11 m:

```
mean area between MLWS and MHWS  ≈ 2,000–2,800 km²
spring range                     ≈ 9–11 m
prism per half cycle             ≈ 18–28 km³
half cycle                       = 6.21 h = 22,356 s

mean discharge through the line  ≈ 0.8–1.25 million cumecs
peak (× π/2)                     ≈ 1.3–2.0 million cumecs
```

For comparison, the PMF the spillway is designed for is 105,000 cumecs. **The tidal discharge
through the line during construction is 10–20 times the design flood.**

As the gap narrows, that discharge is forced through a shrinking section and the flow goes
critical:

```
V_max ≈ √(2g·Δh)      Δh 2 m → 6.3 m/s;  Δh 4 m → 8.9 m/s;  Δh 5 m → 9.9 m/s
```

Isbash stone size for those velocities (C = 1.2, Δ = 1.585):

```
6 m/s  → d 0.80 m  ≈  1 t
8 m/s  → d 1.43 m  ≈  5 t
10 m/s → d 2.23 m  ≈ 21 t
```

**Conclusion: the final gap cannot be closed by tipping rock into it.** 21 t stone, delivered
into a 10 m/s jet, in the quantities required, is not a construction method. Two things follow,
and they are the design consequences that matter most:

**(a) Vertical closure, not horizontal.** Do not advance from both ends and let the gap
narrow. Instead raise a **full-width sill** simultaneously across the closure section using
bottom-dump barges working on a cableway or a positioning grid, so that the flow area reduces
slowly and uniformly and velocities stay in the 4–6 m/s range for as long as possible. This is
the Afsluitdijk method (boulder-clay blocks tipped from a cableway onto a keileem mattress),
and it is the reason that closure succeeded in 1932.

**(b) Do not close the deep gap at all — put the permanent opening there.**

This is where your own design already has the answer, and where the record has drifted.
`DAM AND SPILLWAY.docx` places the spillway at **km 19.15–20.0**, which the GEBCO profile
shows sitting at bed **−24.4 to −24.8 m** — exactly at the −24 m crest level, in the deepest
part of the channel. `CLAUDE.md` §2 now places it at **chainage 15.5 km**, where the bed is
**−16.3 m**. At km 15.5 a −24 m crest requires roughly 8 m of excavation into the foundation,
in the fastest water on the line; at km 19 it sits on the existing bed.

Relocating the permanent opening back into the deep reach does three things at once:

1. the spillway is founded at the level it is already designed for, with no deep marine
   excavation;
2. the deepest, fastest section is never closed by fill — it is occupied by a structure built
   inside a cofferdam or floated in as caissons, and "closure" becomes a **gate operation at
   slack water**, not a rockfill race;
3. the ship lock and the road/rail tunnel go with it, so the navigation crossing is where the
   navigable water already is.

If, for reasons not in the record, the opening must stay at km 15.5, then the last gap in the
deep reach has to be closed by **prefabricated caissons** floated in and sunk on a prepared
sill at slack water, with sliding gates dropped simultaneously — the Dutch Veerse Gat (1961)
and Brouwersdam (1971) method. That is the only technique with a track record at prisms of
this size, and it should be costed. It is also, incidentally, close kin to the pneumatic
caisson gate in application 202621102106.

---

## 7. Seepage, and a piping risk that is not in the record

With FRL at +6 m and the sea oscillating about 0 m MSL, the **mean head is about 6 m outward,
permanently**. Two consequences, one good and one not:

**Good:** there is no advective saline intrusion through the barrier under normal operation.
The gradient points the wrong way for salt. The dam body itself flushes fresh over time.

**Not good:** a sustained outward gradient through fine sand and silt is a **piping and
internal-erosion condition at the seaward toe** — which is also the scoured, wave-attacked
face. The critical hydraulic gradient is

```
i_c = (γ_sat − γ_w)/γ_w = (20 − 10.25)/10.25 = 0.95
```

and with FOS 3 the allowable exit gradient is about 0.32. **An inverted graded filter blanket
under the seaward toe berm, carried out beyond the scour apron, is therefore not optional.**
I do not find it anywhere in the current documents.

Volumetrically the leakage is not a concern:

```
q = k·i·T per metre run,  i = 6/200 = 0.03
k 1e-5 m/s, T 30 m  → 0.43 m³/s over 47.3 km = 0.013 km³/yr  (0.04% of inflow)
k 1e-4 m/s, T 100 m → 14.2 m³/s              = 0.45  km³/yr  (1.2% of inflow)
```

Even the pessimistic case is inside the evaporation uncertainty band. **The seepage problem is
a stability problem, not a water-balance problem** — that is the sentence to put in the paper.

---

## 8. Summary answer

**Composition of the ABCD barrier, in one paragraph.** A sand-cored embankment barrier with
graded rock armour, not a full-body rockfill dam: roughly 100–115 Mm³ of hydraulically placed
dredged marine sand won from inside the future reservoir, shelled in about 34 Mm³ of quarried
rock, all of it laid on prefabricated filter and fascine mattresses over high-strength basal
geotextile. Over the soft-clay flats at both ends (km 2–6 and km 33–43) it is built light in
the only sense available — three-metre lifts on vertical drains, wide stabilising berms,
1V:5H to 1V:8H effective slopes, three to four years of staged loading governed by measured
pore pressure. Through the deep channel (km 16–26) it is deliberately heavy: dredged and
vibro-compacted foundation against liquefaction, bottom-dumped rockfill core, 3–8 t armour
seaward and 1–1.5 t on the reservoir face, wide scour aprons against the ≥12 m design scour.
It is flexible everywhere — no continuous rigid element, plastic-concrete cut-off only, long
transition wedges at the structures, and a crest built to be topped up for forty years. And
the deep channel is not closed by fill at all: the submerged spillway, the ship lock and the
road/rail tunnel occupy it, so the final closure is a gate operation at slack water rather
than a race against a two-million-cumec tide.

---

## 9. Adverse findings and open questions raised by this note

None of these has been accepted; all are put for challenge.

| # | Finding | Bears on |
|---|---|---|
| **C1** | "Net SBC 28 kN/m²" is a shallow-footing criterion being applied to a 200 m wide embankment. Foundation stress is 309–494 kPa, 11–18× that number. A reviewer will make this comparison. Replace SBC with a c_u profile (≈16 kPa back-figured) and stage-stability checks | `CLAUDE.md` §2, white paper foundation section |
| **C2** | "47.3 km **rockfill** dam" overstates the rock requirement by roughly 4×. The buildable form is a sand core with a rock shell (~34 Mm³ rock, ~100–115 Mm³ sand). The project's own one-line description should change | `CLAUDE.md` §1, white paper §5 |
| **C3** | **Crest +13 m is probably 1–3 m low.** The crest is set by seaward surge plus run-up, not by FRL. A crest wall is the economic answer; 3 m of extra fill costs ~26 Mm³ | `CLAUDE.md` §2 crest level |
| **C4** | **The spillway has moved off the deep channel.** `DAM AND SPILLWAY.docx` put it at km 19.15–20.0, where the bed is −24.7 m; `CLAUDE.md` now says km 15.5, where the bed is −16.3 m and a −24 m crest needs ~8 m of marine excavation. Also, the deep reach is then the last gap to close by fill, which §6 argues is not feasible | `CLAUDE.md` §2, open actions 3 and 4 |
| **C5** | **Closure feasibility is not addressed anywhere in the record.** Tidal discharge through the line is 0.8–2.0 million cumecs, 10–20× the PMF. Final-gap velocity 6–10 m/s implies 1–21 t stone. Vertical closure and/or caisson closure must be specified and costed; horizontal end-tipping cannot work | new — no existing action covers it |
| **C6** | **Sustained outward gradient creates a piping risk at the seaward toe.** An inverted graded filter under the seaward berm is not in any current document. Volumetric leakage (0.013–0.45 km³/yr) is not a concern; the stability condition is | new |
| **C7** | The C–D leg (30.7 km, azimuth 127°) meets the eastern gulf's meridional current at ~53°, giving a **60% along-crest component**. Affects scour geometry, toe-apron width and construction-material migration | new; relates to §9.3 |

### Proposed new open actions

16. Reconcile the spillway chainage against the GEBCO bed profile (C4) and settle whether the
    permanent opening sits in the deep channel at km 17–21.
17. Specify and cost a closure method — vertical closure, caisson closure, or both (C5).
    Commission this as part of the priority-1 CWPRS tidal model, since gap velocity comes
    straight out of it.
18. Replace the SBC criterion with a c_u profile and stage-stability analysis (C1), and
    obtain a real c_u–depth profile from the GSPC 2021 borelogs via the RTI in open action 14.
19. Review crest level against seaward surge plus run-up, and price a crest wave wall against
    3 m of fill (C3).
20. Add a seaward-toe filter and piping check to the section design (C6).

### What must be known before any of this can be fixed

Everything above is a *form* recommendation, not a design. Four inputs would convert it:

1. **c_u and relative density with depth, on the ABCD line** — the GSPC 2021 borelogs
   (open action 14) or, failing that, a modest CPT programme of the project's own.
2. **The 2D tidal hydrodynamic model** (CWPRS) — gives closure velocities, scour depths and
   along-crest components as outputs rather than estimates.
3. **Multibeam bathymetry on the corridor** — NIOT activities 1/1–1/3, which would also
   retire the GEBCO ±10–20% intertidal caveat and confirm the deep at km 17–21.
4. **A construction-materials study** — GERI activity 1/14. 34 Mm³ of armour and filter rock
   is the supply-chain question the whole form depends on.

---

*Prepared 31 August 2026. Figures shown with their working throughout, per `CLAUDE.md` §7.
Every estimate here is a first-order sizing intended to be replaced by site data, and is
hedged accordingly.*
