# H743_FC Rev A - analysis findings

Date 2026-11-28. Read-only analysis of the final board; nothing in the design was changed. Updated the same day after the thermal model
check and the Rev B verification (`analysis/THERMAL_CHECK.md`, `analysis/REV_B_CHANGES.md`); evidence added then is marked 'Re-check for Rev B'.
**The board has not been built. Every result here is calculated, not measured.** Each finding names where its numbers come from:
BOARD (board, schematic or fab files), DATASHEET (local PDF in `analysis/reference/datasheets/`), WEB (retrieved by search, not a
downloaded datasheet), NOTES (project notes), ASSUMED (a stated guess with a low / typical / high band).

## Count by severity

| critical | high | medium | low | total |
|---|---|---|---|---|
| 0 | 6 | 14 | 23 | 43 |

Severity: critical = likely to damage the board or stop it working in normal use; high = can do so at the design's own
limits, or blocks ordering; medium = reduces margin or needs a decision before use; low = minor, or a check that passed and is recorded.

## Top 10

1. **DC-1** (high): The battery input reaches the board through one via
2. **DC-2** (high): The 10 V video-transmitter path has single vias carrying the full load
3. **BK-5** (high): The 10 V converter's inductor is below the datasheet's minimum for stable operation
4. **BK-1** (high): The 5 V converter's inductor is smaller than the datasheet value and leaves no margin to the current limit at 3 A
5. **TR-3** (high): USB hot plug can ring the mux input above its 6 V absolute maximum
6. **MF-1** (high): Four parts are out of stock at LCSC and at JLCPCB, among them the MCU and both converters
7. **TR-1** (medium): The video-transmitter switch turns on in about a microsecond, with no inrush control
8. **TH-1** (medium): The board cannot deliver both rail ratings continuously: at the design maximum the 5 V converter, the MCU and its regulator have no thermal margin
9. **RA-3** (medium): Both inductors can saturate before the converter's current limit acts
10. **TR-2** (medium): 5V_SYS has little hold-up for the break-before-make gap of the power muxes

## All findings

| id | severity | step | finding |
|---|---|---|---|
| DC-1 | high | 2 DC power | The battery input reaches the board through one via |
| DC-2 | high | 2 DC power | The 10 V video-transmitter path has single vias carrying the full load |
| TR-3 | high | 4 Transient | USB hot plug can ring the mux input above its 6 V absolute maximum |
| BK-1 | high | 6 Converters | The 5 V converter's inductor is smaller than the datasheet value and leaves no margin to the current limit at 3 A |
| BK-5 | high | 6 Converters | The 10 V converter's inductor is below the datasheet's minimum for stable operation |
| MF-1 | high | 9 Manufacturing | Four parts are out of stock at LCSC and at JLCPCB, among them the MCU and both converters |
| DC-3 | medium | 2 DC power | 5V_BEC is an open ring on In3 and the board's own 5 V tap sits at its far end |
| TH-1 | medium | 3 Thermal | The board cannot deliver both rail ratings continuously: at the design maximum the 5 V converter, the MCU and its regulator have no thermal margin |
| TH-3 | medium | 3 Thermal | The worst realistic load (5.0 W) needs airflow, and the 7.2 W design maximum is not a continuous operating point |
| TH-4 | medium | 3 Thermal | Sensor warm-up drift from board heating |
| TH-5 | medium | 3 Thermal | The two 2 MHz converters are the largest heat source on the board |
| TR-1 | medium | 4 Transient | The video-transmitter switch turns on in about a microsecond, with no inrush control |
| TR-2 | medium | 4 Transient | 5V_SYS has little hold-up for the break-before-make gap of the power muxes |
| PDN-1 | medium | 5 PDN | MCU supply pin 11 has no close decoupling in electrical terms; pin 75 is decoupled only through its via |
| BK-2 | medium | 6 Converters | Hot loop of the 5 V converter: the 100 nF returns through two vias and the 10 uF is on the other side |
| SI-1 | medium | 7 Signal integrity | In4 is a signal layer without an adjacent ground plane, and it carries a clock and a long data line |
| RA-2 | medium | 8 Ratings | On USB power the polyfuse can trip at the board's own load when warm |
| RA-3 | medium | 8 Ratings | Both inductors can saturate before the converter's current limit acts |
| MF-2 | medium | 9 Manufacturing | 72 vias touch pads: the order must use filled and capped vias, and the small vias cost extra |
| FW-1 | medium | 10 Firmware | UART7_RX and motor output 2 are on pins that are not 5 V tolerant |
| DC-4 | low | 2 DC power | 3.3 V rails, sensor rails and the ground return drop very little |
| TH-2 | low | 3 Thermal | Still air with the transmitter on: the board runs at 50 to 100 C, and reaches the 85 C rating of the sensors only with the least cooling |
| TR-4 | low | 4 Transient | Converter start-up and load steps: no problem found, but the loop is assumed |
| TR-5 | low | 4 Transient | Battery input: the TVS is needed on 6S when the board is plugged in alone, and it is stressed beyond its rated surge current |
| PDN-2 | low | 5 PDN | The VDDA ferrite-bead filter can peak near 150 kHz |
| PDN-3 | low | 5 PDN | VCAP capacitors: value under bias and the ground return of C108 need a check |
| PDN-4 | low | 5 PDN | Sensor, OSD and flash supplies are below their targets; the four capacitors over the distance limits cost almost nothing |
| BK-3 | low | 6 Converters | Both ADC inputs run under the converters and the MCU crystal sits over the 5 V converter |
| BK-4 | low | 6 Converters | The 8 mm keep-out is honoured, with 0.7 mm to spare at the closest pair |
| SI-2 | low | 7 Signal integrity | SPI2_MISO is driven by a fast buffer over 45 mm with no series resistor |
| SI-3 | low | 7 Signal integrity | Fast GPIO speed settings are not needed anywhere and would make the long lines ring |
| SI-4 | low | 7 Signal integrity | Crosstalk between parallel traces is small |
| SI-5 | low | 7 Signal integrity | Most layer changes have no ground via beside them |
| SI-6 | low | 7 Signal integrity | Crystals: loading is plausible; the layout length rules are missed by small amounts |
| SI-7 | low | 7 Signal integrity | USB and video lines: uncontrolled impedance, harmless at these speeds; video uses five vias |
| RA-1 | low | 8 Ratings | The transmitter connector runs its contacts at their rated current at the 2 A design load |
| RA-4 | low | 8 Ratings | Smaller margins: transmitter switch gate, TVS stand-off, 5.5 V USB sources, 5 V converter at its rated current |
| RA-5 | low | 8 Ratings | The ESC connector's battery pin neither powers the board nor is it measured |
| MF-3 | low | 9 Manufacturing | Fab limits are met with 0.01 mm to spare, and only through the custom rules file |
| MF-4 | low | 9 Manufacturing | Placement file is consistent with the board; rotations against JLCPCB's library remain unchecked |
| MF-5 | low | 9 Manufacturing | No text on the silkscreen |
| FW-2 | low | 10 Firmware | Pin assignment is electrically consistent; documents disagree on the flash type |
| FW-3 | low | 10 Firmware | Firmware limits that follow from the hardware choices |

## Critical (0)

None.

## High (6)

### DC-1 - The battery input reaches the board through one via

- **Step:** 2, DC power
- **Evidence:** BAT+ pad TP9 (top side, 1.5 x 2.0 mm) joins the rest of VBAT_PAD through a 0.8 mm top-layer neck and a single 0.4/0.2 mm via at (154.6, 119.8) in the board file. Solved current in that via: 0.72 A at the typical load and 2.09 A at the worst-case load on 6S (19.8 V); the same loads on 4S at 13.2 V would need about 3.1 A (hand calculation). A rough IPC-2221 rating of that barrel is 0.6 to 1.2 A for a 10 C rise (ASSUMED rating method). Barrel loss by hand: I^2 R = 9 mW at 2.09 A with 2.1 mOhm, so the concern is reliability (one plating defect removes the supply) and local heating, not gross loss. Rail drop pad to buck inputs: 20 / 24 / 32 mV (low / typical / high copper resistance). Re-check for Rev B (2026-11-28): WEB: JLCPCB's average hole plating is 18 um (capabilities page), 'up to 25 um' for filled vias (copies in reference/revb/). IPC-2221 formula as the on-line via calculators apply it, reproduced by hand: one 0.2 mm via carries 1.12 A for a 10 K rise (1.46 A at 25 um); barrel 2.46 mohm. This via carries 0.8 A at the typical load, 2.1 A at the worst realistic load on 4S and up to 3.9 A at the design maximum on 3S: 0.7 to 3.5 x that rating. By heat conduction into the planes the barrel itself warms by under 2 K, so the rating is the conventional conservative one and the real concern is the single point of failure: one cracked barrel removes the whole supply. Vias needed with a 0.7 sharing factor (ASSUMED): 3 for the worst realistic load, 6 for the design maximum. IPC-2152 was not available and is not applied. BOARD (room check): four more vias fit inside the BAT+ pad at 0.6 mm pitch, free on all 8 layers and inside the In3 battery region; six within 0.8 mm of the pad.
- **Confidence:** Topology: high (read from the board). Currents: medium (loads are assumed). Not measured.
- **Rev B:** Four more vias inside the BAT+ pad at (155.5, 121.5), (154.9, 121.5), (155.5, 122.1) and (154.9, 122.1), filled and capped like the board's other vias in pads; with the existing via that makes 5. Two further places exist within 0.8 mm for the 6 that the 3.9 A design maximum on 3S asks for. Copper only, no part moved.

### DC-2 - The 10 V video-transmitter path has single vias carrying the full load

- **Step:** 2, DC power
- **Evidence:** 10V_RAW: one via at (153.0, 100.5) in the board file carries the whole load (2.00 A at the 2 A design current, 1.00 A at the assumed typical). 10V_VTX: one via at (134.5, 112.2) in the board file carries 2.00 A and five of its six vias are above 0.6 A at 2 A. Rail drops at 2 A: 10V_RAW 47 mV, 10V_VTX 50 mV (typical copper; +32 % for hot thin copper). In3 necks of 1.1 to 1.8 mm carry the 2 A at 200 to 290 A/mm2. Re-check for Rev B (2026-11-28): With the via rating above (1.12 to 1.46 A for 10 K): the 10V_RAW via at (153.0, 100.45) carries 1.0 / 1.5 / 2.0 A (typical / worst realistic / design maximum), 0.9 to 1.8 x the rating; it needs 2 to 3 vias, as does each single via of 10V_VTX. BOARD (room check): no second via fits within 2 mm of the switch's source pad: the pads of U502 lie above it on the top layer (92 % of the search area blocked), SPI and USB tracks on In2 (61 %) and video on In5 (74 %). Two free places exist 3.5 mm east, at (158.7, 99.1) and (158.7, 99.9). At J605 the single via from In2 has 4 free places beside it inside the bottom copper (3 without touching another rail on In3), but the In2 link must be widened to reach them. At the In2-In3 change (2 vias) and at the switch drain (2 vias) free places exist only with small zone edits.
- **Confidence:** Topology: high. Load: the 2 A figure is the design target from the notes; a real transmitter may draw far less.
- **Rev B:** At J605: two or three more vias in the bottom copper and a wider In2 link. At the switch: turn or shift Q302 about 3 mm east so its source reaches the two free via places (done together with the soft-start capacitor of TR-1), or keep one via and publish 1.5 A for the 10 V rail (one via at 1.5 A is 1.0 to 1.3 x the conservative rating). Widen the In3 strips where the current density map shows more than about 150 A/mm2.

### TR-3 - USB hot plug can ring the mux input above its 6 V absolute maximum

- **Step:** 4, Transient
- **Evidence:** BOARD: VBUS behind the fuse has two 1 uF 0402 capacitors (C324, C401; together 0.51 to 0.92 uF under bias) and feeds U304 directly. U401 (USBLC6-2P6) sits on the connector side of the fuse; WEB (ST DS4260): breakdown 6 V minimum, clamp up to 12 V at 1 A, so it does not cover this (simulated with U401 at its minimum breakdown: still 5.1 / 6.7 / 7.6 V). DATASHEET (TPS2116): inputs 6 V absolute maximum, 5.5 V recommended. Cable inductance against these capacitors, damped by cable and fuse resistance (cable 0.1 to 0.5 ohm and 0.3 to 1.5 uH ASSUMED; fuse 0.10 to 0.68 ohm, WEB): every combination of cable, fuse resistance and capacitance was run (results/revb_usb.json, 18 corners): peak at the mux input 5.0 V at best, 6.8 V in the middle corner, 9.0 V at worst; 12 of the 18 corners are above 6 V, 15 from a 5.5 V source. The hand formula for a series RLC step agrees within 0.03 V. The earlier figure of 5.1 / 7.1 / 8.8 V paired the worst cable with the highest capacitance. Calculated, not measured.
- **Confidence:** Medium. Overshoot of ceramic capacitors on a hot plug is well known and the formula is exact for the circuit drawn; the size depends on the cable and the fuse resistance, which are bands.
- **Rev B:** A damper behind the fuse: 22 uF 25 V 0805 (C45783) in series with 1 ohm (C25086), from VBUS to ground next to C324. All 36 corners stay at or below 5.05 V (5.56 V from a 5.5 V source). A 22 uF 0603 is not enough (5.57 V; 6.13 V from 5.5 V) and neither is the first suggestion of 4.7 to 10 uF with 0.5 ohm. The 22 uF adds 8 to 14 uF effective to VBUS, about USB's 10 uF inrush limit. Room: a free 0805 place on the top side 2.7 mm east of C324, on the VBUS track. Bring-up: measure the peak with the cables that will be used.

### BK-1 - The 5 V converter's inductor is smaller than the datasheet value and leaves no margin to the current limit at 3 A

- **Step:** 6, Converters
- **Evidence:** L301 is 1.0 uH (SPM3020T-1R0M-LR, +-20 %). The LMR60430 datasheet (Table 8-2) recommends 1.5 uH for 5 V, 3 A at 2 MHz. Hand calculation, ripple = Vout (1 - D) / (L f): 1.94 A peak-to-peak at 22.2 V with the nominal value, peak 3.97 A at a 3 A load; with -20 % inductance at 25.2 V: 2.50 A and a 4.25 A peak. The high-side current limit is 4.2 A minimum (5.4 typical, 7.5 maximum). A part at the low end of the limit would start limiting just below 3 A; inductance loss with DC bias (not in the retrieved data) makes it worse. With 1.5 uH the peak would be 3.67 A. Re-check for Rev B (2026-11-28): DATASHEET page references: table 8-2 on page 22; equation 8 on page 22 gives 1.67 to 3.34 uH (ripple 40 to 20 % of 3 A at 25.2 V); equation 9 on page 23 gives a minimum of 0.85 uH and TI asks for twice that, 1.7 uH. The fitted 1.0 uH is 1.18 x the minimum (0.94 x at -20 %); ripple 2.00 A peak-to-peak at 25.2 V; peak 4.0 A at 3 A against the 4.2 A minimum current limit (page 6). No instability is expected: the duty cycle stays low (half-frequency oscillation only below 4.1 to 5.3 V input). The finding is confirmed.
- **Confidence:** Medium-high: datasheet numbers and a textbook formula; the inductor's bias curve was not available. Not measured.
- **Rev B:** L301 1.5 uH in the same footprint: SPM3020T-1R5M-LR (C2046769, the part now used as L302): 1.76 x the minimum, peak 3.67 A at 3 A. Its saturation current is 4.4 A (1.2 x the peak) and its loss is 0.14 W higher at 3 A. Larger step, only with the converter block re-placed: 3.3 uH SPM4020T-3R3M-LR at 1 MHz (R301 34 k), which also lowers the converter temperature (TH-5).

### BK-5 - The 10 V converter's inductor is below the datasheet's minimum for stable operation

- **Step:** 6, Converters
- **Evidence:** DATASHEET (LMR60430-Q1 SNAS875E, equation 9, page 23): minimum inductance to avoid subharmonic oscillation Lmin = 0.34 x VOUT / fsw = 1.72 uH for 10.09 V at 2 MHz, and TI 'strongly recommends' at least twice that, 3.43 uH. Table 8-2 (page 22) has no 10 V row. Equation 8 (page 22, ripple 40 to 20 % of the 3 A device current at 25.2 V): 2.52 to 5.04 uH. BOARD: L302 is 1.5 uH +-20 % (SPM3020T-1R5M-LR): 0.87 x the minimum, 0.70 x at -20 %; ripple 2.02 A peak-to-peak at 25.2 V. With the slope compensation that equation 9 implies (ASSUMED reading: the bound holds at 100 % duty, 2.94 A/us at 2 MHz) the converter is stable on 6S (duty under 51 %), poorly damped on 4S (Q of the half-frequency pole 2 to 4.6) and oscillates at half the switching frequency below 11.4 V input (13.1 V at -20 % inductance): an empty 4S pack and all of 3S. NOTES: the board is specified for 2 to 6S (ASSUMPTIONS.md line 8). Expected effect: ripple at 1 MHz on the transmitter supply and a higher peak current, not damage. The first analysis missed this: step 6 compared the 5 V converter with the table and did not apply equation 9 to the 10 V converter. Calculated, not measured.
- **Confidence:** Medium. That L302 is below the datasheet minimum is a plain comparison (high confidence). The input voltages at which it oscillates rest on the assumed reading of equation 9.
- **Rev B:** L302 3.3 uH: 1.92 x the minimum (1.54 x at -20 %), ripple 0.92 A, Q 0.68 from a full 3S pack to 6S. In the same 3 x 3 mm footprint: FHD3020S-3R3MT (LCSC C5381896, Isat 5.5 A, 98 mohm; the maker's land pattern has to be checked against the footprint). The TDK part SPM4020T-3R3M-LR (C494329, 4.4 x 4.1 mm) clashes with 8 neighbours and needs the converter block re-placed.

### MF-1 - Four parts are out of stock at LCSC and at JLCPCB, among them the MCU and both converters

- **Step:** 9, Manufacturing
- **Evidence:** WEB (LCSC shop API and JLCPCB assembly library, both read 2026-11-28 about 20:15 local; results/revb_stock.json, 62 BOM lines, 51 fitted): zero in both places for STM32H743VIT6 (C114409, 1 per board), LMR604305SRAKRQ1 (C49292359, 2 per board), DPS310 (C130156, 1 per board) and SPM3020T-1R0M-LR (C5331024, 1 per board). Low at JLCPCB: RC0402FR-07249RL (C185439, 10), RC0402FR-07226RL (C82852, 10), SN74LVC1G17DBVR (C7836, 163). ICM-42688-P, at 2 three days earlier, is back at 2876. The LCSC shop shows 0 for some plentiful parts that only have a volume offer, so the JLCPCB figure decides for assembly. Both stocks change daily.
- **Confidence:** High for the day of the look-up.
- **Rev B:** MCU: keep STM32H743VIT6 and buy or consign it (LCSC lists a volume offer: 5400 pieces, minimum 540, 7 days, until 2026-12-09); no drop-in is in stock. Converter: LMR604305SBRAKRQ1 (C54148116, the 'B' variant, same footprint, 20 in stock: prototypes only), RT 15 k for 2 MHz (DATASHEET table 8-2). Barometer: DPS368XTSA1 (C3232508, 3988; same footprint and registers). Inductor: with BK-1. Resistors and buffer: stocked second sources are in REV_B_CHANGES.md.


## Medium (14)

### DC-3 - 5V_BEC is an open ring on In3 and the board's own 5 V tap sits at its far end

- **Step:** 2, DC power
- **Evidence:** The In3 region of 5V_BEC runs from L301 up the left edge, across the top and down the right edge, and ends near U303 without closing (figure dc_5V_BEC.png). U303 pin 3, which feeds 5V_SYS and so the MCU, is about 10 mm from L301 but electrically the farthest point. Drop L301 to U303 at the 3 A worst case: 116 / 138 / 179 mV (limit taken: 100 mV = 2 %, ASSUMED); at the typical 0.87 A: 42 mV. Copper loss in this rail at 3 A: 324 mW. A 0.78 mm neck at (136.3, 92.9) in the board file carries 2.8 A (340 A/mm2). Two vias are above 1.2 A: L301 output (1.66 A) and the LED-strip pad TP642 (1.30 A). Re-check for Rev B (2026-11-28): BOARD: the In3 region is one piece of 267.8 mm2; the L301 output enters it through 4 vias, U303 pin 3 through one via at (145.95, 115.72). Straight line between them 7.3 mm, shortest way inside the region 98 mm: confirmed. Hand value: about 41 mohm round the ring against 8 mohm for a direct 1.0 mm link. No layer has a free straight corridor for that link: on In3 the battery region lies between, and on every signal layer 10 to 35 % of a 1.0 mm corridor is taken by other tracks.
- **Confidence:** Geometry: high. The 3 A case is the buck's design rating with an assumed 1.3 A LED strip; with the typical load the rail is inside the limit.
- **Rev B:** A 0.5 to 1.0 mm link of 8 to 10 mm from the L301 output vias to U303 pin 3 on In2 or In5 (two or three signal tracks have to be nudged), which takes the tap from about 41 to about 8 mohm; three more vias fit in the LED-strip pad TP642; widen the neck at (136.3, 92.9). At the typical load the drop is 42 mV, so this can also be accepted as it is.

### TH-1 - The board cannot deliver both rail ratings continuously: at the design maximum the 5 V converter, the MCU and its regulator have no thermal margin

- **Step:** 3, Thermal
- **Evidence:** Re-checked 2026-11-28 (THERMAL_CHECK.md); this finding was 'high'. First analysis, 5.72 W with airflow at 25 C: MCU 124 C (106 to 155), regulator U305 120 C (103 to 151), limits 125 C. That model was a bare board and its converter losses were about half the datasheet's. Corrected model (datasheet efficiency plot, wires, mounts and part surfaces as heat paths), 25 C ambient, with airflow: design maximum 7.18 W (5 V at 3 A, 10 V at 2 A, MCU at its guaranteed-maximum 439 mA): MCU 118 C (102 to 152), U305 113 C (97 to 146), 5 V converter U301 136 C (118 to 172; limit 150 C), 10 V converter U302 117 C (100 to 152). Worst realistic load 4.99 W (full 6S pack, 5 V at 2.0 A, 15 W transmitter, MCU 270 mA): MCU 85 C (74 to 108), U305 82 C (71 to 105), U301 107 C (95 to 132). Add 15 K at 40 C ambient. U305 (TLV75733 in SOT-23-5) still drops 5 V to 3.3 V linearly: 0.30 W typical, 0.69 W at the MCU maximum.
- **Confidence:** Medium. Calculated, not measured. The film coefficient (30 to 80 W/m2K with airflow) and the wire and mount paths are ASSUMED; against one published bench reading of a board of this size the corrected model is still 5 to 15 K on the hot side.
- **Rev B:** Do not publish 5 V 3 A and 10 V 2 A as simultaneous continuous ratings until measured; rate 5 V at 2 A continuous. Cut the converter loss (TH-5). Optional: replace the linear 5 V to 3.3 V step for the MCU, or use a regulator with an exposed pad.

### TH-3 - The worst realistic load (5.0 W) needs airflow, and the 7.2 W design maximum is not a continuous operating point

- **Step:** 3, Thermal
- **Evidence:** Re-checked 2026-11-28 (THERMAL_CHECK.md). First analysis: 5.7 W at 5 V 3 A plus 10 V 2 A plus the MCU maximum; 179 C board mean in still air, 71 C with airflow. With converter losses from the datasheet efficiency plot (LMR60430-Q1 figure 8-6: 88.5 % at 2 A and 89.2 % at 2.9 A from 24 V at 2 MHz) that load is 7.18 W on 12.4 cm2. A sourced worst realistic load is 4.99 W: board mean 86 C (62 to 148) in still air and 50 C (39 to 73) with airflow; in still air the MCU would be at 122 C (99 to 184) and the 5 V converter at 145 C (121 to 207). Converter losses: 5 V 1.32 W and 10 V 1.12 W at the worst realistic load; 1.72 W and 1.32 W at the design maximum.
- **Confidence:** Medium. Calculated, not measured. The 5 V converter loss is read from the datasheet plot (+-0.3 % efficiency); the 10 V loss is extrapolated from it (ASSUMED transferable, +-25 %).
- **Rev B:** State airflow as a requirement above about 3 W of board loss; measure both converter efficiencies and the MCU temperature on the first board.

### TH-4 - Sensor warm-up drift from board heating

- **Step:** 3, Thermal
- **Evidence:** Updated 2026-11-28 with the corrected thermal model. Rise of the hottest sensor site above ambient at the typical load (3.07 W): about 18 K with airflow (11 to 32) and 41 K in still air (27 to 78); the first analysis gave 19 K and 61 K. With the datasheet coefficients, 18 K is a gyro zero-rate change of about +-0.09 deg/s (ICM-42688-P, 0.005 deg/s/C) and +-0.26 deg/s (BMI270, 0.015 dps/K), and a pressure offset of about +-13 Pa (BMP388, 0.75 Pa/K), roughly +-1.1 m of altitude, between cold start and warm. Still air is about 2.3 times that. Largest gradient at a sensor site 0.9 to 1.0 K/mm at the typical load (1.4 to 1.7 at the worst realistic load): IMU1 sits about 5 mm from the regulator U305 and 9 mm from the converters.
- **Confidence:** Medium: coefficients are datasheet values, the temperature rises are calculated, not measured. The DPS310 coefficient was not retrieved.
- **Rev B:** Calibrate gyros after warm-up (firmware supports it); the IMU heater, if fitted later, removes most of this. Lower converter loss (TH-5) reduces both rise and gradient.

### TH-5 - The two 2 MHz converters are the largest heat source on the board

- **Step:** 3, Thermal
- **Evidence:** New 2026-11-28 (THERMAL_CHECK.md). At the typical FPV load the converters and their inductors dissipate 1.67 W of the board's 3.07 W (5 V converter 0.68 W, 10 V converter 0.81 W, inductors 0.18 W); the MCU is 0.57 W. Both converters are set to 2 MHz (RT 16.5 k) and run from up to 25.2 V. DATASHEET LMR60430-Q1 figure 8-6 (5 V out, 2 MHz, 24 V in): 85.4 % at 1 A, 0.85 W lost; figure 8-8 (same part, 400 kHz, 24 V in): 0.41 W at 1 A and 0.99 W at 3 A, against 0.85 W and 1.77 W at 2 MHz. The first analysis used an analytic estimate (91.5 % and 95.4 %) that was about a factor of two low.
- **Confidence:** Medium-high for the 5 V converter (read from the datasheet plot); medium for the 10 V converter (extrapolated, no datasheet plot for 10 V). Calculated, not measured.
- **Rev B:** Recalculated with the same thermal model (results/revb_thermal.json). 5 V converter at 1 MHz (R301 34 k) with 3.3 uH: its loss falls from 0.68 to 0.46 W at the typical load and its junction from 93 to 82 C in still air, from 107 to 90 C at the worst realistic load in airflow; board total 3.07 to 2.89 W. This needs a 4.4 x 4.1 mm inductor and the converter block re-placed. The values-only inductor change of BK-1 and BK-5 does not help: it raises the board loss by 0.06 to 0.4 W (1 to 3 K).

### TR-1 - The video-transmitter switch turns on in about a microsecond, with no inrush control

- **Step:** 4, Transient
- **Evidence:** BOARD: Q302 (AO3401A) gate is pulled down through R311 = 1 k with R312 = 100 k gate-to-source and no gate capacitor; with Ciss 645 pF (DATASHEET) the gate time constant is 0.65 us. Behavioural ngspice model (level-1 FET fitted to the DATASHEET on-resistance, converter as a current-limited source, copper resistance from step 2, transmitter input capacitor 22 / 100 / 470 uF with 0.05 to 0.30 ohm of ESR plus lead, all ASSUMED): 10V_RAW falls to 2.6 to 8.4 V and takes 0.03 to 1.29 ms to return above 9.5 V; the current pulse through Q302 is 22 to 46 A against its pulsed rating of 27 A (DATASHEET), energy in the FET 0.15 to 2.67 mJ. The model has no FET saturation limit, so the peak is an upper estimate. The converter enters hiccup (85 ms off, DATASHEET) only below 1.4 to 2.5 V at the output, which the model approaches with 470 uF (minimum 2.56 V). Hand check: charge sharing alone gives 0.4 to 6.4 V, lower than the simulated minimum because the converter adds current. Calculated, not measured. Re-check for Rev B (2026-11-28): BOARD: the gate net holds only Q302, R311 (1 k) and R312 (100 k). DATASHEET (AO3401A): Ciss 645 pF, Vgs +-12 V, pulsed drain current 27 A. The inputs are confirmed. As built at the typical level the model gives 40 to 51 A through the FET and the rail down to 2.2 to 3.8 V. The fix first suggested (10 k, 100 nF) was simulated and is too weak: 5.8 to 7.9 A and the rail still falls to 2.9 to 8.4 V.
- **Confidence:** Mechanism: high (it follows from the schematic). Numbers: low to medium, they depend on the transmitter's input capacitor and wiring.
- **Rev B:** R311 47 k and a 1 uF capacitor from gate to source (across R312): 0.65 to 2.4 A through the FET, the rail stays above 10.0 V, the transmitter is on after 7 to 11 ms, 5 mJ (100 uF) to 23 mJ (470 uF) in the FET. With the capacitor at 30 % of its value (bias) the peak is 1.4 to 4.7 A and the rail still holds 9.4 V. The datasheet's safe-operating-area plot (read by eye) covers this up to about 220 uF of transmitter capacitance; slow it further for more. A capacitor from gate to drain also works but pulls the gate 0.44 V negative at power-up: rejected. Room: a free 0402 place 1.5 mm west of R312 with nothing foreign under it.

### TR-2 - 5V_SYS has little hold-up for the break-before-make gap of the power muxes

- **Step:** 4, Transient
- **Evidence:** DATASHEET (TPS2116): the switch-over is break-before-make, the output is unpowered for tSW (8 us typical at 5 V, 10 ohm, 10 uF; no maximum given) and 'will dip depending on the load current and output capacitance'. BOARD: 5V_SYS carries 5 x 1 uF + 4.7 uF + 3 x 100 nF = 10 uF nominal, about 3.2 uF under 5 V bias (generic bias model, 2.4 to 4.3 uF). Simulated and hand value I x tSW / C agree within 10 mV: at 8 us the rail falls to 4.28 V at the typical load (0.24 A) and 3.57 V at the worst load (0.52 A); the 3.3 V MCU rail stays in regulation. With tSW = 20 us and the low capacitance (ASSUMED slow corner) it falls to 2.86 V and 0.50 V, which resets the MCU. The OSD chip is powered straight from 5V_SYS (minimum 3.15 V, DATASHEET) and the three sensor regulators too. Both muxes are wired to pick the higher input (MODE and PR1 to GND, BOARD) and the datasheet states no hysteresis for that mode, so with two live 5 V sources (converter and EXT_5V, or converter path and USB) a load change can flip the choice. The bias model is generic and probably pessimistic for these parts: if they keep 60 % (ASSUMED optimistic, 6 uF) the 8 us dips are 0.3 V and 0.7 V instead of 0.6 V and 1.3 V (hand). Calculated, not measured. Re-check for Rev B (2026-11-28): DATASHEET (TPS2116, pages 10 to 12): with MODE and PR1 at GND the device passes the higher input; switch-over 8 us typical; inputs 6 V absolute maximum. BOARD: both muxes are wired that way; 5V_SYS carries 5 x 1 uF + 4.7 uF + 3 x 100 nF. The inputs are confirmed. Dip per switch-over, hand value I x t / C: 0.60 / 1.31 V as built at 0.24 / 0.52 A (8 us, typical capacitance), 0.14 / 0.30 V with one 22 uF 0805 added, 0.10 / 0.21 V with two, 0.06 / 0.13 V with 47 uF 1206. The hysteresis in highest-voltage mode could not be verified.
- **Confidence:** Medium. The dip formula is exact; tSW at this load and the capacitors' value under bias are the uncertain inputs.
- **Rev B:** One 22 uF 0805 on 5V_SYS (dip 0.14 V instead of 0.60 V at the typical load). The nearest free 0805 place is on the top side at (162.1, 104.7), 0.2 mm from the In3 5V_SYS region; one signal via and one 5V_BEC via have to move. Consider priority mode (MODE to VIN1 with a divider on PR1). Bring-up: scope 5V_SYS while plugging and unplugging USB with the battery connected.

### PDN-1 - MCU supply pin 11 has no close decoupling in electrical terms; pin 75 is decoupled only through its via

- **Step:** 5, PDN
- **Evidence:** The straight-line rule (capacitor within 1 mm of its pin) is met, but the copper path decides the inductance. U101 pin 11: the nearest 100 nF by copper is C105 at 9.47 mm through two vias and the In3 region, loop about 4.47 nH (4.04 to 6.96); its bottom-side capacitor has its own via and does not share the pin's via. Pin 75: C104 on the bottom side, 2.95 nH. Pins 27, 50 and 100 have a same-side capacitor at 1.8, 1.11 and 1.24 nH. Estimated |Z| at the pins stays under the 0.5 ohm target (ASSUMED: 100 mV for a 0.2 A step) up to about 87 MHz at pin 75 and 163 MHz at pin 50 (pessimistic band: 63 MHz). There is an anti-resonance between the 4.7 uF and the 100 nF capacitors near 2.5 to 3.5 MHz that touches the target at pin 75 in the pessimistic band. Re-check for Rev B (2026-11-28): BOARD: the top copper of pin 11 holds no capacitor and its three vias reach only the In3 region; C101, directly under the pin, has its own two vias and is joined to the pin only through In3, 4.2 mm between the vias: confirmed. Pin 75: C104 on the bottom side shares the pin's via, so it is decoupled through the board (2.95 nH), not badly. Pins 27, 50 and 100 have a capacitor on their own top copper.
- **Confidence:** Low-medium: inductances come from closed-form formulas along the real copper path (factor of about 1.5), capacitor ESR, ESL and DC bias are assumed bands, and the LQFP package (several nH) is not in the model.
- **Rev B:** Pin 11: a bottom-layer link of 1.34 mm (0.4 mm wide) from C101 pad 1 to the pin's via at (140.98, 110.785); the way is free of other copper. Add one 1 uF 0402 on 3V3_MCU to fill the gap between 4.7 uF and 100 nF: a free place is 1.7 mm from pin 75 on the top side.

### BK-2 - Hot loop of the 5 V converter: the 100 nF returns through two vias and the 10 uF is on the other side

- **Step:** 6, Converters
- **Evidence:** U301: C303 (100 nF) has 0.26 mm to the VIN pin but its ground return to the PGND pin is 2.97 mm through 2 vias, loop about 1.45 nH (1.06 to 2.38); C302 (10 uF) sits on the top side, about 4.13 nH. Both together: 1.08 nH (0.83 to 1.58). U302: 0.8 nH (0.57 to 1.28). With an ASSUMED switch-node capacitance of 100 to 250 pF this rings at roughly 350 to 400 MHz; the undamped overshoot bound is 7.2 to 15.8 V on top of VIN for U301 (4.4 to 10.5 V for U302). The datasheet allows the SW pin 42 V for less than 20 ns; at 25.2 V the upper bound comes close. Real ringing is damped and usually far below this bound. Re-check for Rev B (2026-11-28): BOARD: C303's ground pad and the PGND pin share the bottom ground pour only through slivers (the one same-layer path is 3.55 mm long and 0.05 mm wide at its narrowest; pins 9 and 8 of the package lie between). The return therefore runs through the via at (143.39, 115.65) and the via in the PGND pad at (141.62, 112.98), 3.2 mm apart, on In6: confirmed. C302 is on the top side with two vias per pad. The 10 V converter is better: C310 (10 uF, same side) has a 0.91 mm ground return at least 0.47 mm wide and a 0.5 mm supply path. The loop inductances themselves were not re-derived.
- **Confidence:** Low: package inductance, switch capacitance and edge times are assumed; only the copper part of the loop comes from the board.
- **Rev B:** Without moving parts: a second ground via in the PGND pad of U301 at (142.7, 113.2), which shortens the return from 3.2 to 2.6 mm (copper only, small gain), and a measurement of the switch node with a short ground spring on the first board. The real fix, a 100 nF 0402 straight across pins 1 and 2 on the bottom layer, has no room today (1.0 mm between the package and L301) and belongs to a re-placement of the converter block.

### SI-1 - In4 is a signal layer without an adjacent ground plane, and it carries a clock and a long data line

- **Step:** 7, Signal integrity
- **Evidence:** BOARD: In4 carries 267 mm of signal on 20 nets, among them SPI2_MISO (30.1 mm), SPI3_SCK (15.1 mm), SPI3_MISO (6.8 mm), VBAT_ADC (7.8 mm) and motor outputs M7, M5, M4, M2. NOTES: In3 above it is the power layer, In5 below it is another signal layer. Field solver (stack-up ASSUMED): a 0.15 mm trace on In4 is 68 ohm under an In3 power region (58 to 72) and 80 ohm where In3 is empty (76 to 84), against 48 ohm on In2 and 58 ohm on the outer layers. Of the In4 track length, 169 mm lie under an In3 power region, 52 mm under no In3 copper but under the ground pour that In2 carries between its traces (BOARD: 55 % of the board, 0.46 mm away, 74 ohm), and 46 mm under neither. Traces on In4 and In5 overlap broadside for 92 mm; the backward coupling coefficient there is 0.25 at full overlap, against 0.09 for two In2 traces 0.1 mm apart. 42 signal vias touch In4. At this board's lengths the calculated effects stay small (crosstalk at most 36 mV, SPI3_SCK overshoot 172 mV at the datasheet's slowest speed-11 edge), so this is a margin and emissions issue, not a predicted failure. Calculated, not measured. Re-check for Rev B (2026-11-28): BOARD: the lengths reproduce (266.8 mm of signal on 20 nets; 170.5 mm under an In3 power region, 51.6 mm under the In2 ground pour only, 44.8 mm under neither; 42 signal vias on In4; no copper zone on In5): confirmed.
- **Confidence:** High for the geometry. Medium for the impedances and coupling: they scale with the assumed stack-up.
- **Rev B:** Give every signal layer a ground plane next to it: for example make In4 a ground plane and move its 267 mm of routing to In2 and In5, or reorder the stack so In3 (power) and In4 swap roles with a ground layer. At least take SPI3_SCK and SPI2_MISO off In4.

### RA-2 - On USB power the polyfuse can trip at the board's own load when warm

- **Step:** 8, Ratings
- **Evidence:** WEB (Littelfuse 0603L series, temperature rerating table): the fitted 0603L050 holds 0.50 A at 23 C, 0.41 A at 40 C, 0.37 A at 50 C, 0.34 A at 60 C, 0.29 A at 70 C and 0.20 A at 85 C; trip current 1.0 A; 0.10 to 0.68 ohm. BOARD and step 2: on USB the fuse carries the whole 5V_SYS load, 0.24 A typical and 0.52 A at the datasheet maxima of the MCU, OSD and flash. Board temperature on USB from the corrected thermal model (task A): 49 C at 25 C ambient (41 to 65 C); the first model gave 58 C. Margin at the typical load: 34 % at 25 C ambient (22 to 40 % over the cooling band), 23 % at 40 C ambient, and none (-6 %) at 40 C ambient with the low cooling value. The load at the datasheet maxima exceeds the hold current even at 25 C. A fuse above its hold current may trip, it does not have to: the trip current is twice the hold current. Calculated, not measured.
- **Confidence:** Medium: fuse table from a search result that quotes the datasheet, board temperature from the corrected thermal model.
- **Rev B:** 0.75 A hold in the same 0603 footprint: Littelfuse 0603L075SLYR (C207016; 0.54 A hold at 49 C, margin 54 %). Its resistance is only 0.02 to 0.165 ohm, which removes damping from the USB hot-plug ringing: fit it only together with the damper of TR-3 (worst peak 5.40 V with both, 9.35 V with the new fuse alone). BSMD0603-075-6V (C914092, 0.06 to 0.45 ohm) is a second source.

### RA-3 - Both inductors can saturate before the converter's current limit acts

- **Step:** 8, Ratings
- **Evidence:** DATASHEET (LMR60430): high-side peak current limit 4.2 A minimum, 5.4 A typical, 7.5 A maximum. WEB (TDK SPM3020T-LR): L302 (1.5 uH) saturates at 4.4 A, below the typical limit; L301 (1.0 uH) saturates at 6.3 A, below the limit's upper tolerance. In normal load both are inside their ratings (peak 3.97 A in L301 at 3 A, about 3 A in L302 at 2 A), so this matters in overload, at start-up into a large capacitor and at the transmitter switch-on of TR-1, where the 10 V converter runs at its limit for up to a millisecond. Re-check for Rev B (2026-11-28): DATASHEET pages 22 to 23: 'ideally' the saturation current is at least the high-side current limit (4.2 / 5.4 / 7.5 A, page 6); 'in any case' it must not be below the peak inductor current at full load. L301: 6.3 A against a 4.0 A peak. L302: 4.4 A against 3.0 A. The mandatory rule is met, the ideal one is not: confirmed as a guideline, not a violation.
- **Confidence:** Medium: inductor figures from the catalogue via search, not from a downloaded datasheet.
- **Rev B:** L302: FHD3020S-3R3MT saturates at 5.5 A (2.2 x the peak, above the typical current limit). L301: the same-footprint 1.5 uH part has 4.4 A (1.2 x the 3.67 A peak), which is less margin than today; a 4.4 x 4.1 mm part (5.0 A) needs the block re-placed. Until then rate the 5 V rail at 2 A continuous (TH-1) and keep the transmitter soft start of TR-1.

### MF-2 - 72 vias touch pads: the order must use filled and capped vias, and the small vias cost extra

- **Step:** 9, Manufacturing
- **Evidence:** BOARD: 49 vias have their centre inside a pad of their own net (the fab notes count 49) and 72 have their hole overlapping a pad; none is in a pad of another net. Without filling and capping, solder wicks into those holes. WEB (jlcpcb.com news page on POFV): filled and capped vias are the default on 6 to 20 layers. WEB (capabilities search): vias of 0.4 / 0.2 mm are inside the limits (0.25 / 0.15 mm minimum, pad at least 0.1 mm over the hole) but carry an extra charge. All 449 vias are that size. Re-check for Rev B (2026-11-28): The two counts are both right. 49 vias have their centre inside a pad of their own net (what the pre-fab notes counted). 23 more have the centre outside the pad, but the 0.2 mm hole cuts the pad edge by 0.01 to 0.10 mm. 49 + 23 = 72; none touches a pad of another net. The 23 are listed in results/revb_checks.json (via_in_pad.edge_only).
- **Confidence:** High for the counts; the fab's terms are from search results and must be confirmed on the quote.
- **Rev B:** Keep 'filled and capped vias' in the order notes: the 49 true vias in pads need it in any case. Moving the 23 edge vias clear of their pads brings no saving while the 49 remain; do it only where the routing is opened anyway.

### FW-1 - UART7_RX and motor output 2 are on pins that are not 5 V tolerant

- **Step:** 10, Firmware
- **Evidence:** DATASHEET (DS12110 pin table, pages 64 to 86): PE7 and PE8 have I/O structure TT_ha and PB1 TT_a ('TT: 3.3 V tolerant I/O'); inputs on TT pins are limited to 4.0 V absolute. BOARD: PE7 is UART7_RX on J607 pin 6, a connector whose pin 1 supplies 5 V; PB1 is motor output 2 on J601 and pad TP655. Every other pin that leaves the board is FT (5 V tolerant). The MATEKH743 pin-out, which this board follows, has the same property. Re-check for Rev B (2026-11-28): BOARD: PE7 (UART7_RX) goes only to J607 pin 6 (that socket also carries 5 V on pin 1); PB1 (motor 2) goes only to J601 pin 6 and pad TP655. No 5 V device on the board connects to either pin: the risk is external only. DATASHEET: TT pins 4.0 V absolute maximum, positive injection current not allowed. Confirmed.
- **Confidence:** High (datasheet pin table, netlist).
- **Rev B:** Mark UART7 as '3.3 V only' on the pad card and, with MF-5, on the silkscreen. A 1 k series resistor in UART7_RX would limit the current into the pin's protection, but the nearest free 0402 place (1.7 mm from the MCU pin) has two foreign vias under it: fit it only if the routing there is opened anyway. Keep bidirectional DShot lines at 3.3 V.


## Low (23)

### DC-4 - 3.3 V rails, sensor rails and the ground return drop very little

- **Step:** 2, DC power
- **Evidence:** Worst case, typical copper: 3V3_MCU 10.1 mV at the farthest MCU pin (range 8.4 to 13.2); 3V3_A 0.3 mV; IMU and barometer rails below 0.2 mV; ground rise at any load pin below 2.5 mV with 5 A returning. Chain from the buck to the MCU regulator input at the worst case: 138 mV (5V_BEC) + 2 x 19 to 31 mV (TPS2116 at 0.52 A, datasheet 37 to 60 mOhm) + 23 mV (5V_AUX) + 22 mV (5V_SYS) = about 0.24 V, leaving about 4.75 V at the TLV75733 input.
- **Confidence:** High for the copper; the regulator set-point tolerance is not included.
- **Rev B:** None needed.

### TH-2 - Still air with the transmitter on: the board runs at 50 to 100 C, and reaches the 85 C rating of the sensors only with the least cooling

- **Step:** 3, Thermal
- **Evidence:** Re-checked 2026-11-28 (THERMAL_CHECK.md); this finding was 'medium'. First analysis, 2.23 W in still air at 25 C: board mean 85 C (70 to 115), flash 89 C, IMUs 87 / 86 C, barometers 84 C, against an 85 C limit. Two errors pulled in opposite directions: the typical loss is 3.07 W, not 2.23 W (converter losses from the datasheet plot), and the bare-board boundary left out the wires, mounts and part surfaces (37 mW/K to ambient; 85 mW/K with them). Corrected, typical FPV load, still air, 25 C: board mean 63 C (48 to 101), hottest sensor 66 C (52 to 103), flash 68 C (53 to 107), MCU 86 C (71 to 123). With airflow: board 40 C (34 to 55), sensors 42 C (36 to 57). On USB only (1.21 W): MCU 72 C (64 to 88).
- **Confidence:** Medium-low for absolute values. Calculated, not measured. Wire and mount terms are estimates; the upper end of each range is a bare board in dead air.
- **Rev B:** No board change. Note in the bring-up notes: on battery with the transmitter on, use a fan on the bench. Lower converter loss (TH-5) helps directly.

### TR-4 - Converter start-up and load steps: no problem found, but the loop is assumed

- **Step:** 4, Transient
- **Evidence:** No vendor SPICE model of the LMR60430 was available, so an averaged current-mode model with the DATASHEET soft start (6 ms) and an ASSUMED loop crossover (40 / 80 / 150 kHz) was used. Start-up overshoot under 6 mV (soft start). Load step 0.87 to 3 A on 5 V: droop 72 / 190 / 505 mV (best / typical / worst), hand estimate dI / (2 pi fc C) 95 / 249 / 663 mV. Step 0.2 to 2 A on 10 V: 38 / 103 / 276 mV. The worst 5 V case (10 % droop) follows from the low effective output capacitance of the 22 uF 0603 parts (step 6). The hand value uses the same assumed crossover, so it checks the simulation, not the assumption. Calculated, not measured.
- **Confidence:** Low: the real loop response is not in the datasheet text; treat the numbers as an order of magnitude.
- **Rev B:** Measure the load-step response at bring-up (LED strip on and off). 22 uF capacitors in 0805 would roughly double the effective capacitance.

### TR-5 - Battery input: the TVS is needed on 6S when the board is plugged in alone, and it is stressed beyond its rated surge current

- **Step:** 4, Transient
- **Evidence:** Bench case, board alone on the pack leads (no ESC capacitor in parallel), effective input capacitance 3.9 to 7.3 uF (two 10 uF 50 V 0805 and two 100 nF under bias), lead 100 to 400 nH and 20 to 50 mohm (ASSUMED), contact closing in 50 ns (worst case). 6S at 25.2 V without the TVS: 37.9 / 45.0 / 48.0 V at the converter inputs (hand formula identical), above the 42 V absolute maximum in two of three cases. With the TVS2700 (DATASHEET breakdown 29.3 / 31.2 / 33.9 V, 30 mohm): 32.0 / 33.9 / 35.9 V, 6 to 10 V below the limit. The TVS then carries 57 to 82 A for a few microseconds (2.4 to 3.5 mJ); its rating is 40 A for an 8/20 us surge and the datasheet gives none for shorter pulses. 4S: 25.3 to 32.0 V, the TVS does not conduct. In normal use the ESC capacitor on the same pads damps this. Load-step ringing of the input (2.7 A step): within +/-0.25 V at 127 to 187 kHz. Calculated, not measured.
- **Confidence:** Medium for the clamp level (datasheet values), low for the TVS stress (no short-pulse rating to compare with).
- **Rev B:** Keep the TVS. State in the user notes that the board is to be powered together with the ESC (its capacitor on the same pads), or add a damping capacitor (electrolytic or polymer, 35 V) at the battery pads.

### PDN-2 - The VDDA ferrite-bead filter can peak near 150 kHz

- **Step:** 5, PDN
- **Evidence:** FB101 (600 ohm at 100 MHz) with the 2.2 uF on 3V3_A forms a lightly damped LC. With the bead taken as 0.3 ohm + 1 uH (ASSUMED, its curve was not retrieved) the impedance at the VDDA / VREF+ pins peaks at about 3.1 ohm (2.5 to 4.1) between 126 and 183 kHz. Above 1 MHz it is below 0.2 ohm.
- **Confidence:** Low: the bead model is a guess. The mechanism (bead plus ceramic capacitors without damping) is well known.
- **Rev B:** Check the bead's impedance curve; if the peak is real, add a 1 to 2 ohm resistor in series with one of the 1 uF capacitors or use a resistor instead of the bead.

### PDN-3 - VCAP capacitors: value under bias and the ground return of C108 need a check

- **Step:** 5, PDN
- **Evidence:** The datasheet asks for 2.2 uF (+-20 %) with low ESR on each VCAP pin. C107 and C108 are 2.2 uF 0603 at about 1.2 V; a generic DC-bias model leaves 1.894 uF (1.42 to 2.2), i.e. inside the tolerance in the typical case but not in the pessimistic one. Both are on the bottom side behind a via: loop 3.04 nH (C107) and 3.94 nH (C108). The ground pad of C108 is 2.39 mm from the nearest ground via.
- **Confidence:** Low: the bias loss is a generic model, not the vendor curve of the fitted part.
- **Rev B:** Read the DC-bias curve of the fitted 2.2 uF part at 1.2 V; give C108 its own ground via.

### PDN-4 - Sensor, OSD and flash supplies are below their targets; the four capacitors over the distance limits cost almost nothing

- **Step:** 5, PDN
- **Evidence:** IMU1, IMU2, both barometers, the OSD and the flash have a same-side 100 nF within 0.03 to 0.9 mm of copper (0.6 to 1.1 nH); their estimated |Z| stays below the targets (2 to 10 ohm, ASSUMED) from 100 kHz to at least 400 MHz. Capacitors over the 1 mm / 3 mm limits: C102 (+0.05 mm), C106 (+0.04 mm), C306 (+0.40 mm), C503 (+0.53 mm). At 0.26 nH/mm (0.3 mm strip, 0.12 mm over the plane) that is +0.01 to +0.14 nH, or at most +0.09 ohm at 100 MHz: small against the 1 to 4 nH of the via paths.
- **Confidence:** Medium for the ranking; absolute impedances carry the model's factor of about 1.5.
- **Rev B:** None needed for these.

### BK-3 - Both ADC inputs run under the converters and the MCU crystal sits over the 5 V converter

- **Step:** 6, Converters
- **Evidence:** BOARD (re-checked 2026-11-28): CURR_ADC on In5 runs 4.05 mm under the inductor L301 (not under the converter IC, as first written) and VBAT_ADC 2.85 mm under U302, with the In6 ground plane between; Y101 on the top side overlaps U301 on the bottom by 6.4 mm2, with HSE_IN 1.09 mm and HSE_OUT 1.51 mm over it and both ground planes (In1, In6) between. Those planes are whole there: 93 to 99 % copper under each of U301, L301, U302 and L302. Same-layer neighbours of the switch nodes are 3 mm or more away; the capacitive current into them is 1.5 to 2.6 uA per edge by a thin-wire image formula, negligible. Magnetic coupling through a plane: a sheet of 1.13 mohm per square passes about 15 % of a 2 MHz field with a 6 mm structure and 5 % with a 20 mm structure (thin-sheet formula), less at the harmonics. Both ADC inputs also have an RC filter at the MCU with its corner at 1.6 to 1.7 kHz (BOARD: 1 k and 100 nF; 15 k // 1 k and 100 nF). The source field of the inductor is not known, so no absolute noise figure is given.
- **Confidence:** Geometry: high. Effect: expected to be small for the reasons given, not quantified in volts.
- **Rev B:** No change needed for Rev B. If the converter block is re-placed anyway, keep the ADC traces and the crystal out from under it. Bring-up: look at the ADC noise with the converters loaded.

### BK-4 - The 8 mm keep-out is honoured, with 0.7 mm to spare at the closest pair

- **Step:** 6, Converters
- **Evidence:** Centre-to-centre distances from the IMUs, barometers and Y501 to the inductors and converter ICs (20 pairs): smallest U205 to L302 8.72 mm (F/B sides), Y501 to L302 8.83 mm (F/B sides), U204 to U301 10.81 mm (B/B sides). Nearest pad-to-pad distance: 5.45 mm. Estimated output ripple at full load: 5 V 15.5 mV peak-to-peak (13.5 to 17.9), 10 V 7.1 mV (5.7 to 8.5), with the output capacitors at 17.0 of 66.0 uF and 26.4 of 132.0 uF under bias (generic model).
- **Confidence:** High for the distances; low for the ripple (capacitor data assumed).
- **Rev B:** None for the keep-out.

### SI-2 - SPI2_MISO is driven by a fast buffer over 45 mm with no series resistor

- **Step:** 7, Signal integrity
- **Evidence:** BOARD: U503 (SN74LVC1G17) drives the MCU pin PB14 through 44.8 mm, 30.1 mm of it on In4. The buffer's edge time is not in its datasheet (ASSUMED 0.7 / 1.0 / 2.0 ns; output resistance ASSUMED 10 / 20 / 30 ohm). ngspice, lossless line: overshoot at the MCU pin 1310 / 963 / 269 mV with the typical driver, up to 1934 mV with the stiff one; ring-back 463 mV at the 1 ns edge. Round trip 0.59 ns, about as long as the edge. The data is sampled half a bit later, so no bit error is expected; the pin sees up to about 5.2 V for under a nanosecond. Calculated, not measured.
- **Confidence:** Medium to low: the driver's real edge is unknown.
- **Rev B:** A 33 ohm resistor at the output of U503. Check in the STM32H743 pin table that PB14 is a 5 V tolerant (FT) input.

### SI-3 - Fast GPIO speed settings are not needed anywhere and would make the long lines ring

- **Step:** 7, Signal integrity
- **Evidence:** DATASHEET (STM32H743 table 63): output edges of 1.5 ns at most at speed 11, 1.8 ns at 10, 2.8 ns at 01, 10 ns at 00 (10 pF). BOARD: 15 of 99 signal nets have a round trip longer than a third of a 1.5 ns edge; the longest are UART, LED, buzzer and CAN lines of 47 to 64 mm. With 100 mm of harness (ASSUMED 120 ohm) motor line M6 overshoots by 1235 mV at speed 01 and 252 mV at speed 00 at the ESC input (typical driver). SPI2_SCK and SPI3_SCK overshoot by 199 and 172 mV at speed 11 and not at all at speed 01. The IMU buses (3 to 14 mm) are short at every setting. Calculated, not measured.
- **Confidence:** Medium. The harness and ESC input are assumed; the trend with edge time is robust.
- **Rev B:** Firmware: speed 00 for motors, UART, LED strip, buzzer and CAN; speed 01 for SPI2 and SPI3; speed 01 or 10 for the IMU buses. Board: footprints for 47 to 100 ohm series resistors on the eight motor outputs.

### SI-4 - Crosstalk between parallel traces is small

- **Step:** 7, Signal integrity
- **Evidence:** BOARD: 156 net pairs run in parallel within 0.6 mm or over each other on In4/In5, 410 mm of coupled length in total (163 mm closer than 0.15 mm). Coupling coefficients from the 2D field solver, checked against exact stripline formulas within 1 %. Largest estimate: SPI2_MISO onto UART6_TX, 36 mV at a 2.5 ns edge and 90 mV at 1 ns (ASSUMED band), against a noise margin of about 1 V. Onto the video nodes: at most 16 mV in nanosecond pulses. Onto USB: 16 mV. The two ADC inputs carry 100 nF, which reduces the coupled charge to under 10 uV. No crystal net and no switch-node track runs parallel to another signal. Calculated, not measured.
- **Confidence:** Medium: per-pair estimate with matched-line coefficients, assumed stack-up and edges.
- **Rev B:** None needed. A ground plane next to In4 (SI-1) would halve the largest values.

### SI-5 - Most layer changes have no ground via beside them

- **Step:** 7, Signal integrity
- **Evidence:** BOARD: 212 signal vias; 59 stay between layers that share a reference plane, 153 change it (In1 to In6, or to or from In4). Of those, 89 have no ground via within 1 mm and 39 none within 2 mm. Among them: SPI3_SCK (2 vias, nearest ground via up to 2.2 mm), SPI1_SCK (2.2 mm), SPI1_MOSI (2.9 mm), VIDEO_IN (3.4 mm), both USB lines (one each, per the route score). The route score of 2026-11-28 also counts 223 mm of signal over gaps of the adjacent plane in 673 crossings, mostly via antipads. On a 36 mm board with both ground planes tied by vias throughout, a detour of 2 to 3 mm adds about 1 to 2 nH (hand estimate), small against the edges used.
- **Confidence:** High for the counts (board file), medium for the consequence.
- **Rev B:** Add a ground via beside each layer change of the SPI clocks, video and USB where the routing leaves room.

### SI-6 - Crystals: loading is plausible; the layout length rules are missed by small amounts

- **Step:** 7, Signal integrity
- **Evidence:** Y101 (8 MHz): legs 2.33 and 5.49 mm (rule 5 mm), top layer, no vias, solid In1 below. Stray per leg 6.2 and 6.5 pF (5 pF pin, DATASHEET; pads and trace from the field solver). With the 14 pF capacitors the crystal sees 10.0 to 10.2 pF against 12 pF specified (WEB, LCSC C2842191); ST's rule of thumb of 10 pF per leg would give 12.0 pF. Offset +9 to +35 ppm (motional values ASSUMED). gm_crit 0.46 mA/V against 1.5 mA/V allowed (DATASHEET), using ESR 200 ohm and C0 3 pF (WEB). Y501 (27 MHz): legs 11.13 and 9.07 mm (rule 11 mm, equal within 1 mm: difference 2.06 mm). No load capacitors, as the MAX7456 datasheet prescribes (WEB); the board adds 3.2 to 3.5 pF across the crystal. The AT7456E's on-chip load is not in its datasheet, and the crystal's rated load for this order code was not confirmed, so that comparison could not be made. Calculated, not measured.
- **Confidence:** Medium for Y101, low for Y501 (two unknowns).
- **Rev B:** Y101: 15 or 16 pF load capacitors would centre the load on 12 pF if the stray really is 6 pF; decide after measuring the frequency. Y501: measure the 27 MHz clock on CLKOUT before changing anything.

### SI-7 - USB and video lines: uncontrolled impedance, harmless at these speeds; video uses five vias

- **Step:** 7, Signal integrity
- **Evidence:** USB D+ / D-: 43.3 and 42.0 mm (limit 50), skew 1.3 mm (limit 3), two vias each, mostly on In2. Single-ended impedance 48 to 74 ohm along the path, not a 90 ohm pair. Full-speed edges are 4 to 20 ns against a round trip of 0.62 ns, so the lines are electrically short by a factor of 6 or more. VIDEO_IN 35.1 mm and VIDEO_AC 43.9 mm with five vias each (routing rule: three), 48 to 74 ohm in a 75 ohm system: at 6 MHz the lines are under a thousandth of a wavelength, so the mismatch has no effect. Calculated, not measured.
- **Confidence:** High.
- **Rev B:** None needed for full-speed USB and composite video. A high-speed USB or digital video revision would need controlled impedance.

### RA-1 - The transmitter connector runs its contacts at their rated current at the 2 A design load

- **Step:** 8, Ratings
- **Evidence:** BOARD: J605 (JST SH, 8 pins) carries 10V_VTX on pins 1 and 2 and ground on pins 3 and 4. WEB (JST eSH data sheet): 1.0 A per contact with AWG 28 wire. At the 2 A design maximum of the 10 V rail that is 1.0 A per contact, 100 % of the rating, with no allowance for unequal sharing between the two wires. The pads TP611 and TP612 are on the same net. NOTES: LAYOUT_NOTES.md already records this ('nominal 1 A per SH contact, not a guarantee of equal sharing. For sustained VTX loads above 1.5 A use the 10 V solder pad'); the audit confirms it.
- **Confidence:** High (netlist and connector rating); the 2 A figure is the design assumption for the load.
- **Rev B:** State 1.5 A as the limit through J605 and direct higher loads to the solder pads, or give the 10 V output a third contact pair or a larger connector.

### RA-4 - Smaller margins: transmitter switch gate, TVS stand-off, 5.5 V USB sources, 5 V converter at its rated current

- **Step:** 8, Ratings
- **Evidence:** Q302 gate-source 10.0 to 10.3 V when on, against +/-12 V (DATASHEET): 14 to 17 % margin. TVS2700 stand-off 27 V against 25.2 V (7 %), 26.1 V with 4.35 V cells (3 %); breakdown from 29.3 V, so ESC braking spikes above that are absorbed by a 2 x 2 mm part. A USB Type-C source at 5.5 V puts U304 at its recommended limit and 5V_SYS at about 5.4 V, above the OSD chip's 5.25 V recommended maximum (6 V absolute). The 5 V converter is rated 3 A and the design maximum is 3.0 A. SW-node peak: 25.2 V plus 4 to 16 V of undamped ringing bound against 42 V for 20 ns. All inside absolute maxima. The audit table has 62 rows: 35 pass, 21 watch, 6 flag.
- **Confidence:** High for the ratings read from local datasheets; the stresses are calculated.
- **Rev B:** A gate divider on Q302 (with TR-1), a TVS with 28 to 30 V stand-off if 4.35 V cells are to be supported, a note on the EXT_5V and USB voltage limits.

### RA-5 - The ESC connector's battery pin neither powers the board nor is it measured

- **Step:** 8, Ratings
- **Evidence:** BOARD (netlist): J601 pin 1 (ESC_VBAT, also pad TP650) goes to the cathode of D601 (BAS21WS); its anode goes through R603 (10 k) to VBAT_PAD. Current can only flow from the board to the connector, through 10 k. The battery divider R313 / R314 measures VBAT_PAD. So a harness that brings the battery on pin 1 does not power the board, and the pin is not sensed. The report's part list calls D601 'ESC VBAT sense diode'; no further intent is recorded.
- **Confidence:** High for the connection; the intent is not recorded.
- **Rev B:** Decide the intent: for sensing or powering from the harness the diode must point the other way (and 10 k removed for power). Otherwise remove D601 and R603. Bring-up: power the board through the BAT+ and GND pads.

### MF-3 - Fab limits are met with 0.01 mm to spare, and only through the custom rules file

- **Step:** 9, Manufacturing
- **Evidence:** BOARD (KiCad helper and DRC on a copy): narrowest track 0.10 mm, smallest gap 0.0996 mm, via 0.4 / 0.2 mm with a 0.10 mm ring, nearest holes 0.261 mm, copper to edge 0.5 mm. WEB (JLCPCB capabilities, multilayer): 0.09 / 0.09 mm, via 0.25 / 0.15 mm, 0.2 mm hole to hole, 0.2 mm to the edge. KiCad's check gives 0 errors, 0 unconnected, parity 0 with H743_FC.kicad_dru beside the board, and 907 errors without it (the net-class defaults are 0.2 mm and 0.6 / 0.3 mm). Three footprints (U204, U301, U302) have pad gaps of 0.15 to 0.175 mm: their mask dams survive only if the fab does not enlarge the openings.
- **Confidence:** High for the board's numbers; limits from a search result.
- **Rev B:** Keep the .kicad_dru with the board files. Put the real rules into the project's board setup so the file checks itself.

### MF-4 - Placement file is consistent with the board; rotations against JLCPCB's library remain unchecked

- **Step:** 9, Manufacturing
- **Evidence:** fab/positions.csv: 147 rows for 147 fitted parts, none for the 14 DNP parts, every position at its footprint origin, every rotation equal to the board's (back side as 180 minus KiCad's). BOM: 64 lines, 147 parts, footprint, value and LCSC number equal to the schematic everywhere; 113 resistor and capacitor values agree with the value codes in their part numbers. DNP lists of schematic and board are identical. Not verifiable offline: the zero rotation JLCPCB's own library uses per package. 21 packages have a pin 1 or polarity. The community correction table (WEB, JLCKicadTools) has entries for SOT-23 and SOT-23-5 (-90), LQFP-100 (+270), HTSSOP-28 (+270), the DPS310 LGA-8 (+90) and WSON-8 6x5 (-90); none was applied. J401's origin is 1.21 mm from the middle of its pads.
- **Confidence:** High for the consistency checks.
- **Rev B:** In JLCPCB's placement preview, check pin 1 of the 21 packages listed in results/step9_summary.md and the position of J401 before paying.

### MF-5 - No text on the silkscreen

- **Step:** 9, Manufacturing
- **Evidence:** BOARD: both silkscreen layers hold 99 strokes and outlines (0.15 mm) and no text: no pad names, no polarity marks in words, no board name or revision. NOTES: removed on request; a separate pad card exists. WEB: JLCPCB's minimum text height is 1.0 mm, the project rule says 0.8 mm.
- **Confidence:** High.
- **Rev B:** At least BAT+, GND, 5V, 10V and the board name and revision in 1.0 mm text where there is room; keep the pad card with every board.

### FW-2 - Pin assignment is electrically consistent; documents disagree on the flash type

- **Step:** 10, Firmware
- **Evidence:** 53 alternate-function entries of H743_FC_pin_assignment.csv agree with the STM32H743 pin table (WEB, ArduPilot's STM32H743xx.py) and 13 DMA request numbers agree with ST's HAL header (WEB). No timer is shared between motors and other functions (TIM3, TIM4, TIM5 for the motors; TIM1 LED strip; TIM2 buzzer); no motor is on a complementary output; the two IMU interrupts use different EXTI lines; both ADC channels are right. 50 pins follow the MATEKH743 pin-out. But the pin assignment names the SPI3 memory W25N01GV (1 Gbit NAND) while the BOM and board carry W25Q128JVPIQ (128 Mbit NOR; JEDEC EFh 4018h, DATASHEET): the firmware driver and the log capacity (16 MB) follow the fitted part.
- **Confidence:** High.
- **Rev B:** Correct the pin assignment document, or fit the NAND part if 1 Gbit of log space was the intent (different driver, same footprint family to be checked).

### FW-3 - Firmware limits that follow from the hardware choices

- **Step:** 10, Firmware
- **Evidence:** Two different IMUs (ICM-42688-P, BMI270): Betaflight combines two gyros only if they are the same part, so one is used at a time. Two barometers on I2C2 (DPS310 at 0x76, BMP388 at 0x77: BOARD and DATASHEET): Betaflight and iNav use one. Betaflight's bitbang DShot must use TIM8 because TIM1 drives the LED strip. ArduPilot's bidirectional DShot needs PA0 and PA1 on TIM2 (as in MatekH743-bdshot), which leaves the buzzer on/off only. Eight motors, LED strip and ADC take 10 of the 16 DMA streams; all four SPI buses with DMA would need 8 more. No SD card, no VBUS sense, no CAN transceiver fitted. The board's forward direction is not recorded, so IMU alignment is open. Draft target files for the three firmwares are in analysis/firmware/, never compiled.
- **Confidence:** Medium: firmware behaviour is from the fetched target files and from memory of the sources, not from a build.
- **Rev B:** Record the forward direction and the IMU alignment in the project notes. Build and test the drafts before relying on them.

## Rev B recommendations, in one list

Nothing below was applied to the design files.

- **DC-1** (high): Four more vias inside the BAT+ pad at (155.5, 121.5), (154.9, 121.5), (155.5, 122.1) and (154.9, 122.1), filled and capped like the board's other vias in pads; with the existing via that makes 5. Two further places exist within 0.8 mm for the 6 that the 3.9 A design maximum on 3S asks for. Copper only, no part moved.
- **DC-2** (high): At J605: two or three more vias in the bottom copper and a wider In2 link. At the switch: turn or shift Q302 about 3 mm east so its source reaches the two free via places (done together with the soft-start capacitor of TR-1), or keep one via and publish 1.5 A for the 10 V rail (one via at 1.5 A is 1.0 to 1.3 x the conservative rating). Widen the In3 strips where the current density map shows more than about 150 A/mm2.
- **TR-3** (high): A damper behind the fuse: 22 uF 25 V 0805 (C45783) in series with 1 ohm (C25086), from VBUS to ground next to C324. All 36 corners stay at or below 5.05 V (5.56 V from a 5.5 V source). A 22 uF 0603 is not enough (5.57 V; 6.13 V from 5.5 V) and neither is the first suggestion of 4.7 to 10 uF with 0.5 ohm. The 22 uF adds 8 to 14 uF effective to VBUS, about USB's 10 uF inrush limit. Room: a free 0805 place on the top side 2.7 mm east of C324, on the VBUS track. Bring-up: measure the peak with the cables that will be used.
- **BK-1** (high): L301 1.5 uH in the same footprint: SPM3020T-1R5M-LR (C2046769, the part now used as L302): 1.76 x the minimum, peak 3.67 A at 3 A. Its saturation current is 4.4 A (1.2 x the peak) and its loss is 0.14 W higher at 3 A. Larger step, only with the converter block re-placed: 3.3 uH SPM4020T-3R3M-LR at 1 MHz (R301 34 k), which also lowers the converter temperature (TH-5).
- **BK-5** (high): L302 3.3 uH: 1.92 x the minimum (1.54 x at -20 %), ripple 0.92 A, Q 0.68 from a full 3S pack to 6S. In the same 3 x 3 mm footprint: FHD3020S-3R3MT (LCSC C5381896, Isat 5.5 A, 98 mohm; the maker's land pattern has to be checked against the footprint). The TDK part SPM4020T-3R3M-LR (C494329, 4.4 x 4.1 mm) clashes with 8 neighbours and needs the converter block re-placed.
- **MF-1** (high): MCU: keep STM32H743VIT6 and buy or consign it (LCSC lists a volume offer: 5400 pieces, minimum 540, 7 days, until 2026-12-09); no drop-in is in stock. Converter: LMR604305SBRAKRQ1 (C54148116, the 'B' variant, same footprint, 20 in stock: prototypes only), RT 15 k for 2 MHz (DATASHEET table 8-2). Barometer: DPS368XTSA1 (C3232508, 3988; same footprint and registers). Inductor: with BK-1. Resistors and buffer: stocked second sources are in REV_B_CHANGES.md.
- **DC-3** (medium): A 0.5 to 1.0 mm link of 8 to 10 mm from the L301 output vias to U303 pin 3 on In2 or In5 (two or three signal tracks have to be nudged), which takes the tap from about 41 to about 8 mohm; three more vias fit in the LED-strip pad TP642; widen the neck at (136.3, 92.9). At the typical load the drop is 42 mV, so this can also be accepted as it is.
- **TH-1** (medium): Do not publish 5 V 3 A and 10 V 2 A as simultaneous continuous ratings until measured; rate 5 V at 2 A continuous. Cut the converter loss (TH-5). Optional: replace the linear 5 V to 3.3 V step for the MCU, or use a regulator with an exposed pad.
- **TH-3** (medium): State airflow as a requirement above about 3 W of board loss; measure both converter efficiencies and the MCU temperature on the first board.
- **TH-4** (medium): Calibrate gyros after warm-up (firmware supports it); the IMU heater, if fitted later, removes most of this. Lower converter loss (TH-5) reduces both rise and gradient.
- **TH-5** (medium): Recalculated with the same thermal model (results/revb_thermal.json). 5 V converter at 1 MHz (R301 34 k) with 3.3 uH: its loss falls from 0.68 to 0.46 W at the typical load and its junction from 93 to 82 C in still air, from 107 to 90 C at the worst realistic load in airflow; board total 3.07 to 2.89 W. This needs a 4.4 x 4.1 mm inductor and the converter block re-placed. The values-only inductor change of BK-1 and BK-5 does not help: it raises the board loss by 0.06 to 0.4 W (1 to 3 K).
- **TR-1** (medium): R311 47 k and a 1 uF capacitor from gate to source (across R312): 0.65 to 2.4 A through the FET, the rail stays above 10.0 V, the transmitter is on after 7 to 11 ms, 5 mJ (100 uF) to 23 mJ (470 uF) in the FET. With the capacitor at 30 % of its value (bias) the peak is 1.4 to 4.7 A and the rail still holds 9.4 V. The datasheet's safe-operating-area plot (read by eye) covers this up to about 220 uF of transmitter capacitance; slow it further for more. A capacitor from gate to drain also works but pulls the gate 0.44 V negative at power-up: rejected. Room: a free 0402 place 1.5 mm west of R312 with nothing foreign under it.
- **TR-2** (medium): One 22 uF 0805 on 5V_SYS (dip 0.14 V instead of 0.60 V at the typical load). The nearest free 0805 place is on the top side at (162.1, 104.7), 0.2 mm from the In3 5V_SYS region; one signal via and one 5V_BEC via have to move. Consider priority mode (MODE to VIN1 with a divider on PR1). Bring-up: scope 5V_SYS while plugging and unplugging USB with the battery connected.
- **PDN-1** (medium): Pin 11: a bottom-layer link of 1.34 mm (0.4 mm wide) from C101 pad 1 to the pin's via at (140.98, 110.785); the way is free of other copper. Add one 1 uF 0402 on 3V3_MCU to fill the gap between 4.7 uF and 100 nF: a free place is 1.7 mm from pin 75 on the top side.
- **BK-2** (medium): Without moving parts: a second ground via in the PGND pad of U301 at (142.7, 113.2), which shortens the return from 3.2 to 2.6 mm (copper only, small gain), and a measurement of the switch node with a short ground spring on the first board. The real fix, a 100 nF 0402 straight across pins 1 and 2 on the bottom layer, has no room today (1.0 mm between the package and L301) and belongs to a re-placement of the converter block.
- **SI-1** (medium): Give every signal layer a ground plane next to it: for example make In4 a ground plane and move its 267 mm of routing to In2 and In5, or reorder the stack so In3 (power) and In4 swap roles with a ground layer. At least take SPI3_SCK and SPI2_MISO off In4.
- **RA-2** (medium): 0.75 A hold in the same 0603 footprint: Littelfuse 0603L075SLYR (C207016; 0.54 A hold at 49 C, margin 54 %). Its resistance is only 0.02 to 0.165 ohm, which removes damping from the USB hot-plug ringing: fit it only together with the damper of TR-3 (worst peak 5.40 V with both, 9.35 V with the new fuse alone). BSMD0603-075-6V (C914092, 0.06 to 0.45 ohm) is a second source.
- **RA-3** (medium): L302: FHD3020S-3R3MT saturates at 5.5 A (2.2 x the peak, above the typical current limit). L301: the same-footprint 1.5 uH part has 4.4 A (1.2 x the 3.67 A peak), which is less margin than today; a 4.4 x 4.1 mm part (5.0 A) needs the block re-placed. Until then rate the 5 V rail at 2 A continuous (TH-1) and keep the transmitter soft start of TR-1.
- **MF-2** (medium): Keep 'filled and capped vias' in the order notes: the 49 true vias in pads need it in any case. Moving the 23 edge vias clear of their pads brings no saving while the 49 remain; do it only where the routing is opened anyway.
- **FW-1** (medium): Mark UART7 as '3.3 V only' on the pad card and, with MF-5, on the silkscreen. A 1 k series resistor in UART7_RX would limit the current into the pin's protection, but the nearest free 0402 place (1.7 mm from the MCU pin) has two foreign vias under it: fit it only if the routing there is opened anyway. Keep bidirectional DShot lines at 3.3 V.
- **DC-4** (low): None needed.
- **TH-2** (low): No board change. Note in the bring-up notes: on battery with the transmitter on, use a fan on the bench. Lower converter loss (TH-5) helps directly.
- **TR-4** (low): Measure the load-step response at bring-up (LED strip on and off). 22 uF capacitors in 0805 would roughly double the effective capacitance.
- **TR-5** (low): Keep the TVS. State in the user notes that the board is to be powered together with the ESC (its capacitor on the same pads), or add a damping capacitor (electrolytic or polymer, 35 V) at the battery pads.
- **PDN-2** (low): Check the bead's impedance curve; if the peak is real, add a 1 to 2 ohm resistor in series with one of the 1 uF capacitors or use a resistor instead of the bead.
- **PDN-3** (low): Read the DC-bias curve of the fitted 2.2 uF part at 1.2 V; give C108 its own ground via.
- **PDN-4** (low): None needed for these.
- **BK-3** (low): No change needed for Rev B. If the converter block is re-placed anyway, keep the ADC traces and the crystal out from under it. Bring-up: look at the ADC noise with the converters loaded.
- **BK-4** (low): None for the keep-out.
- **SI-2** (low): A 33 ohm resistor at the output of U503. Check in the STM32H743 pin table that PB14 is a 5 V tolerant (FT) input.
- **SI-3** (low): Firmware: speed 00 for motors, UART, LED strip, buzzer and CAN; speed 01 for SPI2 and SPI3; speed 01 or 10 for the IMU buses. Board: footprints for 47 to 100 ohm series resistors on the eight motor outputs.
- **SI-4** (low): None needed. A ground plane next to In4 (SI-1) would halve the largest values.
- **SI-5** (low): Add a ground via beside each layer change of the SPI clocks, video and USB where the routing leaves room.
- **SI-6** (low): Y101: 15 or 16 pF load capacitors would centre the load on 12 pF if the stray really is 6 pF; decide after measuring the frequency. Y501: measure the 27 MHz clock on CLKOUT before changing anything.
- **SI-7** (low): None needed for full-speed USB and composite video. A high-speed USB or digital video revision would need controlled impedance.
- **RA-1** (low): State 1.5 A as the limit through J605 and direct higher loads to the solder pads, or give the 10 V output a third contact pair or a larger connector.
- **RA-4** (low): A gate divider on Q302 (with TR-1), a TVS with 28 to 30 V stand-off if 4.35 V cells are to be supported, a note on the EXT_5V and USB voltage limits.
- **RA-5** (low): Decide the intent: for sensing or powering from the harness the diode must point the other way (and 10 k removed for power). Otherwise remove D601 and R603. Bring-up: power the board through the BAT+ and GND pads.
- **MF-3** (low): Keep the .kicad_dru with the board files. Put the real rules into the project's board setup so the file checks itself.
- **MF-4** (low): In JLCPCB's placement preview, check pin 1 of the 21 packages listed in results/step9_summary.md and the position of J401 before paying.
- **MF-5** (low): At least BAT+, GND, 5V, 10V and the board name and revision in 1.0 mm text where there is room; keep the pad card with every board.
- **FW-2** (low): Correct the pin assignment document, or fit the NAND part if 1 Gbit of log space was the intent (different driver, same footprint family to be checked).
- **FW-3** (low): Record the forward direction and the IMU alignment in the project notes. Build and test the drafts before relying on them.

## Where the detail is

Per-step summaries with tables: `analysis/results/step2_summary.md` to `step10_summary.md` (step 3 is superseded by `analysis/THERMAL_CHECK.md`).
The Rev B changes grouped and ordered, with parts, stock and room on the board: `analysis/REV_B_CHANGES.md`. Raw results: `analysis/results/*.json`.
Figures: `analysis/figures/`. Tools and tests: `analysis/tools/README.md`. Things that went wrong during the analysis: `analysis/FAILURE_LOG.md`.
