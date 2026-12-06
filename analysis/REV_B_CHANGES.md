# H743_FC Rev B change list

Date 2026-11-28. Basis: the Rev A board as analysed, read-only. **Nothing in the design was changed and no board has been built: every
result here is calculated, not measured.** Sources are named as in the analysis: BOARD (board, schematic or fab files), DATASHEET (local PDF
in `analysis/reference/datasheets/`, page given), WEB (search result or shop API, not a downloaded datasheet), NOTES (project notes), ASSUMED
(a stated guess). Stock figures are LCSC shop / JLCPCB assembly library, read on 2026-11-28 between 20:15 and 21:15 local time; they change daily.

## 1. Summary

- 21 changes: **5 MUST, 10 SHOULD, 6 NICE**. They are numbered in the order of work, least disruptive first (section 6).
- The five MUST changes move no part: BOM lines (RB-01 to RB-03), four vias in the BAT+ pad (RB-06) and two new parts in a free pocket (RB-09).
- The board is full. Free courtyard area is 298 mm2 on the top and 155 mm2 on the bottom, in fragments: 7 and 1 free 0805 places, and no place for a
  4 x 4 mm inductor on either side. That is why the inductor changes are made in the present footprints, and why the larger inductors (RB-21) are last.
- Findings after the verification: 43 (6 high, 14 medium, 23 low). New: BK-5. Raised: TR-3 to high. Lowered: BK-3 to low.
- Top five: RB-02 (10 V inductor), RB-01 (parts that cannot be bought), RB-06 (battery vias), RB-09 (USB damper), RB-03 (5 V inductor).

## 2. Verification of the high and medium findings (task B1)

| finding | verdict | evidence |
|---|---|---|
| BK-1 | confirmed | DATASHEET LMR60430-Q1 SNAS875E: table 8-2, page 22: 1.5 uH for 5 V, 3 A, 2 MHz. Equation 8, page 22: 1.67 to 3.34 uH. Equation 9, page 23: minimum 0.85 uH, TI asks for twice that. Fitted 1.0 uH = 1.18 x the minimum (0.94 x at -20 %); peak 4.0 A at 3 A against a 4.2 A minimum limit (page 6) |
| BK-5 | new, high | Same equations for 10.09 V: minimum 1.72 uH, recommended 3.43 uH; the table has no 10 V row. Fitted L302 1.5 uH = 0.87 x the minimum (0.70 x at -20 %). Stable on 6S, poorly damped on 4S, half-frequency oscillation below 11.4 to 13.1 V input (the voltages rest on an ASSUMED reading of equation 9) |
| RA-3 | confirmed as a guideline, not a violation | DATASHEET pages 22 to 23: 'ideally' the saturation current is at least the current limit (4.2 / 5.4 / 7.5 A); 'in any case' not below the peak at full load. L301 6.3 A against 4.0 A, L302 4.4 A against 3.0 A |
| DC-1 | confirmed | WEB JLCPCB: hole plating 18 um average, up to 25 um for filled vias. IPC-2221 formula as via calculators use it, reproduced by hand: 1.12 A (1.46 A) per 0.2 mm via for a 10 K rise; barrel 2.46 mohm. The BAT+ via carries 0.8 / 2.1 / 3.9 A (typical / worst realistic on 4S / design maximum on 3S). Needed: 3 to 6 vias. IPC-2152 was not available |
| DC-2 | confirmed; fix harder than first written | 10V_RAW via: 1.0 / 1.5 / 2.0 A, needs 2 to 3. No second via fits within 2 mm of the switch source: U502's pads lie above it (BOARD) |
| DC-3 | confirmed | BOARD: 7.3 mm in a straight line, 98 mm inside the In3 region; about 41 mohm round the ring (hand) |
| TR-1 | inputs confirmed; first fix value rejected | BOARD: gate net has only Q302, R311 1 k, R312 100 k. DATASHEET AO3401A: Ciss 645 pF, Vgs +-12 V, 27 A pulsed. 10 k with 100 nF still lets 5.8 to 7.9 A through |
| TR-2 | inputs confirmed | DATASHEET TPS2116 pages 10 to 12: MODE and PR1 at GND pass the higher input; switch-over 8 us typical; inputs 6 V absolute maximum. BOARD: 5V_SYS has 10 uF nominal |
| TR-3 | confirmed and raised to high | U401 (USBLC6-2P6) is on the connector side of the fuse and starts to clamp at 6 V minimum (WEB ST DS4260): it does not cover the mux. All 18 corners run: 5.0 V at best, 6.8 V in the middle, 9.0 V at worst; 12 of 18 above the 6 V absolute maximum |
| FW-1 (PE7, PB1) | confirmed, external only | BOARD: PE7 goes only to J607 pin 6, PB1 only to J601 pin 6 and TP655; no 5 V device on the board connects to them. DATASHEET: TT pins, 4.0 V absolute |
| MF-2 (72 against 49) | explained | 49 vias have their centre inside a pad of their own net; 23 more only cut a pad edge with the hole by 0.01 to 0.10 mm. 49 + 23 = 72 |
| MF-1 | confirmed, stock re-read | Zero in both places: STM32H743VIT6, LMR604305SRAKRQ1, DPS310, SPM3020T-1R0M-LR. ICM-42688-P is back in stock (2876) |
| BK-2 | confirmed | BOARD: the 100 nF of converter 1 has no usable ground return on its own layer (3.55 mm through 0.05 mm slivers); the return goes through two vias 3.2 mm apart. Converter 2 is fine (0.91 mm, at least 0.47 mm wide) |
| BK-3 | geometry confirmed with one correction; lowered to low | CURR_ADC runs 4.05 mm under the inductor L301, not under the IC. Both ground planes are 93 to 99 % whole there; a plane passes about 15 % of a 2 MHz field (thin-sheet formula); both ADC inputs have a 1.6 kHz RC filter |
| PDN-1 | confirmed for pin 11; pin 75 reworded | BOARD: pin 11's vias reach only In3; C101 under it has its own vias 4.2 mm away. Pin 75 shares its via with C104 |
| RA-2 | confirmed with new temperatures | Board on USB 49 C by the corrected model (was 58 C): margin to the hold current 34 % at 25 C ambient, 23 % at 40 C, none with the low cooling value at 40 C |
| SI-1 | confirmed | BOARD: 266.8 mm of signal on In4 on 20 nets; 170.5 mm under a power region, 44.8 mm under no copper at all |
| TH-1, TH-3, TH-4, TH-5 | corrected in task A | See `THERMAL_CHECK.md`: TH-1 high to medium, TH-2 medium to low, TH-5 new |

High findings now: DC-1, DC-2, BK-1, BK-5, TR-3, MF-1. The full list is in `FINDINGS.md`.

## 3. The changes

| id | group | findings | what changes | part: LCSC number (stock LCSC / JLCPCB) | board block and area | expected improvement | cost | risk |
|---|---|---|---|---|---|---|---|---|
| RB-01 | MUST | MF-1 | Sourcing. MCU: keep STM32H743VIT6, buy or consign it. Converters: 'B' variant of the same part, RT resistors R301 and R305 from 16.5 k to 15 k. Barometer: DPS368. | LMR604305SBRAKRQ1 C54148116 (LCSC 20 / JLCPCB 20); 15 k C25756 (LCSC 908700 / JLCPCB 1809528); DPS368XTSA1 C3232508 (LCSC 3988 / JLCPCB 3988); MCU C114409: 0 / 0 | none (same footprints) | the board can be assembled; converter at 2.0 MHz as before (1.87 MHz if 16.5 k stays) | converter 3.83 USD each (the fitted variant is listed at 19.59), barometer 4.14 (DPS310 7.02); BOM edit | only 20 converters in stock: prototypes only. MCU supply is the schedule risk |
| RB-02 | MUST | BK-5, RA-3 | L302 from 1.5 uH to 3.3 uH, in the same footprint; widen its two pads from 1.8 to about 3.0 mm inside the present courtyard | FHD3020S-3R3MT C5381896 (LCSC 2620 / JLCPCB 2790) | converter 2, bottom side: pads of L302 only | 1.92 x the datasheet minimum instead of 0.87 x; ripple 0.92 A instead of 2.02 A; no half-frequency oscillation above 4.7 V input (today below 11.4 to 13.1 V) | 0.08 USD; BOM edit and one footprint edit | second-tier maker; its land pattern (3.2 mm wide) differs from the footprint; 0.05 to 0.22 W more loss in the part |
| RB-03 | MUST | BK-1, MF-1 | L301 from 1.0 uH (out of stock) to 1.5 uH, same footprint | SPM3020T-1R5M-LR C2046769 (LCSC 1085 / JLCPCB 1085), the part now used as L302 | none | datasheet table value; 1.76 x the minimum instead of 1.18 x; peak at 3 A 3.67 A instead of 4.0 A (limit 4.2 A minimum) | 0.27 USD (the 1.0 uH part is listed at 2.55); BOM edit | saturation current 4.4 A is only 1.2 x the peak (6.3 A today): keep 5 V at 2 A continuous until measured; 0.17 W more loss at 3 A |
| RB-04 | NICE | MF-1 | Second sources for the three low-stock small parts: R102 249 ohm, R103 226 ohm (use 220 ohm), U503 | 249 ohm C25096 (LCSC 37000 / JLCPCB 43885); 220 ohm C25091 (LCSC 642100 / JLCPCB 1400863); 74LVC1G17GV,125 C6076 (LCSC 3035 / JLCPCB 3035) | none | no assembly stop for a 0.002 USD part | BOM edit | 220 ohm instead of 226 ohm: LED 3 % brighter |
| RB-05 | SHOULD | TH-1, TH-3, RA-1, TR-5, FW-1 | Ratings in the documents: 5 V 2 A continuous; 10 V 1.5 A through J605; airflow needed above about 3 W of board loss; UART7 and motor 2 are 3.3 V only; power the board together with the ESC | none | documents and pad card | no thermal or connector limit is crossed by a user who follows the sheet | none | none |
| RB-06 | MUST | DC-1 | Four more vias inside the BAT+ pad TP9, filled and capped like the board's other vias in pads | copper only | BAT+ pad, 1.5 x 2.0 mm, all layers under it | 5 vias instead of 1: at the 3.9 A design maximum each carries 0.8 A (1.1 A counted with the 0.7 sharing factor) against a 1.12 A rating; no single point of failure in the supply | copper edit; no part moved | low: the four places are free on all 8 layers and inside the In3 battery region (BOARD) |
| RB-07 | SHOULD | PDN-1 | Bottom-layer link, 1.34 mm long and 0.4 mm wide, from C101 pad 1 to the via of MCU pin 11 | copper only | under the MCU, bottom side, 1.3 mm | pin 11 gets its capacitor through one via instead of through 9 mm of copper (loop 4.5 nH today) | copper edit | low: the way is free of other copper (BOARD) |
| RB-08 | SHOULD | DC-3, BK-2 | Three more vias in the LED-strip pad TP642; one more ground via in the PGND pad of U301 at (142.7, 113.2) | copper only | TP642 on the east edge; converter 1 | LED-strip via current 1.30 A shared by 4; hot-loop return of converter 1 shortened from 3.2 to 2.6 mm (small) | copper edit | low |
| RB-09 | MUST | TR-3 | Damper on VBUS behind the fuse: 22 uF in series with 1 ohm, VBUS to ground, next to C324 | 22 uF 25 V 0805 C45783 (LCSC 296760 / JLCPCB 4307085); 1 ohm 0402 C25086 (LCSC 105100 / JLCPCB 215425) (or 0603 C22936 (LCSC 0 / JLCPCB 339251)) | top side, east edge beside C324: 8.8 mm2 of courtyard in a free pocket; at most 2.0 mm of VBUS track re-laid | hot-plug peak at the mux input: worst corner 5.05 V instead of 9.04 V (absolute maximum 6 V); 5.56 V from a 5.5 V source | 0.09 USD; two parts placed, no part moved | adds 8 to 14 uF effective to VBUS, about USB's 10 uF inrush limit; the resistor takes about 0.2 mJ per plug (pulse rating not checked: prefer 0603) |
| RB-10 | SHOULD | RA-2 | USB fuse F401 from 0.5 A to 0.75 A hold, same footprint. Only together with RB-09 | 0603L075SLYR C207016 (LCSC 5735 / JLCPCB 5739); second source BSMD0603-075-6V C914092 (LCSC 62360 / JLCPCB 62368) | none | margin to the hold current at the typical load 54 % instead of 34 % (25 C ambient), 41 % instead of 23 % at 40 C ambient | 0.17 USD; BOM edit | its low resistance removes damping: hot-plug peak 5.40 V with RB-09 (5.94 V from 5.5 V), 9.35 V without it |
| RB-11 | SHOULD | TR-2 | One 22 uF capacitor on 5V_SYS | 22 uF 25 V 0805 C45783 (LCSC 296760 / JLCPCB 4307085) | top side, east edge at about (162.1, 104.7): 6.9 mm2; one signal via (M5) and one 5V_BEC via move about 1 mm | dip at a mux switch-over 0.14 V instead of 0.60 V at the typical load, 0.30 V instead of 1.31 V at 0.52 A | 0.09 USD; one part placed, two vias moved | low; the place is 4.7 mm from U304, which is close enough for a gap of 8 to 20 us |
| RB-12 | SHOULD | PDN-1 | One 1 uF capacitor on 3V3_MCU beside MCU pin 75 | 1 uF 25 V 0402 C52923 (LCSC 2080800 / JLCPCB 10793510), already on the BOM | top side, north-west corner of the MCU, 1.7 mm from pin 75: 1.8 mm2 | fills the gap between 4.7 uF and 100 nF (anti-resonance at 2.5 to 3.5 MHz) | under 0.01 USD; one part placed | low |
| RB-13 | SHOULD | TR-1, DC-2, RA-4 | Transmitter switch: R311 from 1 k to 47 k and 1 uF from gate to source (across R312). In the same step turn or shift Q302 about 3 mm east so that its source reaches two more vias | 47 k C25792 (LCSC 2546300 / JLCPCB 4683159); 1 uF 25 V 0402 C52923 (LCSC 2080800 / JLCPCB 10793510) | bottom side, transmitter switch block, about 6 x 4 mm: Q302, R312, C319 and the new capacitor re-arranged | current through the FET at switch-on 0.65 to 2.4 A instead of 40 to 51 A; the 10 V rail stays above 10.0 V instead of falling to 2.2 to 3.8 V; source vias 1 to 3 | under 0.01 USD; local placement and routing | the capacitor alone fits without moving anything (free place 1.5 mm west of R312); the via work does not: no second via fits within 2 mm of the source today. Above about 220 uF of transmitter capacitance the FET's safe area is used up: slow it further |
| RB-14 | SHOULD | DC-2 | 10 V path at J605: two or three more vias in the bottom copper of pins 1 and 2 and a wider In2 link; one more via at the In2-In3 change and at the switch drain where zone edits allow | copper only | west edge at J605, bottom and In2: the 5.2 mm link and 6.4 mm2 of bottom copper | every via of the 10 V path under its 1.12 A rating at 2 A | local routing on In2 | medium: 4 places are free on all layers, but the In2 link has to reach them between other tracks |
| RB-15 | SHOULD | DC-3 | Direct link from the L301 output vias to U303 pin 3, 8 to 10 mm long and 0.5 to 1.0 mm wide, on In2 or In5 | copper only | south centre, between converter 1 and U303 | tap resistance about 8 mohm instead of about 41 mohm (hand value): drop to the board's own 5 V tap at 3 A falls from 116 to 179 mV to roughly a fifth | local routing; two or three signal tracks nudged | medium: no layer has a free straight corridor; at the typical load the drop is only 42 mV, so it can be left |
| RB-16 | SHOULD | SI-1 | Move SPI3_SCK (15 mm) and SPI2_MISO (30 mm) from In4 to In2 or In5 | routing only | MCU east side to flash and OSD, inner layers | the clock and the longest data line get a ground plane next to them (48 ohm instead of 68 to 80 ohm) | 45 mm re-routed | medium: In2 and In5 were close to full when the board was routed (NOTES) |
| RB-17 | NICE | MF-5, FW-1 | Silkscreen text of 1.0 mm: BAT+, GND, 5V, 10V, 'UART7 3.3 V', board name and revision | none | silkscreen | fewer wiring mistakes | drawing edit | none |
| RB-18 | NICE | MF-3, FW-2, MF-2, NOTES | House-keeping: enter the 8-layer stack-up in the board file (it still lists 6 layers), put the real rules into the board setup, correct the flash type in the documents, move the 23 edge vias only where routing is opened anyway | none | board setup and documents | the files check themselves | edits without copper change | none |
| RB-19 | NICE | RA-5 | Decide what pin 1 of the ESC connector is for: turn D601 round (sense or supply) or remove D601 and R603 | none or minus two parts | ESC connector J601 | the pin does what the documents say | value or footprint edit | decision open |
| RB-20 | NICE | SI-2 | 33 ohm in series at the output of U503 | 0402 resistor, value to be added to the BOM | top side near U503: the nearest free 0402 place has 3 vias under it; a clean one is 4.8 mm away | overshoot at the MCU pin from about 1.0 V to a few hundred mV (not re-run) | one part placed | low |
| RB-21 | NICE | TH-5, BK-2, BK-3, RA-3 | Re-place both converter blocks: 3.3 uH 4.4 x 4.1 mm inductors, 5 V converter at 1 MHz (R301 34 k, or 33.2 k with the 'B' variant), a 100 nF 50 V 0402 straight across pins 1 and 2 of each converter, ADC traces and crystal out from under the converters | SPM4020T-3R3M-LR C494329 (LCSC 1800 / JLCPCB 1822); 34 k C48939 (LCSC 29700 / JLCPCB 29748); 33.2 k C122548 (LCSC 552900 / JLCPCB 596753); 100 nF 50 V C307331 (LCSC 961800 / JLCPCB 20574304) | bottom side, south-west quadrant: 18 parts in two windows of 56 and 76 mm2, plus C106 and C115; +9.9 mm2 of courtyard per inductor | 5 V converter junction 82 C instead of 93 C (typical, still air), 90 instead of 107 C (worst realistic, airflow); board loss 2.89 W instead of 3.07 W; saturation current 5.0 A on both inductors | 0.30 USD per inductor; block re-layout | high: neither side has a free 4 x 4 mm place; the larger inductor clashes with 6 (L301) and 8 (L302) neighbours, one of them the fixed connector J605 |

Cost: part prices are JLCPCB's one-piece prices of 2026-11-28. JLCPCB adds a loading fee for each part type that is not a 'basic' part (not re-checked here);
new part types that are not basic: FHD3020S-3R3MT, the 1 ohm 0402, 0603L075SLYR. The layout effort is described, not timed.

![Room check](figures/revb_room.png)

*Room check on the Rev A board. Left: a 4.4 x 4.1 mm inductor at the present centres overlaps its neighbours (RB-21). Middle: the four free via places in the BAT+ pad (RB-06). Right: the two free 0805 places on the east edge (RB-09, RB-11).*

## 4. Details and re-run results

### 4.1 Converter inductors (RB-02, RB-03, RB-21)

DATASHEET rules: equation 9 (page 23) Lmin = 0.34 x VOUT / fsw, with 'at least twice' recommended; equation 8 (page 22) for 20 to 40 % ripple; saturation current
'ideally' above the current limit (4.2 / 5.4 / 7.5 A). Inductor data: WEB (TDK catalogue, cjiang datasheet). The rows come from `tools/a13_revb_checks.py`.

| rail | part, LCSC (stock) | body | value | L / Lmin (at -20 %) | ripple at 25.2 V | peak at rated load | saturation (x peak) | half-frequency oscillation below (input, at -20 %) | winding loss at rated load |
|---|---|---|---|---|---|---|---|---|---|
| 10 V | SPM3020T-1R5M-LR, C2046769 (LCSC 1085 / JLCPCB 1085) | 3.2 x 3.0 mm | 1.5 uH at 2 MHz | 0.87 (0.70) | 2.02 A | 3.01 A | 4.4 A (1.46 x) | 13.1 V | 0.24 W |
| 10 V | FHD3020S-3R3MT, C5381896 (LCSC 2620 / JLCPCB 2790) | 3.0 x 3.0 mm | 3.3 uH at 2 MHz | 1.92 (1.54) | 0.92 A | 2.46 A | 5.5 A (2.24 x) | none while regulating | 0.47 W |
| 10 V | SPM3015T-3R3M-LR, C2045178 (LCSC 1665 / JLCPCB 1665) | 3.2 x 3.0 mm | 3.3 uH at 2 MHz | 1.92 (1.54) | 0.92 A | 2.46 A | 2.7 A (1.10 x) | none while regulating | 0.62 W |
| 10 V | SPM3020T-2R2M-LR, C2052600 (LCSC 1 / JLCPCB 1) | 3.2 x 3.0 mm | 2.2 uH at 2 MHz | 1.28 (1.03) | 1.37 A | 2.69 A | 3.9 A (1.45 x) | none while regulating | 0.37 W |
| 10 V | SPM4020T-3R3M-LR, C494329 (LCSC 1800 / JLCPCB 1822) | 4.4 x 4.1 mm | 3.3 uH at 2 MHz | 1.92 (1.54) | 0.92 A | 2.46 A | 5.0 A (2.03 x) | none while regulating | 0.32 W |
| 5 V | SPM3020T-1R0M-LR, C5331024 (LCSC 0 / JLCPCB 0) | 3.2 x 3.0 mm | 1.0 uH at 2 MHz | 1.18 (0.94) | 2.00 A | 4.00 A | 6.3 A (1.57 x) | 5.3 V | 0.40 W |
| 5 V | SPM3020T-1R5M-LR, C2046769 (LCSC 1085 / JLCPCB 1085) | 3.2 x 3.0 mm | 1.5 uH at 2 MHz | 1.76 (1.41) | 1.34 A | 3.67 A | 4.4 A (1.20 x) | none while regulating | 0.54 W |
| 5 V | FHD3020S-1R0MT, C5381895 (LCSC 2370 / JLCPCB 2371) | 3.0 x 3.0 mm | 1.0 uH at 2 MHz | 1.18 (0.94) | 2.00 A | 4.00 A | 10.0 A (2.50 x) | 5.3 V | 0.39 W |
| 5 V | SPM4020T-2R2M-LR, C415355 (LCSC 746 / JLCPCB 746) | 4.4 x 4.1 mm | 2.2 uH at 2 MHz | 2.59 (2.07) | 0.91 A | 3.46 A | 5.3 A (1.53 x) | none while regulating | 0.60 W |
| 5 V | SPM4020T-3R3M-LR, C494329 (LCSC 1800 / JLCPCB 1822) | 4.4 x 4.1 mm | 3.3 uH at 1 MHz | 1.94 (1.55) | 1.21 A | 3.61 A | 5.0 A (1.39 x) | none while regulating | 0.73 W |

- RB-02: with 3.3 uH the 10 V converter is well damped (Q 0.68) from a full 3S pack to 6S. Below about 10.6 V input it is in drop-out and the transmitter
  simply gets the battery voltage. The cjiang part is the only 3.3 uH part of that size in stock with enough saturation current; its recommended land is
  3.2 mm wide against 1.8 mm on the board (WEB), so the two pads should be widened inside the courtyard, which is free. The TDK SPM3015T part has a
  saturation current of 2.7 A, only 1.1 x the peak at 2 A: usable if the 10 V rail is rated 1.5 A. SPM3020T-2R2M-LR would do electrically (1.28 x) but has 1 piece in stock.
- RB-03: 1.5 uH is the datasheet's table value. The same-size part saturates at 4.4 A, 1.2 x the peak at 3 A, which is less margin than the 6.3 A of today: one more
  reason to publish 5 V at 2 A continuous (RB-05) until the converter has been measured.
- RB-21 is the full answer (5.0 A saturation on both, lower loss at 1 MHz) but does not fit: see section 4.6.

### 4.2 Temperatures with the converter changes (thermal model of task A)

Same model, boundary ('installed, wired', typical cooling level) and load cases as `THERMAL_CHECK.md`; only the watts of U301, L301, U302 and L302 change.
1 MHz loss: straight line in frequency between the datasheet's 2 MHz and 400 kHz efficiency plots (switching loss is energy per cycle times frequency; the same
conduction loss on both of TI's boards is ASSUMED). Factor on the converter IC loss at 1 MHz: 0.67 to 0.71.

| load case | cooling | variant | board loss | MCU | 3.3 V regulator | 5 V converter | 10 V converter | L301 | L302 | sensors |
|---|---|---|---|---|---|---|---|---|---|---|
| typical FPV | still air | as built | 3.07 W | 86 | 86 | 93 | 97 | 72 | 71 | 66 |
| typical FPV | still air | RB-02 + RB-03 (values only) | 3.13 W | 86 | 87 | 94 | 98 | 73 | 74 | 66 |
| typical FPV | still air | RB-21 (4 x 4 mm, 5 V at 1 MHz) | 2.88 W | 83 | 84 | 82 | 94 | 69 | 69 | 64 |
| typical FPV | airflow | as built | 3.07 W | 62 | 63 | 70 | 74 | 49 | 48 | 42 |
| typical FPV | airflow | RB-02 + RB-03 (values only) | 3.13 W | 63 | 64 | 70 | 74 | 50 | 51 | 43 |
| typical FPV | airflow | RB-21 (4 x 4 mm, 5 V at 1 MHz) | 2.88 W | 62 | 63 | 60 | 72 | 48 | 48 | 42 |
| worst realistic | airflow | as built | 4.99 W | 85 | 82 | 107 | 97 | 70 | 63 | 53 |
| worst realistic | airflow | RB-02 + RB-03 (values only) | 5.18 W | 86 | 83 | 109 | 99 | 75 | 69 | 54 |
| worst realistic | airflow | RB-21 (4 x 4 mm, 5 V at 1 MHz) | 4.75 W | 84 | 81 | 90 | 95 | 74 | 63 | 52 |
| design maximum | airflow | as built | 7.17 W | 118 | 113 | 136 | 117 | 93 | 79 | 66 |
| design maximum | airflow | RB-02 + RB-03 (values only) | 7.57 W | 120 | 114 | 139 | 120 | 103 | 91 | 68 |
| design maximum | airflow | RB-21 (4 x 4 mm, 5 V at 1 MHz) | 7.11 W | 118 | 113 | 118 | 116 | 106 | 81 | 65 |

Temperatures in C at 25 C ambient, junction or part. The values-only change costs 1 to 3 K at the semiconductors; the two inductors themselves run 1 to 3 K
hotter at the typical load and 10 to 12 K hotter at the design maximum (103 and 91 C; WEB: rated to 125 C including self-heating). The 1 MHz option takes
11 to 18 K off the 5 V converter and about 0.2 W off the board. The corrected model is still 5 to 15 K hot against the one published reading
(`THERMAL_CHECK.md`), so read these numbers as differences.

### 4.3 USB hot plug (RB-09, RB-10)

Series RLC step, every combination of cable (0.1 to 0.5 ohm, 0.3 to 1.5 uH, ASSUMED), fuse resistance (WEB: 0.10 to 0.68 ohm for the fitted part, 0.020 to
0.165 ohm for 0603L075SL) and capacitance under bias. 216 ngspice runs; without a damper the hand formula agrees within 0.03 V.

| configuration | corners | worst peak at the mux, 5.0 V source | worst, 5.5 V source | middle corner | corners above 6 V | above 6 V from 5.5 V |
|---|---|---|---|---|---|---|
| as built | 18 | 9.04 V | 9.94 V | 6.80 V | 12 | 15 |
| 0.75 A fuse alone | 18 | 9.35 V | 10.29 V | 7.89 V | 14 | 17 |
| RB-09: 22 uF 0805 + 1 ohm | 36 | 5.05 V | 5.56 V | 5.00 V | 0 | 0 |
| RB-09 + RB-10 | 36 | 5.40 V | 5.94 V | 5.00 V | 0 | 0 |
| 22 uF 0603 + 1 ohm, fitted fuse | 36 | 5.57 V | 6.13 V | 5.00 V | 0 | 1 |
| 22 uF 0603 + 1 ohm, 0.75 A fuse | 36 | 5.92 V | 6.51 V | 5.00 V | 0 | 4 |
| 22 uF 0805 + 1.5 ohm, 0.75 A fuse | 36 | 5.82 V | 6.40 V | 5.00 V | 0 | 4 |

The mux inputs are rated 6 V absolute maximum, 5.5 V recommended (DATASHEET TPS2116). The damper needs the 0805 capacitor: 7.9 to 13.7 uF remain under bias
(generic bias model, pessimistic), against 4.3 to 7.9 uF for a 22 uF 0603. The larger fuse without the damper makes the ringing worse.

### 4.4 Transmitter switch (RB-13)

| gate-source capacitance in effect (R311 47 k) | peak current through Q302 | lowest 10 V rail | transmitter on after | energy in Q302 |
|---|---|---|---|---|
| 1.00 uF | 0.65 to 2.41 A | 10.04 V | 7.4 to 11.4 ms | 5 to 23 mJ |
| 0.47 uF | 1.04 to 3.81 A | 10.01 V | 3.9 to 6.4 ms | 5 to 23 mJ |
| 0.30 uF | 1.37 to 4.74 A | 9.44 V | 2.6 to 4.5 ms | 5 to 22 mJ |

Transmitter input capacitor 100 and 470 uF, two FET models that bracket the part. As built the same model gives 40 to 51 A and a rail down to 2.2 to 3.8 V.
The energy is half C V^2 of the transmitter capacitor whatever the ramp (hand: 5 mJ for 100 uF, 23.5 mJ for 470 uF). The capacitor is the 25 V 0402 part
already on the BOM; the table shows the result if it keeps only 47 % or 30 % of its value under bias (ASSUMED band). Vgs stays 10 V against a 12 V limit (RA-4).

### 4.5 Vias in the supply paths (RB-06, RB-13, RB-14, RB-08)

One 0.4 / 0.2 mm via: 1.12 A for a 10 K rise at 18 um plating, 1.46 A at 25 um (IPC-2221 formula; conservative for a short barrel between planes).
Room for more, from `results/revb_room.json`: a place counts when a via there keeps 0.1 mm to all other copper and 0.25 mm hole to hole on all 8 layers.

| place | vias now | vias wanted | free places (BOARD) | change |
|---|---|---|---|---|
| BAT+ pad TP9 | 1 | 3 to 6 | 4 inside the pad, 6 within 0.8 mm | RB-06 |
| 10V_RAW at the switch source | 1 | 2 to 3 | none within 2 mm; 2 places 3.5 mm east | RB-13 |
| 10V_VTX at J605 pins 1-2 | 1 | 2 to 3 | 4 free on all layers inside the bottom copper (1 of them through another rail's In3 region); the In2 link must reach them | RB-14 |
| 10V_VTX, In2 to In3 | 2 | 2 to 3 | 10 places within 0.6 mm, none inside the present copper of both layers: zone edit | RB-14 |
| 10V_VTX at the switch drain | 2 | 2 to 3 | 1 place within 0.6 mm | RB-14 |
| 5V_BEC at the LED-strip pad TP642 | 1 | 2 | 3 inside the pad | RB-08 |
| 5V_BEC at U303 pin 3 | 1 | 1 (0.5 A) | 1 place within 0.6 mm | RB-15 |

At the switch source the search area is blocked to 92 % on the top layer (pads of U502), 61 % on In2 (SPI and USB tracks) and 74 % on In5 (video).
If Q302 is not moved, one via at 1.5 A is 1.0 to 1.3 x the conservative rating: publish 1.5 A for the 10 V rail (RB-05).

### 4.6 Room on the board

| side | free courtyard area | free 0402 places | free 0603 places | free 0805 places | free places for a 4 x 4 mm inductor |
|---|---|---|---|---|---|
| top | 298 mm2 | 68 | 19 | 7 | 0 |
| bottom | 155 mm2 | 34 | 5 | 1 | 0 |

Greedy count of non-overlapping courtyards (0402 1.9 x 1.0 mm, 0603 3.0 x 1.5 mm, 0805 3.45 x 2.0 mm, inductor 5.25 x 4.55 mm) in the area not covered by
another courtyard, a hole or a mounting keep-out; connector courtyards are taken as their bounding boxes, so the bottom figure is on the low side.
Tracks and vias under a free place are not counted here; the table in section 3 says what lies under each place that is used.

- A 4.4 x 4.1 mm inductor at the centre of L301 overlaps U301, C307, J605, C303, C106, C115; at L302 it overlaps C330, C331, C314, C313, C310, C312, U302, R305.
  The two converter windows hold 14.5 and 11.9 mm2 of free courtyard area, more than the 9.9 mm2 each inductor needs, but in fragments: the blocks have to be
  laid out again, with the copper pours and the vias under them (6 and 3 vias lie in the added ring alone).
- New 0805 parts: nothing fits on the bottom near the USB fuse or under U304. On the top side the east edge has two usable places, at (162.1, 108.1) with only
  the VBUS track under it (RB-09) and at (162.1, 104.7) with one signal via and one 5V_BEC via under it (RB-11).
- A 1 k resistor in UART7_RX (FW-1) has no place within 5 mm of J607 pin 6 on the bottom; the nearest top-side place has two foreign vias under it.

## 5. Stock and alternatives (task B3)

| part on the BOM | stock LCSC / JLCPCB | alternative 1 | alternative 2 | what changes |
|---|---|---|---|---|
| STM32H743VIT6 (U101) C114409 | 0 / 0. LCSC lists a volume offer: 5400 pieces, minimum 540, 7 days, until 2026-12-09 | STM32H743VIH6 C964146 (LCSC 1348 / JLCPCB 1633), TFBGA-100 | STM32H750VBT6 C404010 (LCSC 7094 / JLCPCB 7212) and STM32H743VGT6 C730183 (LCSC 14 / JLCPCB 265), both LQFP-100 and pin-compatible | VIH6: same chip and firmware targets, but a BGA: new footprint and MCU break-out, not a Rev B change. H750: 128 kB of internal flash, so a boot loader has to load the firmware from external flash; whether any existing target can do that from this board's SPI3 flash was not checked, and the targets for this pin-out assume the H743's 2 MB: not a drop-in. VGT6: 1 MB in two 512 kB banks with bank 2 at 0x08100000 (WEB, RM0433), so images linked for 2 MB in one piece do not fit without a custom linker script. Recommendation: keep the VIT6 and buy or consign it |
| LMR604305SRAKRQ1 (U301, U302) C49292359 | 0 / 0 | LMR604305SBRAKRQ1 C54148116 (LCSC 20 / JLCPCB 20) | other footprint, real stock: LMR51430YDDCR C5210749 (LCSC 6938 / JLCPCB 6966), SY8303AIC C97054 (LCSC 93863 / JLCPCB 95395) | 'B' variant: same package (DATASHEET table 4-2); RT 15 k for 2 MHz and 33.2 k for 1 MHz (table 8-2); UVLO hysteresis 1 V instead of 0.6 V. LMR51430: 4.5 to 36 V, 3 A, 1.1 MHz, SOT-23-6 (WEB TI); SY8303: 4.5 to 40 V, 3 A, 0.5 to 2.5 MHz, TSOT-23-8 (WEB Silergy): both need new footprints, feedback values for a 0.6 V reference and, at 1.1 MHz, inductors of 4.7 to 6.8 uH: a new converter design, not a substitution. The 4 A LMR604405SBRAKRQ1 C55204951 (LCSC 5 / JLCPCB 5) is the same package with higher current limits |
| DPS310 (U206) C130156 | 0 / 0 | DPS368XTSA1 C3232508 (LCSC 3988 / JLCPCB 3988) | none that fits | Same footprint, registers and product ID (WEB): drivers unchanged. SPL07-003 C3253727 (LCSC 24301 / JLCPCB 24302) does NOT fit: it is a 10-pin 2.0 x 2.0 mm part (WEB). SPL06-001 would fit but has no stock |
| SPM3020T-1R0M-LR (L301) C5331024 | 0 / 0 | SPM3020T-1R5M-LR C2046769 (LCSC 1085 / JLCPCB 1085) (RB-03) | FHD3020S-1R0MT C5381895 (LCSC 2370 / JLCPCB 2371) | 1.5 uH is the value the datasheet asks for. The cjiang 1.0 uH part would keep the present value (saturation 10 A, WEB) but leaves the finding BK-1 open |
| RC0402FR-07249RL (R102) C185439 | 0 / 10 | 0402WGF2490TCE C25096 (LCSC 37000 / JLCPCB 43885) |  | same value |
| RC0402FR-07226RL (R103) C82852 | 0 / 10 | 220 ohm 0402WGF2200TCE C25091 (LCSC 642100 / JLCPCB 1400863), basic part |  | LED resistor: 3 % more current |
| SN74LVC1G17DBVR (U503) C7836 | 0 / 163 | 74LVC1G17GV,125 (Nexperia) C6076 (LCSC 3035 / JLCPCB 3035) | SN74LVC1G17DBVR (TECH PUBLIC) C19829662 (LCSC 31610 / JLCPCB 31678) | Nexperia: same function and pin-out in SOT-753. TECH PUBLIC: not verified against TI's part |
| GRM188R61C226ME01D (11 x 22 uF) C5116073 | 0 / 3705 | CL10A226MO7JZNC C2762594 (LCSC 1000555 / JLCPCB 1103369) |  | same value, voltage and size; enough stock at JLCPCB today |

All 62 BOM lines with both stock figures are in `results/revb_stock.json`; every alternative looked up is in `results/revb_alternatives.json`.
The LCSC shop shows 0 for some plentiful parts that only have a volume offer, so the JLCPCB figure decides for assembly.

## 6. Order of work (task B4)

One pass through the design, least disruptive first. Stop after any step and the board is still consistent.

| step | changes | what is touched |
|---|---|---|
| 1. Part numbers and values | RB-01 (MUST), RB-02 (MUST), RB-03 (MUST), RB-04 (NICE) | three part numbers, two RT values; the two pads of L302 widened inside its courtyard |
| 2. Documents | RB-05 (SHOULD) | ratings and notes |
| 3. Copper only, no part moved | RB-06 (MUST), RB-07 (SHOULD), RB-08 (SHOULD) | 8 vias and one 1.3 mm link |
| 4. New parts in free places | RB-09 (MUST), RB-10 (SHOULD), RB-11 (SHOULD), RB-12 (SHOULD) | 4 parts on the top side; about 2 mm of track and two vias moved |
| 5. Local placement and routing | RB-13 (SHOULD), RB-14 (SHOULD), RB-15 (SHOULD), RB-16 (SHOULD) | transmitter switch block (4 parts), J605 corner, one 8 to 10 mm link, 45 mm of two SPI nets |
| 6. Drawings and house-keeping | RB-17 (NICE), RB-18 (NICE), RB-19 (NICE), RB-20 (NICE) | silkscreen, board setup, one decision, one optional resistor |
| 7. Only if the layout is opened for other reasons | RB-21 (NICE) | both converter blocks: 18 parts and the south-west quadrant of the bottom side |

- MUST: RB-01, RB-02, RB-03, RB-06, RB-09. The board may fail or cannot be assembled without them.
- SHOULD: RB-05, RB-07, RB-08, RB-10, RB-11, RB-12, RB-13, RB-14, RB-15, RB-16. Reliability or margin.
- NICE: RB-04, RB-17, RB-18, RB-19, RB-20, RB-21.
- After steps 1 to 4 (all MUST changes and six SHOULD changes) no existing part has moved. Step 5 re-places about four parts and re-routes about 60 mm of track.

## 7. Open points and what was not verified

- TR-3 was raised from medium to high and its damper made a MUST: in 12 of 18 corner combinations the calculated peak is above the mux's absolute maximum. It is a calculation with assumed cable values; a measurement on the first board with the real cables decides.
- DC-1 and DC-2 stay high as rated before. By heat conduction a single via does not overheat at these currents; the case for them is the conventional rating and the single point of failure.
- FHD3020S-3R3MT: data from the maker's datasheet through a search result (WEB), not from a downloaded file; land pattern and saturation curve should be read before ordering.
- The half-frequency oscillation voltages of the 10 V converter rest on an assumed reading of equation 9; that L302 is below the datasheet minimum does not.
- The 1 MHz loss of the 5 V converter is interpolated between two datasheet plots; the 10 V converter's loss is carried over from the 5 V plot (ASSUMED, +-25 %).
- Not verified: the size of the Betaflight, INAV and ArduPilot images against a 512 kB bank (the search gave 500 to 800 kB without a source for each); the hysteresis of the TPS2116 in highest-voltage mode; TECH PUBLIC's buffer against TI's; the pulse rating of the 1 ohm damper resistor; JLCPCB's loading fee.
- IPC-2152 was asked for as one option; only the IPC-2221 formula could be applied.
- The room check is a clearance count on the extracted board geometry, not a routed design. KiCad was not opened; nothing was placed or routed. The search for a way inside copper reads odd-angle ways up to 8 % long (`tests/test_revb.py`), so the 98 mm of DC-3 is an upper value.
- Open decisions for the design lead: (1) RB-02 with the cjiang part, the weaker TDK part, or the re-placement of RB-21; (2) RB-10, the larger fuse, since it thins the hot-plug margin to 5.94 V from a 5.5 V source; (3) RB-13, move Q302 or publish 1.5 A; (4) RB-19, the intent of the ESC connector's battery pin.

## 8. Files

- `analysis/REV_B_CHANGES.md`: this file, written by `tools/a20_revb_changes.py` from the result files.
- `analysis/results/revb_checks.json` (via in pad, inductors, vias, transients; `tools/a13_revb_checks.py`), `revb_verify.json`, `revb_room.json`, `revb_usb.json` (`tools/a14_revb_verify.py`), `revb_thermal.json` (`tools/a17_revb_thermal.py`), `revb_stock.json`, `revb_alternatives.json` (`tools/a16_stock_lookup.py`).
- `analysis/figures/revb_room.png`. Search results kept as text in `analysis/reference/revb/`. Hand checks: `analysis/tests/test_revb.py` (8 cases).
- `analysis/results/findings_raw.json`: the findings with the verification added (`tools/a19_findings_revb.py`); the state before is in `findings_raw_before_revb.json`.


## Note, 6 Dec 2026: DC-2 changed by hand after this report

After the Rev B reports were written, one extra via was added by hand on the 10 V transmitter path (net 10V_RAW) in `hardware/H743_FC.kicad_pcb`. The board file now has 470 vias; every figure in this report and in the PDFs uses 469. DC-2 above is therefore addressed but unverified: DRC, the current per via and `tools/fc_check.py` have not been re-run on the changed board, and no part was moved. To be inspected on the real board. The PDF reports in `docs/reports/` were not changed.
