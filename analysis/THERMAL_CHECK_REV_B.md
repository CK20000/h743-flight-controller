# Thermal model, Rev B re-run

Date 2026-11-29. Calculated, not measured: the board has not been built. Same method as `THERMAL_CHECK.md`: solver, boundary
('installed, wired'), the four conditions of the Rev B estimate and the loss models of `tools/a12_thermal_check.py` and `tools/a17_revb_thermal.py`.
Tool: `work-files/revb/tools/thermal_revb.py`; raw numbers: `work-files/revb/thermal_revB.json`. Temperatures in C at 25 C ambient; add 15 K for 40 C.

## What is different from the Rev A runs
- **L301** 1.5 uH TDK SPM3020T-1R5M-LR, DCR 0.050 ohm typical (was 1.0 uH, 0.0335 ohm). **L302** 3.3 uH cjiang FHD3020S-3R3MT, DCR 0.098 ohm typical,
  0.124 ohm maximum, heat rating current 2.5 A, saturation 4.6 A (maker's datasheet, page 5; was 1.5 uH, 0.050 ohm). Winding +20 % when warm and
  0.03 W core loss per inductor, as before (ASSUMED). Both converters still switch at 2 MHz (RT 15 k on the B variant), so the IC rows do not change.
- **Q302** has 5 V on its gate now (R311 = R312 = 47 k): on-resistance below 60 mohm at -4.5 V (AO3401A datasheet), +20 % hot = 72 mohm (Rev A: 60 mohm).
- **Copper**: cover of all eight layers taken from the saved Rev B board (new ground pours on In4 and In5, 0.2 mm clearance on F, B and In2).
- Not changed: the I2R loss of the supply copper (Rev A network), the assumed stack-up variant of the analysis, all other loss rows.
  The 1 ohm damper, the 1 uF capacitors, the DPS368 and the LED resistor change add nothing that shows (below 1 mW).

## Result: Rev A -> Rev B (difference)
The Rev A column was calculated again with the same tool and agrees with table A4 of `THERMAL_CHECK.md` to its rounding
(typical FPV in still air: 3.07 W, MCU 86, regulator 86, 5 V converter 93, sensors 66 C).

| part | typical FPV, still air | typical FPV, airflow | worst realistic, airflow | design maximum, airflow |
|---|---|---|---|---|
| board loss, W | 3.07 -> 3.14 | 3.07 -> 3.14 | 4.99 -> 5.21 | 7.18 -> 7.62 |
| MCU (U101) | 85.5 -> 85.8 (+0.3) | 62.5 -> 62.7 (+0.2) | 84.9 -> 85.6 (+0.7) | 118.1 -> 119.6 (+1.5) |
| 3.3 V regulator (U305) | 86.4 -> 86.6 (+0.2) | 63.4 -> 63.4 (+0.0) | 82.2 -> 82.7 (+0.5) | 112.8 -> 114.0 (+1.2) |
| 5 V converter (U301) | 93.1 -> 91.5 (-1.6) | 69.9 -> 68.2 (-1.7) | 107.1 -> 104.7 (-2.4) | 136.0 -> 134.1 (-1.9) |
| 10 V converter (U302) | 96.6 -> 96.3 (-0.3) | 73.6 -> 73.1 (-0.5) | 97.4 -> 97.5 (+0.1) | 117.2 -> 118.5 (+1.3) |
| 5 V inductor (L301) | 72.0 -> 72.1 (+0.1) | 48.9 -> 48.9 (+0.0) | 69.9 -> 72.9 (+3.0) | 93.1 -> 100.7 (+7.6) |
| 10 V inductor (L302) | 71.3 -> 73.3 (+2.0) | 48.5 -> 50.3 (+1.8) | 63.0 -> 68.2 (+5.2) | 78.9 -> 89.2 (+10.3) |
| transmitter switch (Q302) | 67.6 -> 69.4 (+1.8) | 45.0 -> 46.4 (+1.4) | 60.1 -> 63.7 (+3.6) | 80.1 -> 86.6 (+6.5) |
| OSD chip (U502) | 67.2 -> 68.0 (+0.8) | 44.8 -> 45.2 (+0.4) | 52.3 -> 53.5 (+1.2) | 61.9 -> 64.0 (+2.1) |
| warmest IMU or barometer | 65.8 -> 65.9 (+0.1) | 42.5 -> 42.5 (+0.0) | 53.1 -> 53.6 (+0.5) | 65.7 -> 67.0 (+1.3) |

Watts that changed (Rev A -> Rev B):

| case | U301 | L301 | U302 | L302 | Q302 |
|---|---|---|---|---|---|
| typical FPV | 0.677 -> 0.677 | 0.073 -> 0.084 | 0.808 -> 0.808 | 0.107 -> 0.154 | 0.060 -> 0.072 |
| worst realistic | 1.320 -> 1.320 | 0.211 -> 0.289 | 1.121 -> 1.121 | 0.185 -> 0.303 | 0.135 -> 0.162 |
| design maximum | 1.724 -> 1.724 | 0.405 -> 0.579 | 1.320 -> 1.320 | 0.290 -> 0.509 | 0.240 -> 0.288 |

How much of each change comes from the parts and how much from the copper (parts on the Rev A copper / copper added), in K:

| condition | MCU | U301 | U302 | L301 | L302 | Q302 |
|---|---|---|---|---|---|---|
| typical FPV, still air | +0.8 / -0.5 | +0.9 / -2.5 | +1.1 / -1.4 | +1.3 / -1.2 | +3.0 / -1.0 | +2.0 / -0.2 |
| typical FPV, airflow | +0.3 / -0.1 | +0.4 / -2.1 | +0.6 / -1.1 | +0.9 / -0.9 | +2.5 / -0.7 | +1.5 / -0.1 |
| worst realistic, airflow | +1.0 / -0.3 | +1.7 / -4.1 | +1.8 / -1.7 | +4.8 / -1.8 | +6.4 / -1.2 | +3.6 / +0.0 |
| design maximum, airflow | +2.0 / -0.5 | +3.5 / -5.4 | +3.5 / -2.2 | +10.2 / -2.6 | +11.9 / -1.6 | +6.4 / +0.1 |

## Reading
- The larger inductances cost winding resistance: the board loses 0.07 W more in the typical case and 0.44 W more at the design maximum.
  L302 is the part that changes most (+2 K typical, +10 K at the design maximum, 89 C there); its heat rating current is 2.5 A against the 2 A rating of the rail.
- The ground pours on In4 and In5 take about as much heat away from the converters as the parts add: the 5 V converter is 1.6 to 2.4 K cooler than on Rev A,
  the 10 V converter within 1.3 K of Rev A, the MCU 0.2 to 1.5 K warmer.
- No verdict of `THERMAL_CHECK.md` changes: typical load in still air MCU 86 C, sensors 66 C; worst realistic load needs airflow (5 V converter 105 C).
