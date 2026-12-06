# Thermal model check (findings TH-1 and TH-2)

Date 2026-11-28. Calculated, not measured: the board has not been built. Tool: `analysis/tools/a12_thermal_check.py`; raw numbers in
`analysis/results/thermal_check_budget.json` and `analysis/results/thermal_check_runs.json`. Tags: DATASHEET (local PDF), WEB (fetched
page or search result), BOARD, ASSUMED. Temperatures are at 25 C ambient unless stated; add 15 K for 40 C (the model is linear).

## Verdict
1. **The conduction solver is right.** Against the exact series solution for one source on a 36 x 36 mm plate it is within 0.71 %.
   All eight copper layers are in it with their real copper cover, and heat out equals heat in in every run.
2. **The still-air boundary was too pessimistic.** The original model was a bare plate in still air: no wires, no mounts, no part
   surfaces. For a published bench reading on a commercial board of the same size it is about 21 K too hot; with those paths added
   it is about 7 K too hot (section A3).
3. **The loss budget was wrong in both directions.** The converters lose about twice what the first analytic estimate said (datasheet
   efficiency plot at 24 V and 2 MHz), so the typical load is 3.07 W, not 2.23 W. The old "worst" case put the MCU at its
   guaranteed-maximum current and both converters at their ratings at once: with the datasheet losses that is 7.18 W
   (it was 5.72 W), and it is a design boundary, not something the board does continuously.
4. **Net result.** Typical load, still air: MCU 86 C and sensors 66 C (were 107 C and 87 C). Typical
   load with airflow: MCU 63 C (was 65 C). Worst realistic load with airflow: MCU 85 C, 5 V converter
   107 C. TH-1 and TH-2 are downgraded; a new finding (TH-5) records that the 2 MHz converters are now the largest heat source.

## A1. Loss budget
Four load cases replace the old two:
- **bench, USB only** (1.21 W): USB power on the bench, firmware running, nothing else connected.
- **typical FPV** (3.07 W): 6S at 22.2 V; receiver 0.10 A, GPS 0.08 A, three sockets at 0.05 A, LED strip 0.30 A on 5 V; a 10 W digital video transmitter on 10 V.
- **worst realistic** (4.99 W): full 6S pack; 5 V rail at 2.0 A in total; a 15 W transmitter; MCU with every peripheral on, hot.
- **design maximum** (7.18 W): both converters at their rated current (3 A and 2 A) and the MCU at its guaranteed-maximum current: not a continuous operating point.

Watts per heat source (old columns: the first analysis):

| ref | heat source | bench, USB only | typical FPV | worst realistic | design maximum | old typical | old worst | source | ASSUMED |
|---|---|---|---|---|---|---|---|---|---|
| F401 | USB fuse | 0.016 | - | - | - | 0.000 | 0.000 | I^2 R, WEB resistance band 0.10 to 0.68 ohm | yes |
| U101 | MCU, 480 MHz | 0.569 | 0.569 | 0.891 | 1.449 | 0.561 | 1.353 | DATASHEET table 129 at 480 MHz: 172 mA typical (bench and typical); 270 mA when hot with more peripherals, ASSUMED (worst realistic); 439 mA guaranteed maximum at Tj 85 C (design maximum) | the hot value only |
| U305 | 3.3 V regulator | 0.304 | 0.305 | 0.432 | 0.685 | 0.301 | 0.648 | (5V_SYS - 3.3 V) x the 3.3 V load of 0.19 / 0.19 / 0.29 / 0.46 A | no |
| U502 | OSD chip | 0.251 | 0.251 | 0.246 | 0.246 | 0.251 | 0.345 | DATASHEET AT7456E typical supply currents at 5 V | no |
| U501 | flash | 0.040 | 0.040 | 0.040 | 0.040 | 0.040 | 0.083 | DATASHEET W25Q128JV read current | no |
| U204 | IMUs, barometers and their regulators | 0.015 | 0.015 | 0.015 | 0.015 | 0.013 | 0.022 | DATASHEET typical currents (U201 to U207) | no |
| R102 | three LEDs with their resistors | 0.017 | 0.017 | 0.017 | 0.017 | - | - | (3.3 V - Vf) / R, forward voltages ASSUMED | yes |
| U304 | power mux | 0.003 | 0.003 | 0.005 | 0.012 | 0.003 | 0.013 | I^2 x 46 mohm (DATASHEET TPS2116) | no |
| U303 | power mux | - | 0.003 | 0.005 | 0.012 | 0.003 | 0.013 | I^2 x 46 mohm | no |
| U301 | 5 V converter | - | 0.680 | 1.321 | 1.724 | 0.333 | 1.068 | DATASHEET efficiency plot (figure 8-6) through the fitted loss model, at the battery voltage of each case | no |
| L301 | its inductor | - | 0.073 | 0.211 | 0.405 | 0.073 | 0.404 | I^2 x DCR (WEB) + 0.03 W core loss (ASSUMED) | yes |
| U302 | 10 V converter | - | 0.808 | 1.121 | 1.320 | 0.371 | 0.664 | loss model fitted to the 5 V plot, applied to 10 V output (ASSUMED transferable, +/-25 %) | yes |
| L302 | its inductor | - | 0.107 | 0.185 | 0.290 | 0.107 | 0.284 | I^2 x DCR (WEB) + 0.03 W core loss (ASSUMED) | yes |
| Q302 | transmitter switch | - | 0.060 | 0.135 | 0.240 | 0.060 | 0.240 | I^2 x 60 mohm (DATASHEET under 50 mohm at 25 C, +20 % hot ASSUMED) | no |
| J605 | connector contacts | - | 0.030 | 0.068 | 0.120 | - | - | four contacts at 30 mohm (ASSUMED) | yes |
| R313 | battery divider | - | 0.029 | 0.037 | 0.037 | 0.029 | 0.023 | V^2 / R (BOARD) | no |
| copper | I^2 R in the supply copper | - | 0.083 | 0.259 | 0.564 | 0.083 | 0.564 | BOARD: step 2 network | yes |
| **total** |  | **1.21** | **3.07** | **4.99** | **7.18** | **2.23** | **5.72** |  |  |

**MCU.** DATASHEET (DS12110 Rev 10, table 129, page 218, revision V at 480 MHz, code in ITCM, LDO on): 148 mA typical with all
peripherals off, 226 mA with all on; guaranteed maxima 226 / 307 / 390 mA (off) and 348 / 439 / 550 mA (on) at Tj 25 / 85 / 105 C.
The peripherals a flight-controller firmware clocks on this board are 31 % of the table 137 total, which gives
172 mA typical. WEB cross-check: a Matek H743-SLIM draws 200 mA at 5 V in total with Betaflight and 150 mA with ArduPilot
(reseller pages quoting the vendor). The first analysis used 165 mA typical and 400 mA worst from the revision Y table (400 MHz):
the typical was about right, the worst was a guaranteed maximum.

**Converters.** DATASHEET LMR60430-Q1 (SNAS875E), figure 8-6 on page 26: 5 V output, 2 MHz, auto mode, typical at 25 C. Read from the
plot by pixel position (about +/-0.3 %):

| output current, A | efficiency at 24 V in, % | loss, W | efficiency at 12 V in, % | loss, W |
|---|---|---|---|---|
| 0.1 | 80.12 | 0.12 | 86.38 | 0.08 |
| 0.25 | 81.87 | 0.28 | 87.59 | 0.18 |
| 0.5 | 83.06 | 0.51 | 88.91 | 0.31 |
| 0.87 | 85.19 | 0.76 | 90.77 | 0.44 |
| 1.0 | 85.43 | 0.85 | 90.96 | 0.50 |
| 1.5 | 86.46 | 1.17 | 92.33 | 0.62 |
| 2.0 | 88.5 | 1.30 | 92.76 | 0.78 |
| 2.5 | 88.88 | 1.56 | 92.6 | 1.00 |
| 2.9 | 89.15 | 1.76 | 92.45 | 1.18 |

A loss model fitted to the points at 1 A and above (k1 VIN^2 + k2 VIN I + k3 I + I^2 R + k4; worst misfit 0.08 W) carries the plot
to this board's input voltage and, as an ASSUMPTION, to the 10 V output, for which the datasheet has no plot. Result at the typical load:
5 V converter 85.3 %, 10 V converter 91.7 % including this board's inductors. The first analysis had assumed 91.5 % and 95.4 %.
For comparison, figure 8-8 (same part at 400 kHz, 24 V in) gives 0.41 W at 1 A and 0.99 W at 3 A, against 0.85 W and
1.77 W at 2 MHz: about half.

**Is the 5.7 W design load realistic?** No. It needs 3 A from the 5 V rail and 2 A from the 10 V rail at the same time as an MCU at
its guaranteed-maximum current. Sourced loads (WEB): digital video transmitters 10 to 15 W (HDZero Freestyle V2 up to 15 W, DJI O4 Air
Unit Pro asks for a 13.5 W supply), analogue ones 2 to 7 W; a 5 V rail of an FPV build rarely passes 1 to 2 A. The case is kept as
"design maximum" and now reads 7.18 W.

## A2. Model check
- **Layers.** All eight copper layers are sheets of the grid with their real copper cover from the board file: F 77 %, In1 82 %, In2 73 %, In3 46 %, In4 6 %, In5 11 %, In6 85 %, B 77 %.
  Copper 385 W/mK. FR4 0.8 W/mK in plane and 0.30 through (ASSUMED). With 0.30 and 0.25 instead the MCU changes by
  +0.5 K and the board mean by +0.2 K: the copper carries the heat. 449 via barrels join the layers.
- **Convection used.** One combined coefficient for convection plus radiation on both faces: 10 / 15 / 20 W/m2K in still air,
  30 / 50 / 80 with airflow. Textbook estimate for a 36 mm plate 35 K above ambient: natural convection 8.1 W/m2K when horizontal
  (top 10.8, bottom 5.4) or 8.3 when vertical, plus 6.4 of radiation at emissivity 0.9 (ASSUMED): 14.5 in
  total. The 5 to 10 W/m2K quoted for still air is the convective part alone. Forced flow over a 36 mm plate: 29 / 46 / 65 / 92 W/m2K at
  2 / 5 / 10 / 20 m/s, so 30 / 50 / 80 means about 2, 5.5 and 14 m/s over both faces.
- **What the original model ignored**, now estimated (all ASSUMED, each with a low / typical / high band): part bodies and board
  edges as extra surface (factor 1.15 / 1.25 / 1.40 on the film); wires as fins behind a joint or contact resistance (table below;
  26 connector wires, two battery leads and three soldered LED wires when installed, the USB cable alone on the bench; scaled
  0.5 / 1 / 1.5); the four M3 mounts in rubber grommets (0 / 10 / 30 mW/K together; none with nylon standoffs or a hot ESC below).
- **Not modelled:** the ESC below the board. It is a heat source, so it can only reduce the cooling of the bottom face.
- **Paths to ambient at the typical load**, mW/K: original model 37 (surface only); corrected in still air 85
  (surface 46, wires 29, mounts 10); corrected with airflow 208.

Wires as heat paths (ASSUMED values):

| wire | copper, outer diameter, joint | mW/K each at h 15 | at h 50 |
|---|---|---|---|
| JST-SH lead, AWG 28, through the crimp contact | 0.081 mm2, 0.9 mm, 700 K/W | 0.6 | 0.9 |
| soldered signal wire, AWG 26 | 0.129 mm2, 1.3 mm, 50 K/W | 1.6 | 2.7 |
| battery lead, AWG 20 | 0.518 mm2, 1.8 mm, 20 K/W | 3.8 | 6.5 |
| USB cable, all cores and the shield | 0.800 mm2, 3.5 mm, 60 K/W | 5.0 | 7.3 |

## A3. Validation
**Analytic case** (`analysis/tests/test_thermal_plate.py`): one rectangular source on a 36 x 36 mm plate with insulated edges and
a film on both faces, against the exact double cosine series; three cases, five points each.

| plate and source | where | grid, K/W | exact, K/W | difference, % |
|---|---|---|---|---|
| 35 um copper sheet, 10 x 10 mm source in the middle | under the source | 37.54 | 37.55 | 0.00 |
| 35 um copper sheet, 10 x 10 mm source in the middle | corner at the origin | 22.23 | 22.22 | 0.01 |
| 35 um copper sheet, 10 x 10 mm source in the middle | opposite corner | 22.23 | 22.22 | 0.01 |
| 35 um copper sheet, 10 x 10 mm source in the middle | middle of an edge | 24.00 | 24.00 | 0.02 |
| 35 um copper sheet, 10 x 10 mm source in the middle | mean against 1 / (2 h A) | 25.72 | 25.72 | 0.00 |
| 0.10 mm of copper (the board's total), 14 x 14 mm source off-centre | under the source | 30.13 | 30.14 | -0.02 |
| 0.10 mm of copper (the board's total), 14 x 14 mm source off-centre | corner at the origin | 24.61 | 24.61 | 0.00 |
| 0.10 mm of copper (the board's total), 14 x 14 mm source off-centre | opposite corner | 23.74 | 23.74 | 0.00 |
| 0.10 mm of copper (the board's total), 14 x 14 mm source off-centre | middle of an edge | 23.49 | 23.50 | -0.05 |
| 0.10 mm of copper (the board's total), 14 x 14 mm source off-centre | mean against 1 / (2 h A) | 25.72 | 25.72 | 0.00 |
| 0.10 mm of copper, airflow h 50, 3 x 3 mm source near a corner | under the source | 23.19 | 23.30 | -0.47 |
| 0.10 mm of copper, airflow h 50, 3 x 3 mm source near a corner | corner at the origin | 19.95 | 19.94 | 0.01 |
| 0.10 mm of copper, airflow h 50, 3 x 3 mm source near a corner | opposite corner | 4.08 | 4.08 | 0.02 |
| 0.10 mm of copper, airflow h 50, 3 x 3 mm source near a corner | middle of an edge | 9.64 | 9.71 | -0.71 |
| 0.10 mm of copper, airflow h 50, 3 x 3 mm source near a corner | mean against 1 / (2 h A) | 7.72 | 7.72 | 0.00 |

**A known board.** WEB, fetched from GitHub and stored in `analysis/reference/thermal/`:
- PX4 pull request 18544, comment of 2023-12-06: a Betaflight `status` print-out from a Matek H743-SLIM (36 x 36 mm, the same MCU at
  480 MHz, ICM-42688-P, DPS310, OSD chip, SD card), on USB with no battery, after 2101 s: **Core temp = 43 degC**. Room temperature
  not stated.
- Same thread, 2021-11-01: "the temperature is around 45..55 C, depending on room temperature" on the bench with PX4.
- PX4 issue 21925: a Matek H743 Mini V3 (36 x 28 mm) at 70 to 80 C, up to 90 C, under a heavy estimator load.
- Vendor consumption (WEB, reseller pages): 200 mA at 5 V with Betaflight, 150 mA with ArduPilot.
No thermal-camera picture or manufacturer temperature for an H743 flight controller was found.

This board's model, loaded like that board (MCU, 3.3 V regulator, OSD chip, sensors only), MCU junction in still air:

| load | boundary | MCU C at 25 C room | at 20 C room |
|---|---|---|---|
| 200 mA at 5 V (1.00 W): the vendor's figure with Betaflight | bare board (original model) | 69 | 64 |
| 200 mA at 5 V (1.00 W): the vendor's figure with Betaflight | on the bench, USB cable only | 62 (55 to 75) | 57 (50 to 70) |
| 200 mA at 5 V (1.00 W): the vendor's figure with Betaflight | installed, wired | 55 (50 to 67) | 50 (45 to 62) |
| 150 mA at 5 V (0.75 W): the vendor's figure with ArduPilot | bare board (original model) | 56 | 50 |
| 150 mA at 5 V (0.75 W): the vendor's figure with ArduPilot | on the bench, USB cable only | 50 (45 to 60) | 45 (40 to 55) |
| 150 mA at 5 V (0.75 W): the vendor's figure with ArduPilot | installed, wired | 45 (41 to 54) | 40 (36 to 49) |

Against the 43 C reading at an ASSUMED 20 C room: the original bare-board model is about 21 K too hot, the model with the USB cable
only about 14 K, and the model with wires and mounts about 7 K; the reading is 2 K below the cool end of that last band. Whether
that board lay bare on a bench or sat wired in a frame is not stated, so the fair comparison is somewhere between the last two.
Against "45 to 55 C" with the lighter firmware the corrected model fits. So the corrected model is still on the hot side, by
perhaps 5 to 15 K for the MCU on the bench. Possible reasons: a real power below the vendor's figure, an unknown room temperature,
more air movement than "still", or the 36.3 K/W junction-to-board value (DATASHEET table 230) being an upper bound. The reading
itself is the MCU's internal sensor, which is good to a few kelvin at best.
One reading with an unknown room temperature is weak evidence: it shows the direction, not a calibration.

## A4. Results with the corrected loss budget and boundary
Typical value, with the range from high to low cooling in brackets. Limits: MCU and 3.3 V regulator 125 C, converters 150 C,
sensors and flash 85 C.

| load case | cooling | W | board mean C | MCU C | 3.3 V regulator C | 5 V converter C | hottest sensor C |
|---|---|---|---|---|---|---|---|
| bench, USB only | still air | 1.21 | 49 (41 to 65) | 72 (64 to 88) | 74 (66 to 90) | 48 (40 to 64) | 51 (43 to 67) |
| typical FPV | still air | 3.07 | 63 (48 to 101) | 86 (71 to 123) | 86 (72 to 124) | 93 (78 to 131) | 66 (52 to 103) |
| typical FPV | airflow | 3.07 | 40 (34 to 55) | 63 (56 to 77) | 63 (57 to 78) | 70 (62 to 85) | 42 (36 to 57) |
| worst realistic | still air | 4.99 | 86 (62 to 148) | 122 (99 to 184) | 119 (96 to 180) | 145 (121 to 207) | 91 (68 to 152) |
| worst realistic | airflow | 4.99 | 50 (39 to 73) | 85 (74 to 108) | 82 (71 to 105) | 107 (95 to 132) | 53 (42 to 77) |
| design maximum | still air | 7.18 | 113 (79 to 202) | 172 (138 to 260) | 167 (133 to 254) | 190 (156 to 280) | 120 (86 to 208) |
| design maximum | airflow | 7.18 | 60 (45 to 94) | 118 (102 to 152) | 113 (97 to 146) | 136 (118 to 172) | 66 (49 to 100) |

The first analysis, for comparison (bare board, old loss budget):

| load case | cooling | W | board mean C | MCU C | 3.3 V regulator C | 5 V converter C | hottest sensor C |
|---|---|---|---|---|---|---|---|
| bench, USB | still air | 1.19 | 57 (49 to 73) | 79 (71 to 95) | 81 (73 to 97) | 56 (48 to 72) | 59 (51 to 75) |
| bench, USB | airflow | 1.19 | 35 (31 to 41) | 57 (53 to 63) | 58 (55 to 65) | 34 (30 to 40) | 36 (33 to 43) |
| typical | still air | 2.23 | 85 (70 to 115) | 107 (92 to 137) | 108 (93 to 138) | 100 (85 to 130) | 87 (72 to 117) |
| typical | airflow | 2.23 | 43 (36 to 55) | 65 (58 to 77) | 66 (59 to 78) | 58 (51 to 70) | 44 (38 to 57) |
| worst (5.72 W) | still air | 5.72 | 179 (140 to 256) | 232 (194 to 310) | 228 (190 to 306) | 228 (189 to 305) | 183 (144 to 260) |
| worst (5.72 W) | airflow | 5.72 | 71 (54 to 102) | 124 (106 to 155) | 120 (103 to 151) | 119 (100 to 150) | 74 (57 to 105) |

Where the difference at the typical load comes from (board mean / MCU junction, typical cooling):

| cooling | original: old budget, bare board | new budget, bare board | old budget, corrected boundary | corrected: new budget and boundary |
|---|---|---|---|---|
| still air | 85 / 107 | 108 / 130 | 52 / 75 | 63 / 86 |
| airflow | 43 / 65 | 50 / 72 | 36 / 58 | 40 / 63 |

So the higher converter losses add about 20 K in still air and the heat paths that were missing take away about 45 K.

### What this does to the findings
- **TH-1** (was high: "MCU 124 C and regulator 120 C with airflow at the full design load"). At the design maximum with airflow the
  corrected values are MCU 118 (102 to 152), regulator 113 (97 to 146), 5 V converter 136 (118 to 172) C: still little or no margin, and the
  converter is now the hottest part. But that load is not a continuous operating point. At the worst realistic load with airflow:
  MCU 85 (74 to 108), regulator 82 (71 to 105), converter 107 (95 to 132) C. **Downgraded to medium.**
- **TH-2** (was medium: "sensors and flash at 84 to 89 C in still air at the typical load"). Corrected: sensors 66 (52 to 103) C,
  board 63 (48 to 101) C. They reach 85 C only in the low-cooling corner (no wires, dead air). **Downgraded to low**, with the
  note that the board powering a 10 W transmitter on the bench without a fan still runs at 60 to 100 C.
- **TH-3** (5.7 W can only be removed by airflow) becomes: the worst realistic load (5.0 W) needs airflow (board
  86 (62 to 148) C in still air), and the design maximum (7.2 W) is a boundary. **Stays medium.**
- **TH-4** (sensor warm-up drift) is unchanged in kind: the IMUs sit 18 K above ambient with airflow and
  41 K in still air at the typical load (were 19 K and 61 K).
- **New, TH-5 (medium):** the two converters and their inductors dissipate 1.67 W of the 3.07 W at the typical load,
  because they switch at 2 MHz from a 6S pack. The same part at 400 kHz loses about half (DATASHEET figure 8-8).

## Limits of this check
- Wire, mount and surface-area terms are estimates with wide bands; only the bench case could be compared with a published reading.
- The 10 V converter's loss is extrapolated from the 5 V plot. The inductor on TI's board is assumed to be 20 mohm.
- The MCU current of a typical part when hot is not in the datasheet (only guaranteed maxima are); 20 % was added for the hot case.
- Leakage rises with temperature, so MCU power and temperature feed each other; that loop is not modelled.
- A thermocouple on the MCU and on U301 at first power-up settles all of this in ten minutes.
