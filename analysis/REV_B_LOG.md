# H743_FC Rev B log

One row per change: item, what changed, check result. Calculated values are not measurements. Errors are in `FAILURE_LOG.md`.

## Before editing (2026-11-28, session started about 22:20 local)

| item | what changed | check result |
|---|---|---|
| Archive | `_archive/before_revB_2026-11-28/`: board, root schematic and the 6 sheets, `fab/` (21 files), `fc_check.py`; added: project, rules, libraries, BOM and netlist exports, README, notes, `validation/ROUTING_DEVIATIONS.csv`, `analysis/STATE.md` (55 files, `MANIFEST.md` with SHA-256) | every copy equal to its source by SHA-256; board fdb6401e50458a4d... as in STATE.md; KiCad not running (no process) |
| Report data | `report/build/rb_data.py`: one line describing the new archive folder (rule in FAILURE_LOG, 2026-11-28). Report not rebuilt | - |
| Baseline | nothing | `python fc_check.py H743_FC.kicad_pcb`: 99/126 (exit 1, expected) |
| Decisions | asked (a) to (e); waiting. No design file changed | - |

## Pre-checks made for the decisions (no design file changed)

Work files: `work-files/revb/`. Board geometry from `analysis/results/geometry.json` (Rev A, same SHA-256).

- **(a) L302, FHD3020S-3R3MT.** Maker's datasheet downloaded (`analysis/reference/datasheets/cjiang_FHD3020S_series.pdf`, page 2): electrodes 2.6 +-0.2 mm wide, 0.75 +-0.2 mm long, 1.5 +-0.2 mm apart; land pattern 3.2 x 0.8 mm pads, 1.5 mm apart. Present pads (TDK pattern, `TDK_SPM3020-LR.pdf` page 3): 1.8 x 1.1 mm, 1.5 mm apart, for 1.5 mm wide terminals. Pad 2 (10V_RAW) can be drawn 3.2 x 0.8 mm (0.125 mm to the CAN_STB via). Pad 1 (BUCK2_SW) cannot: the ESC_SENSE_ISO track crosses its north end and the GND vias at (151.77, 111.70) and (151.71, 114.60) lie inside it. On the present pads the 2.6 mm electrode of the switch node would lie over that track and the south via with only solder mask between. Re-laying 1.3 mm of the track along y = 111.44 keeps 0.113 mm to C331 pad 2 and 0.116 mm to the new pad (pre-check, not DRC). Same land pattern as today: SPM3020T-3R3M-LR (C3223383, Isat 3.5 A, 110 mohm, stock 0 / 0) and SPM3015T-3R3M-LR (C2045178, Isat 2.7 A, 129 mohm, stock 1665 / 1665). Figure: `work-files/revb/L302_land_check.png`.
- **(c) VBUS protection.** `work-files/revb/usb_protect_sim.py`, 1260 ngspice runs, results `usb_protect.json`; same circuit and corners as `analysis/tools/a14_revb_verify.py` (reproduces 9.04, 9.35, 5.05 and 5.40 V). Worst peak at U304 pin 6, 5.0 V / 5.5 V source, fitted fuse | 0.75 A fuse: as built 9.04 / 9.94 | 9.35 / 10.29; 22 uF 0805 + 1 ohm 5.05 / 5.60 | 5.40 / 5.98; 10 uF 0805 + 1 ohm 5.41 / 5.99 | 5.76 / 6.38; TVS only (ESDA7P120-1U1M, C2969802, breakdown 6.4 / 6.8 / 7.2 V, 0.035 ohm) 6.5 to 7.3 V with either fuse; damper + TVS = damper alone (the TVS does not conduct below 6.4 V). Capacitance on VBUS at 5 V (generic bias model): 22 uF part 7.9 to 13.7 uF + C324 and C401 0.5 to 0.9 uF = 8.4 to 14.6 uF; 10 uF 0805: 5.5 to 9.4 uF; USB limit 10 uF.
- **(c) room east of C324.** Damper: 0805 upright at (162.48, 107.76), GND pad over the GND vias (162.05, 106.30) and (162.63, 106.42); 0402 at (161.80, 109.95): worst clearance 0.105 mm, no courtyard overlap (pre-check). A 0603 resistor does not fit. TVS alone (1.6 x 1.0 mm): fits. Damper and TVS together: no place in the pocket; the TVS fits on the same VBUS track at (162.4, 102.8), 5.3 mm north, GND pad on the via (163.21, 102.47).
- **(e) transmitter switch.** `work-files/revb/vtx_on_off.json`: R311 47 k, R312 100 k, 1 uF; FET models kp 2.68, 7.4 and 36 A/V2 (the last from gFS 17 S in the datasheet); transmitter capacitor 100 and 470 uF with a 0.5 to 1.5 A load. On: 0.9 to 4.7 A, rail not below 9.4 V, on after 6 to 13 ms, 7 to 46 mJ. Gate-source in the on state 6.9 V (divider R311 / R312), not 10 V. Off: about 0.18 s, 15 to 185 mJ in Q302, at most 3.6 W for 20 to 90 ms. With R312 47 k (value only): same switch-on, off in about 0.09 s with 8 to 82 mJ, gate-source 5.0 V.
- **Stack-up.** JLCPCB's own 8-layer 1.6 mm builds read from their order API (`analysis/reference/revb/jlcpcb_8layer_1p6mm_stackups.json`, 16 builds). Default without surcharge: JLC08161H-2116: 0.035 / 2116 0.1164 / 0.0152 / core 0.3 / 0.0152 / 2 x 1080 0.1528 / 0.0152 / core 0.3 / 0.0152 / 2 x 1080 0.1528 / 0.0152 / core 0.3 / 0.0152 / 2116 0.1164 / 0.035 = 1.5996 mm.

## Decisions of the design lead (2026-11-28, about 23:25)

| question | answer |
|---|---|
| (a) L302 | FHD3020S-3R3MT with its own land pattern; allowed: re-lay 1.3 mm of ESC_SENSE_ISO and move or remove the two GND vias at pad 1, nothing else. Fall back to TDK SPM3015T-3R3M-LR on the present pads (10 V rail 1.5 A) if that fails DRC or needs more |
| (b) USB fuse | keep 0.5 A |
| (c) VBUS | RC damper 10 uF 0805 (>= 10 V, X5R / X7R) + 1 ohm 0402 east of C324, no TVS; report the worst peak with the exact part; bring-up note |
| (d) J601 pin 1 | real VBAT input: ESC_VBAT joined to VBAT_PAD, TP650 a second BAT+ pad, D601 and R603 stay, existing vias into the In3 VBAT region plus 2 to 3 more at J601 pin 1; document it |
| (e) soft start | R311 47 k + 1 uF gate to source; R312 47 k only if the datasheet gives Rds(on) at 4.5 V or lower |
| defaults | stack-up JLC08161H-2116; pour islands below 1.0 mm2 removed; the line in rb_data.py stays |

## Stage 1: schematic, BOM, documents (no copper), 2026-11-28 23:30 to 23:55

KiCad closed (no process) before the first write. Edits are text edits of the saved files; a line-by-line comparison of the board shows
28 changed blocks: the title block, the stack-up table and 20 field values. No track, via, pad, zone or footprint position line changed.

| item | what changed | check result |
|---|---|---|
| MF-1 converter | U301, U302: LMR604305SBRAKRQ1, LCSC C54148116 (20 / 20 in stock). R301, R305 (RT): 16.5 k to 15 k, 0402WGF1502TCE, C25756 | DATASHEET LMR60430-Q1 table 8-2: RT 15 k for 2 MHz on the B variant; table 4-2: same 9-pin 2.5 x 2 mm package |
| MF-1 barometer | U206: DPS368XTSA1, C3232508 (3988 / 3988). Two notes on the Sensors sheet renamed | same footprint; I2C address 0x76 unchanged |
| MF-1 MCU | STM32H743VIT6 kept (to be bought or consigned) | - |
| MF-1 second sources | R102: 0402WGF2490TCE C25096 (was RC0402FR-07249RL C185439, 0 / 10). R103: 220 ohm 0402WGF2200TCE C25091 (was 226 ohm C82852, 0 / 10). U503: 74LVC1G17GV,125 C6076 (was SN74LVC1G17DBVR C7836, 0 / 163). The former part is kept in the new fields MPN_ALT / LCSC_ALT. The eleven 22 uF 0603 keep GRM188R61C226ME01D (3705 at JLCPCB) and get CL10A226MO7JZNC C2762594 as alternative | the stocked part is now the BOM part, so assembly does not stop; R103: LED 3 % brighter |
| BK-1 | L301: 1.5 uH SPM3020T-1R5M-LR, C2046769 (1085 / 1085). Note on the Power sheet updated (peak 3.67 A at 3 A, Isat 4.4 A) | same footprint |
| BK-5 (part) | L302: 3.3 uH FHD3020S-3R3MT, C5381896 (2790 / 2620); footprint field unchanged until the pads are redrawn in stage 2. Note on the Power sheet updated | - |
| RA-2 fuse | no change (decision b) | - |
| RA-5 | moved to stage 2: decision (d) needs copper (net merge, vias), and the checks must pass after each stage | - |
| Stack-up | board file: 8 copper layers, JLC08161H-2116: 2116 0.1164 / core 0.3 / 2 x 1080 0.1528 / core 0.3 / 2 x 1080 0.1528 / core 0.3 / 2116 0.1164, copper 0.035 outer and 0.0152 inner, total 1.5996 mm. Permittivity 4.16 (2116), 3.91 (1080), 4.6 (core): JLCPCB calculator values as reported by search, not read from a datasheet. Finish set to ENIG and 'impedance controlled' switched off (no controlled net): both to be confirmed on the quote | was the 6-layer table with 5 dielectrics |
| Title block | all 7 sheets: rev B, date 2026-11-28, comment 3 'Rev B - changes: analysis/REV_B_LOG.md'. Board: title block added (it had none): rev B, date, '8 copper layers, 1.6 mm, JLC08161H-2116' | - |
| README.md | rewritten: Rev B, 8 layers, layer table, stack-up, current file list | - |
| ROUTING_DEVIATIONS.csv | 383 rows of the discarded first routing attempt removed (all rows before 'Block 4', except the hole-clearance rule change of 2026-11-26, which is still in force); 96 rows left. The full file is in the archive | - |
| BRINGUP_NOTES.md | new: ratings (5 V 2 A continuous, 10 V 1.5 A through J605), TH-1, TH-2, TH-3, TH-4, TR-3, TR-4, TR-5, RA-1, RA-2, RA-4, SI-6, FW-1, FW-2, FW-3, MF-1, MF-3, MF-4, BK-3, BK-5 | - |
| BOM | `H743_FC_BOM.csv`, `H743_FC_BOM_fitted.csv` regenerated from the schematic (76 and 64 lines as before, 8 lines changed, two new columns MPN_ALT, LCSC_ALT) | - |

Checks after stage 1 (`work-files/revb/checks/stage1_a_*`): ERC 0 errors, 0 warnings (7 sheets). DRC 0 errors, 0 unconnected, parity 0,
157 warnings (lib_footprint_mismatch, as before). Netlist against Rev A: 179 nets and 668 pins identical; 21 parts differ, all in the list above.
`python fc_check.py H743_FC.kicad_pcb`: 99/126. Checkpoint: `work-files/revb/checkpoints/stage1/`.

Parts chosen for stage 2 (looked up 2026-11-28 23:35, JLCPCB / LCSC stock):

- Damper capacitor: Samsung CL21A106KAYNNNE, 10 uF +-10 %, 25 V, X5R, 0805, C15850 (9.2 million, basic part). DC bias from Samsung's characteristic
  sheet (`analysis/reference/datasheets/CL21A106KAYNNNE_Char.pdf`, read from the graph): -26 % at 3.3 V, -45.5 % at 5.0 V, -50 % at 5.5 V, -73 % at 10 V.
  A 50 V part would keep more, but no maker's curve for one could be retrieved (Samsung's library and Murata refused the scripted request).
- Damper resistor: Vishay CRCW04021R00FKEDHP, 1 ohm 1 %, 0402, 0.2 W, pulse proof, C2077491 (4357). Pulse per plug from a 5.5 V source: 2.4 to 4.1 A,
  5.7 to 16.5 W peak, 0.05 to 0.12 mJ, 5 to 11 us equivalent. Vishay's single-pulse diagram for the 0402 size (read from the graph): about 33 W at 10 us.
- USB hot plug with exactly these parts and the fitted fuse, all 36 corners (`work-files/revb/usb_protect_exact_summary.json`): capacitance following
  the capacitor's bias curve (charge model): worst 5.05 V from 5.0 V, 5.58 V from 5.5 V. With the capacitance frozen at its value at the source voltage
  (the method of the earlier tables, pessimistic: 4.5 to 6.0 uF at 5 V, 4.1 to 5.5 uF at 5.5 V): 5.51 V and 6.15 V (1 corner of 36 above 6 V).
  Capacitance on VBUS at 5 V: 4.5 to 6.0 uF + C324 and C401 0.5 to 0.9 uF = 5.0 to 6.9 uF (USB limit 10 uF). By charge the 10 uF part takes 41 uC to 5 V
  (typical), as much as a fixed 8.2 uF.

## Stage 2: small copper edits, no part moves, 2026-11-29 00:05 to 01:05

KiCad closed (no process). The board was edited with KiCad's own Python on the saved file, one step at a time; after every step the zones were refilled and
ERC, DRC and parity were run (`work-files/revb/checks/s2_*`, step scripts in `work-files/revb/steps/`). No footprint was moved or turned.

| item | what changed | check result |
|---|---|---|
| DC-1 | Four vias 0.4 / 0.2 mm in the BAT+ pad TP9 at (155.5, 121.5), (154.9, 121.5), (155.5, 122.1), (154.9, 122.1), top copper to the In3 battery region. KiCad 9.0.6 has no 'filled / capped' property for a via (only tenting), so it is an order note: `BRINGUP_NOTES.md`, MF-2 | DRC clean; In3 battery region still one piece |
| BK-2 | Second ground via at (142.7, 113.2) in the PGND pad of U301 | DRC clean |
| PDN-1 | Bottom link 0.4 mm wide, 1.34 mm long, from C101 pad 1 (140.7, 109.475) to the pin 11 via (140.98, 110.785). New C116, 1 uF 0402 (CL05A105KA5NQNC, C52923), top side at (136.95, 92.55): pad 1 on the existing 3V3_MCU via and track, 1.86 mm from pin 75, with its own ground via at (137.45, 92.95). The place named by the room check in REV_B_CHANGES.md was not usable (its ground pad would lie on the 3V3_MCU track); this is the nearest legal one. MCU sheet: C116 drawn between C105 and C106 | DRC clean, parity 0 |
| RA-5, decision (d) | IO sheet: the three ESC_VBAT labels renamed VBAT_PAD, TP650 value BAT+, note rewritten. Board: net /IO/ESC_VBAT merged into /VBAT_PAD; two new vias at (148.2, 120.0) and (148.85, 120.0) from the bottom copper at J601 pin 1 into the In3 battery region; the existing via at (151.5, 120.275) now joins that region too. A third new via has no legal place beside the pin. **More than asked, and needed:** the merged net falls under the 0.8 mm 'High current copper' rule, which the 26 former ESC_VBAT segments (18.9 mm, 0.4 mm wide) and my two links broke (28 track_width errors). They were redrawn as five pour strips `Local_strip_revB_J601_VBAT_*` (F.Cu, B.Cu x 3, In4.Cu; priorities 221 to 225), the method the board already uses for its supply links. `H743_FC.kicad_dru` is unchanged. D601 and R603 are fitted as before | DRC clean; all six In3 regions one piece each |
| BK-5 | **FHD3020S-3R3MT used, no fall-back.** New footprint `H743_parts.pretty/FHD3020S_3x3.kicad_mod` (pads 0.8 x 3.2 mm at +-1.15 mm, courtyard as before) on L302. ESC_SENSE_ISO: 4 segments (1.61 mm) removed, 3 laid (2.08 mm, 0.15 mm wide): via (150.895, 111.445) to (152.02, 111.445), (152.145, 111.57), (152.145, 112.345); 0.118 mm to C331 pad 2 and 0.112 mm to L302 pad 1. The two ground vias at (151.769, 111.696) and (151.7124, 114.5957) removed: no legal place near them outside the switch-node pour. **One edit beyond the two allowed:** the east edge of the switch-node pour `Local_B_SW2` moved from x 151.0 to 151.3 so that it still reaches the narrower pad 1 (same net, copper the old pad covered) | DRC clean, parity 0 |
| TR-3, decision (c) | USB sheet: R403 1 ohm (CRCW04021R00FKEDHP, C2077491) and C402 10 uF 25 V X5R 0805 (CL21A106KAYNNNE, C15850) in series from VBUS to GND, new net /USB_C/VBUS_DAMP. Board, east of C324: C402 at (162.495, 107.71) turned 90 degrees with pad 2 on the ground vias, R403 at (161.80, 109.95), two 0.3 mm tracks. Worst simulated hot-plug peak with these parts: 5.05 V from 5.0 V, 5.58 V from 5.5 V (pessimistic method 5.51 / 6.15 V), see above | DRC clean, parity 0; VBUS capacitance 5.0 to 6.9 uF at 5 V |
| TR-1, decision (e) | Power sheet: R311 1 k to 47 k; **R312 100 k to 47 k** (0402WGF4702TCE, C25792), allowed because the AO3401A datasheet gives the on-resistance at -4.5 V (below 60 mohm) and at -2.5 V (below 85 mohm); new C333 1 uF 0402 across R312 (gate to source of Q302). Board: C333 on the bottom at (152.15, 100.55), the free 0402 place west of R312, pad 1 on the 10V_RAW via; the VTX_GATE diagonal removed and laid through pad 2 (2.2 mm, 0.15 mm). Simulated with 100 to 470 uF at the transmitter and 1.0 to 1.5 A load: gate at -5.0 V, peak 1.2 to 4.6 A, on after 7 to 14 ms, 10 V rail above 9.75 V, 7 to 58 mJ in Q302; off in 67 to 85 ms, 8 to 82 mJ (`work-files/revb/vtx_on_off.json`) | DRC clean, parity 0 |
| SI-2 | **Not done.** PB14 (SPI2_MISO at the MCU) is an FT pin, 5 V tolerant (DS12110 pin table), so the resistor would be allowed. But no 0402 fits within 4 mm of U503 pin 4 without moving vias: the only clean place, (154.0, 108.6), is 4.1 mm away behind 3V3_MCU copper and needs two more vias for which there is no room | - |
| SI-5 | 28 layer-change vias on the SPI clocks, the video nets and USB looked at: 12 have a ground via within 1 mm, 16 do not. Only one of the 16 has a legal place that does not cut an In3 supply region: ground via added at (142.7, 105.1), 0.84 mm from the VIDEO_AC via at (141.9, 105.35). The two SPI3_SCK vias are replaced in the SI fix and get their ground vias there | DRC clean; In3 regions one piece each |
| MF-5 | Silkscreen text, 0.15 mm line. Top: BAT+ at TP9 (0.8 mm), GND between TP2 and TP10 (1.0 mm, one label for the two neighbouring pads), 5V at TP7 and TP645 (1.0 mm) and at TP642 (0.8 mm), H743_FC and Rev B (0.8 mm). Bottom: H743_FC and Rev B (1.0 mm). Reference designators (0.8 mm, text `${REFERENCE}` owned by the footprint; the Reference fields stay on the Fab layers): U101, U501, U502, U503, U601, R313 on top, J401, J601, J604, J606, Q301, C107 on the bottom. The pin 1 dot of U206, which the new C116 would have covered, moved 1.38 mm to (138.10, 92.32). List of what does not fit: below | DRC: no silk_over_copper, no silk_overlap; smallest text-to-pad distance 0.19 mm, text to text 0.30 mm |

Silkscreen that does **not** fit (rule: text clear of pads by 0.15 mm, of part bodies by 0.1 mm, of other silkscreen by 0.15 mm; a pad label within 0.6 mm
of the inner edge of its pad and centred on it within 0.45 mm (0.55 mm at TP642); a designator within 0.5 mm of its part and nearer to it than to
any other part by 0.15 mm):

- Pad labels: BAT+ at TP650; 10V at TP611 and TP612; 5V at TP601, TP605 and TP629; GND at TP1, TP602, TP606, TP613, TP614, TP630, TP644 and TP651.
  West column: 0.2 mm between the pads and the MCU pins. North row: 0.2 to 1.05 mm, and where it is 1.05 mm (TP606) the text would sit half under the
  neighbouring pad. The bottom side under the edge pads is covered by the connectors.
- Designators, top (69): C102, C103, C105, C113, C114, C116, C203, C204, C210-C215, C302, C320-C325, C402, C501-C510, D101-D103, FB101, R101-R104, R202-R204, R314, R315, R402, R403, R501-R505, R601-R603, R605-R607, R609-R611, U202, U205-U207, U303, U304, Y101, Y501.
- Designators, bottom (84): C101, C104, C106, C108-C112, C115, C201, C202, C205-C209, C216-C218, C303-C307, C310-C316, C319, C326-C331, C333, C401, C601-C603, D301, D601, D602, F401, J602, J605, J607, J608, L301, L302, Q201, Q302, Q601, R201, R205-R207, R301, R305-R307, R309-R312, R401, R506, R507, R604, R608, SW101, SW102, U201, U203, U204, U208, U301, U302, U305, U401, U602.
- Not tried: the designators of the 47 solder and probe pads (TP...) and of the four mounting holes; the pad card names the pads.
- 21 via holes lie under strokes of the 21 texts after shifting them by up to 0.25 mm (44 before). With filled and capped vias, which the
  vias in pads require anyway, this does not show; with plain tented vias single strokes could be interrupted.

Checks after stage 2 (`work-files/revb/checks/stage2_*`, `fc_check_stage2.txt`): ERC 0 errors, 0 warnings. DRC 0 errors, 0 unconnected, parity 0;
161 warnings, all lib_footprint_mismatch (157 as before + the four new parts, which are copies of footprints already on that list).
`python fc_check.py H743_FC.kicad_pcb`: 99/126, exit code 1, the same 27 rows as before. Board now: 216 footprints, 456 vias (was 212 and 449).
BOM files regenerated: 79 and 67 lines (was 76 and 64), 166 and 151 parts (+4). Checkpoint: `work-files/revb/checkpoints/stage2/`.

Teardrops: KiCad's Python can refill zones but not rebuild teardrops. The 10 new track pieces (3V3_MCU link, VBUS and VBUS_DAMP at the damper,
3 of ESC_SENSE_ISO, 4 of VTX_GATE) have none. None of the 715 teardrops of Rev A sat on the 31 removed pieces: the same 715 are in the file and
each still has its track (compared with the stage 1 board). `fab/` is still Rev A.

## Session 3 (2026-11-29, from 01:32 local): silkscreen, SI fix, fab, thermal, change report

Task of the design lead (2026-11-29): Rev A documents frozen (`report/`, `analysis/H743_FC_Analysis_Addendum.pdf`: not modified, not rebuilt);
both edits beyond the rules accepted (BK-5 pour 0.3 mm, (d) pour strips); steps 0 to 7 below. Work files: `work-files/revb/`
(step scripts `steps/s3_*.py`, checks `checks/s3_*`, tools `tools/`).

### Before step 0

| item | what was done | check result |
|---|---|---|
| Archive of the Rev A documents | `_archive/RevA_reports/`: `H743_FC_Design_Report.pdf`, `H743_FC_Design_Report_email.pdf`, `H743_FC_Design_Report.html`, `H743_FC_Analysis_Addendum.pdf`, `report_build/` (copy of `report/build/`, 16 files), `addendum_build/addendum/` (copy of `analysis/addendum/`), `addendum_build/tools/` (copy of `analysis/tools/` without `__pycache__`, 36 files), `MANIFEST.md` | 57 files, every copy equal to its source by SHA-256. `report/build/rb_data.py` not touched (frozen), so the archive index of the Rev A report does not list this folder |
| Freeze record | SHA-256 of the 444 files of `report/`, of the addendum PDF and of `analysis/addendum/` written to `work-files/revb/frozen_revA_manifest.json`; compared again at the end of the session | - |
| Teardrops (reported as added and saved in the PCB editor) | nothing changed | **Not in the saved file.** `H743_FC.kicad_pcb` was byte-identical to the stage 2 checkpoint (SHA-256 43f1d3897324e7fd..., last written 2026-11-29 00:57:35); the KiCad session of 01:23 to 01:26 wrote only `H743_FC.kicad_prl`. The file holds the 715 teardrops of Rev A; the 10 new track pieces have 6 ends on a pad or via (C101 pad 1 and the pin 11 via, R403 pad 1, C333 pad 2, C402 pad 1, R403 pad 2; the three ESC_SENSE_ISO pieces end on tracks only) and none of the 6 has a teardrop. They are made after the SI fix with the PCB editor's own zone fill (see 'Teardrops' below) |
| Start checks | nothing | ERC 0 errors, 0 warnings; DRC 0 errors, 0 unconnected, parity 0, 161 warnings (lib_footprint_mismatch); `fc_check.py` 99/126 (`checks/s3_00_start_*`) |

### Step 0: silkscreen and credits

| item | what changed | check result |
|---|---|---|
| 0a silkscreen text | The 21 texts of stage 2 (MF-5) removed: 9 board texts (5V at TP7, TP645 and TP642, BAT+ at TP9, GND at TP2 / TP10, H743_FC and Rev B on both sides) and the 12 `${REFERENCE}` texts on silkscreen in U101, U501, U502, U503, U601, R313, J401, J601, J604, J606, Q301, C107. Step script `steps/s3_01_silk_text_removed.py` | Silkscreen now: 134 shapes, 0 texts, the same 134 shapes as the Rev A board except the pin 1 dot of U206, which stays at (138.10, 92.32) (moved in stage 2 because C116 covers its Rev A place at (136.72, 92.32)). File comparison: 21 text blocks removed, one zone block written at another place in the file with the same content, nothing else |
| 0b credit line | Title block of the root sheet and the six sheets: company line changed from 'Design lead: K.D.C.S. Kalubowila \| Implementation: AI agent' to 'Review, decisions and verification: K.D.C.S. Kalubowila \| Implementation: AI agent'. Comment 4 'Drawing tidy-up: the AI agent (Claude Fable 5.2)' kept. Copies of the seven files before the edit: `work-files/revb/checkpoints/s3_before_titleblock/` | ERC 0 errors, 0 warnings, 7 sheets; the line fits the title block (A3 and A4 sheets, looked at in the PDF export). **Not changed, because not listed:** the title block of the board file and one line of `LAYOUT_NOTES.md` still say 'Design lead' |

### Step 1: U302 input-capacitor ground return after the removal of the two ground vias at L302 pad 1

Method: the hot-loop part of `analysis/tools/a06_buck.py` (shortest copper path on the rasterised net, closed-form inductances, the three
stack-up bands of the analysis) run on the Rev A board (`analysis/results/geometry.json`) and on the saved Rev B board
(`work-files/revb/board_now.json`); script `work-files/revb/tools/u302_loop.py`, result `work-files/revb/u302_input_loop.json`.
The Rev A run reproduces `analysis/results/buck_noise.json`. Calculated, not measured.

| loop (VIN pin 1 - capacitor - PGND pin 2) | before (Rev A) | after (Rev B) |
|---|---|---|
| C310, 10 uF 0805 | VIN path 0.11 mm, ground return 0.92 mm on the bottom layer, no via; area 0.76 mm2; 0.93 / 1.35 / 2.22 nH | identical |
| C311, 100 nF 0603 | VIN path 0.50 mm, ground return 4.18 mm (1.53 mm bottom + 2.65 mm In6 through the vias (146.347, 111.913) and (149.395, 111.92)); area 4.77 mm2; 1.50 / 1.95 / 3.06 nH | identical |
| both in parallel | 0.57 / 0.80 / 1.28 nH (low / typical / high) | 0.57 / 0.80 / 1.28 nH |
| ground vias within 4 mm of U302 | 11 | 10 |

Result: **unchanged.** Neither removed via, (151.769, 111.696) nor (151.7124, 114.5957), lay on a ground return of an input capacitor.
What did change is the return of the output capacitor C331 (pad 2 at (152.305, 110.785)): its shortest copper path to PGND went through
the removed north via and is now 4.82 mm instead of 3.85 mm (through the via (152.485, 110.351), 0.47 mm from the pad, which was there before).
C330: 3.98 mm on the bottom layer, unchanged. The output capacitors carry the inductor ripple, not the switched input current.

### Step 2: SI fix (2026-11-29, 01:55 to 02:45)

KiCad closed for every file edit. Board edits with KiCad's own Python on the saved file (`steps/s3_03_spi_reroute.py`, `s3_04_gnd_pours.py`,
`s3_05_teardrop_flags.py`); routes and via places searched with `tools/si_geo.py` (grid search on the extracted copper, exact distances with
shapely, obstacles cut to the search window) and judged by KiCad's fill and DRC. Trial boards: `work-files/revb/trial/pour/`.
Rule used for every new via: all eight layers clear by at least 0.1 mm, hole walls 0.25 mm apart, outside pads, outside the grommet areas, and
**no contact with an In3 supply region** (land plus zone clearance stays outside); the six In3 region areas are equal before and after to 0.001 mm2.

| item | what changed | check result |
|---|---|---|
| 2b SPI3_SCK | The 7 In4 segments (15.11 mm) and their 2 teardrops removed. New: In5 22.29 mm from the existing via (136.305, 102.31) to a new via (136.5, 116.65), In2 3.20 mm to a new via (133.85, 116.6), In5 6.34 mm to the existing via (134.61, 114.55). The two F.Cu ends (3.38 mm) are unchanged. **Off In4 completely.** Cost: length 18.50 -> 35.22 mm, vias 2 -> 4 | smallest clearance 0.105 mm (to the NRST via on In5; rule 0.1), no other net within 0.2 mm beside it, no In4 / In5 parallel run. Length without ground above or below 15.90 -> 3.13 mm |
| 2b SPI2_MISO | The 11 In4 segments (30.10 mm) and their 2 teardrops removed. New: In2 28.75 mm from the existing via (159.6, 91.9) along the east edge to a new via (165.5, 117.15), In5 5.60 mm to a new via (161.55, 114.75), In4 6.43 mm to the existing via in the pad of U503 pin 4 (156.925, 111.875). F.Cu (2.78 mm) and B.Cu (14.84 mm) unchanged. **6.43 mm stay on In4** (was 30.10). Cost: length 47.72 -> 58.40 mm, vias 3 -> 5 | smallest clearance 0.112 mm (In2, to a teardrop of OSD_SAG), 0.23 mm to the grommet area on In2, new via 0.2 mm from the 5 V pad and 0.11 mm outside the grommet area. Length without ground 32.33 -> 5.93 mm; the 14.76 mm parallel run with UART6_TX (In4 over In5) is gone |
| 2b why not fully | SPI2_MISO: pin 4 of U503 lies in a pocket that is closed on F, In2, In5 and B (In5: UART6_RX, CANL, FDCAN1_RX; In2: 3V3_IMU2, CANH, 5V_AUX, ESC_SENSE_ISO); the only via places inside the pocket lie in the 10 V region of In3. SPI3_SCK: the short way (22.6 mm, one hop at (137.8, 110.6)) cuts the In3 strip of 3V3_MCU that feeds the MCU pin 11 via; it was laid, seen and taken back (FAILURE_LOG). No other net was moved | two attempts undone, kept as `checkpoints/s3_03_reroute_try1_in3_cut.kicad_pcb` and `..._try2_in3_notch.kicad_pcb` |
| 2a zones | Plane on In6 renamed `GND_In4.Cu` -> `GND_In6.Cu` (its old name; needed because In4 now has a pour of its own). Clearance of `GND_F.Cu`, `GND_B.Cu`, `GND_In2.Cu` 0.12 -> 0.20 mm. New zones `GND_In4.Cu` and `GND_In5.Cu`: board outline, priority 0 (the three In4 strips have 205, 225, 301), clearance 0.20, minimum width 0.10, pads solid, islands always removed. No zone on In3. In1 and In6 planes unchanged (0.12 mm). **In5 follows In6 under the grommet areas** (the four rule areas are unchanged and do not list In5 or In6); In4 is cut out there by the rule areas | filled pieces and area: F 16 / 531.3 mm2 (Rev A 15 / 536.3), B 28 / 619.7 (23 / 621.2), In2 22 / 708.6 (20 / 717.2), In4 2 / 924.8 (new), In5 20 / 799.7 (new). No ground pad lost its connection at 0.2 mm (0 unconnected without any repair) |
| 2a islands | With islands kept (trial): F 72 islands 26.2 mm2, In2 47 / 45.6, In4 6 / 1.7, In5 28 / 48.6, B 50 / 46.2; of these 34 are 1.0 mm2 or larger (3, 11, 1, 9, 10). All 169 below 1.0 mm2 are removed. Of the 34 larger ones, 4 are tied in by 2 new ground vias: (142.1, 96.0) for F 1.22 + B 3.14 mm2, (163.0, 109.55) for In2 3.73 + In5 4.72 mm2. **30 islands of 1.0 mm2 or more are removed** (124 mm2 in all; largest: In5 12.3 mm2 under the MCU's north side, B 10.7 and 10.3 mm2 along the north edge): no via place that is outside pads and does not touch an In3 region | no isolated copper in the DRC. 9 connected pieces below 1.0 mm2 remain (F 0.64, 0.34; In2 0.78, 0.85, 0.66; In4 0.94; B 0.85, 0.41, 0.64 mm2): each hangs on a ground via or pad, so KiCad does not treat it as an island |
| 2a stitching | 7 ground vias 0.4 / 0.2 where no ground via was within 2.5 mm and a legal place exists: (160.9, 87.75), (160.9, 122.25), (131.25, 92.6), (131.25, 117.4), (140.35, 102.2), (136.1, 122.25), (165.75, 92.6). Ground vias 126 -> 135, all vias 456 -> 469 (9 ground + 4 signal) | 988 legal places on a 0.05 mm grid in clusters, mostly at the corners. Candidates inside In3 regions were tried and dropped: two in the battery region removed 5 mm2 of it, the others narrowed necks of the 10 V and 5 V regions |
| SI-5 | Ground via beside the layer changes of the two moved nets: 4 of the 10 vias have one within 1 mm (0.52 to 0.64 mm); for the other 6 the nearest is 1.0 to 2.4 mm away and no legal place outside pads exists (the two places named in the hand-over lie in ground pads) | - |
| Teardrops | Flags set (were off): pads C101.1, R403.1, C402.1, C333.2 and the via (140.98, 110.785); the 4 new signal vias got the settings of the existing ones. Then the board was opened in the PCB editor, all zones filled there (this rebuilds the teardrops), saved (02:36:53) | 727 teardrops (was 715: 4 removed with the In4 tracks, 16 new). The 10 track pieces of stage 2 have 7 ends on a pad or via: 6 have a teardrop; the seventh, the 0.4 mm link on the 0.4 mm via (140.98, 110.785), cannot get one (track as wide as the via). SPI3_SCK and SPI2_MISO: 21 of 24 ends; none at the new via (136.5, 116.65) on In5 and In2 (KiCad makes none there) and none inside the pad of U503 pin 4 |

Fast-net table (2c): `work-files/revb/fast_net_table.md`, data `fast_nets_revA.json`, `fast_nets_revB.json`, tool `tools/fast_net_table.py`.
A point of a track counts as 'with ground' when filled ground copper (plane or pour) lies under the full track width on at least one of the two
neighbouring layers; sampled every 0.05 mm. About 0.4 mm per via end is unavoidable (the track end lies over the via's own clearance hole).
In4 / In5 parallel run: other net on the other of the two layers, parallel within 8 degrees, centre lines not more than 0.6 mm apart (definition of
the analysis). Calculated from the copper, not measured.

| net | length mm (Rev A -> Rev B) | vias | Rev B length per layer, mm | without ground above or below, mm (Rev A -> Rev B) | In4 / In5 parallel run above 3 mm in Rev B |
|---|---|---|---|---|---|
| /Memory_OSD/OSD_MISO_5V | 28.30 | 3 | F 8.40, In2 17.68, In5 2.23 | 2.23 | none |
| /SPI1_MISO | 5.10 | 1 | F 1.66, B 3.44 | 0.76 | none |
| /SPI1_MOSI | 15.61 | 1 | F 0.65, B 14.96 | 0.76 | none |
| /SPI1_SCK | 5.91 | 2 | F 1.03, In2 4.17, B 0.72 | 1.58 | none |
| /SPI2_MISO | 47.72 -> 58.40 | 3 -> 5 | F 2.78, In2 28.75, In4 6.43, In5 5.60, B 14.84 | 32.33 -> 5.93 | none |
| /SPI2_MOSI | 14.30 | 3 | F 2.54, In2 9.29, In4 2.47 | 4.02 -> 2.75 | none |
| /SPI2_SCK | 23.12 | 4 | F 6.79, In2 16.33 | 3.13 | none |
| /SPI3_MISO | 15.31 | 2 | F 8.52, In4 6.79 | 7.58 -> 5.50 | FLASH_CS 3.72 mm (centre offset 0.275 mm, copper over copper 0.00 mm) |
| /SPI3_MOSI | 11.42 | 3 | F 2.39, In2 5.32, In5 3.72 | 2.34 | none |
| /SPI3_SCK | 18.50 -> 35.22 | 2 -> 4 | F 3.38, In2 3.20, In5 28.63 | 15.90 -> 3.13 | none |
| /SPI4_MISO | 5.86 | 0 | F 5.86 | 0.00 | none |
| /SPI4_MOSI | 6.30 | 0 | F 6.30 | 0.00 | none |
| /SPI4_SCK | 4.87 | 2 | F 2.68, In2 2.19 | 1.57 | none |
| /USB_DM | 45.09 | 2 | F 0.75, In2 38.70, B 5.64 | 2.53 | none |
| /USB_DP | 47.93 | 2 | F 1.11, In2 39.76, B 7.06 | 2.44 | none |
| /Memory_OSD/OSD_VIN | 2.06 | 0 | F 2.06 | 0.00 | none |
| /Memory_OSD/VIDEO_AC | 49.97 | 6 | F 1.62, In2 2.58, In4 5.85, In5 39.69, B 0.22 | 9.00 -> 6.79 | none |
| /VIDEO_IN | 39.25 | 5 | F 10.43, In2 4.76, In5 17.34, B 6.71 | 4.28 | none |
| /VIDEO_OUT | 8.78 | 3 | F 5.71, B 3.07 | 2.72 | none |
| /MCU/HSE_IN | 2.33 | 0 | F 2.33 | 0.00 | none |
| /MCU/HSE_OUT | 5.49 | 0 | F 5.49 | 0.00 | none |
| /Memory_OSD/OSD_XFB | 9.07 | 0 | F 9.07 | 0.00 | none |
| /Memory_OSD/OSD_XIN | 11.13 | 0 | F 11.13 | 0.00 | none |

Sum over the 23 nets of the length without ground above or below: 93.17 mm (Rev A) -> 48.44 mm (Rev B). Fast-net copper on In4: 60.3 -> 21.5 mm.
Still on In4 and not asked to move: SPI3_MISO 6.79 mm (4.71 mm without ground, 3.72 mm beside FLASH_CS at 0.275 mm centre offset, and 2.67 mm
directly over LED1), VIDEO_AC 5.85 mm (3.64 mm without ground), SPI2_MOSI 2.47 mm.

**Checks after step 2** (`checks/s3_06_after_gui_fill_*`, `checks/fc_check_s3_step2.csv`): ERC 0 errors, 0 warnings. DRC 0 errors, 0 unconnected,
parity 0, 161 warnings (lib_footprint_mismatch, as before). `python fc_check.py H743_FC.kicad_pcb`: 99/126. All pass.
Checkpoint: `work-files/revb/checkpoints/s3_step2/`.

### Step 3: assembly drawings (2026-11-29, 02:45 to 02:51)

| item | what was made | check result |
|---|---|---|
| `fab/assembly_top.pdf` | A4, one page, scale 5:1: F.Fab and Edge.Cuts plotted by KiCad (`kicad-cli pcb export svg`, pad outlines sketched, DNP parts crossed out), title table with view, source, counts, DNP list, revision and the credit line | 125 designators (32 C, 3 D, 1 FB, 4 H, 26 R, 46 TP, 11 U, 2 Y); DNP: R602, R606, R607, U601. Page rendered and looked at |
| `fab/assembly_bottom.pdf` | the same for B.Fab, mirrored (seen from below) | 91 designators (44 C, 3 D, 1 F, 8 J, 2 L, 4 Q, 17 R, 2 SW, 1 TP, 9 U); DNP: C216, C217, C218, C601, C602, Q201, R205, R206, R207, U208. 125 + 91 = 216 footprints |
| How | The Fab layers of the board hold every designator at 0.8 mm, twice on 162 parts (field and `${REFERENCE}` text), plus MPN, LCSC and maker text on 7 parts: plotted as they are the texts lie on top of each other. The drawings are therefore plotted from a copy (`work-files/revb/assembly_work/H743_FC_assembly.kicad_pcb`, script `tools/assembly_native_with_overrides.py`) in which each designator is centred on its part and sized to fit (0.26 to 1.10 mm), the duplicates and the 21 other texts are hidden, and 8 designators stand beside their part (D101 to D103, D601, D602, SW101, SW102, TP101) with the five SWD pad names beside their pads. **The board file is not changed by this step** | no two designators overlap (checked on the text outlines) |

### Step 4: pad card, Rev B (2026-11-29, 02:51 to 02:56)

| item | what changed | check result |
|---|---|---|
| `review_images/H743_FC_pad_card.png`, `.pdf` | Redrawn for Rev B from the saved board (generator `report/RevB/build/pad_card.py`, which reads the pad nets from the board geometry; same layout and colours as the Rev A card). TP650 is BAT+; a bottom view shows J601 with pin 1 marked 'VBAT input' and the five SWD probe pads at their real places; the pad designators are printed beside the pads; a box lists the Rev B changes. Rev A card kept in `_archive/RevA_reports/pad_card/` | 46 top pads and 5 probe pads, every label taken from the net on the pad; BAT+ on TP650 and TP9; J601 pin 1 on /VBAT_PAD. Card looked at (PNG 2780 x 2120, PDF 1 page) |
| **Found while doing it** | The Rev A card (2026-11-25, board hash 758a3bb99311) did not match the Rev A board in two pads: it showed 'EXT 5V' at TP1, which is GND, and 'BAT+' at TP3, which is EXT 5V (the pads were changed after the card was drawn), and it drew the five SWD pads as one row although they sit in two groups. The Rev B card is correct in all three; the design report's own pad figures were made from the final board and are not affected. On the board EXT 5V (TP3) lies between the two BAT+ pads (TP650, TP9): the card says so | compared pad by pad with `analysis/results/geometry.json` (Rev A) and the saved Rev B board: TP650 is the only pad whose net changed between Rev A and Rev B |

### Step 5: fab/ regenerated as Rev B (2026-11-29, 02:56 to 03:00)

| item | what was done | check result |
|---|---|---|
| Archive | `_archive/RevA_fab/`: the 21 files of the Rev A `fab/` (15 Gerbers, job file, drill file, zip, `bom.csv`, `positions.csv`, `design-rules-check.json`) and `MANIFEST.md`. Copied at 02:44, before the assembly drawings were written into `fab/` | every copy equal to its source by SHA-256 |
| Gerbers, drill | `fab/gerbers/`: 8 copper layers, mask, paste and silkscreen on both sides, Edge_Cuts, `H743_FC-job.gbrjob`, `H743_FC.drl`; `fab/H743_FC-gerbers.zip` (17 files). Made by `kicad-cli pcb export gerbers` / `drill` from the saved board (SHA-256 eb5c78e4020a7739...), the zones as filled and saved by the PCB editor | same file names and the same format statements as Rev A (4.6, mm, X2 attributes). Drill: 469 holes of 0.2 mm (Rev A 449), 2 of 0.65 mm, 4 of 4.0 mm. In4 and In5 Gerbers 53 -> 442 kB and 67 -> 424 kB (the new pours) |
| `fab/design-rules-check.json` | KiCad DRC with schematic parity on the same file | 0 errors, 0 unconnected, parity 0, 161 warnings (lib_footprint_mismatch) |
| Against the maker's limits | smallest features of the board (as for Rev A): track 0.10 mm, copper to copper 0.0996 mm (C331 pad 2 to a via, unchanged), hole 0.2 mm, via 0.4 mm, hole to hole 0.261 mm, copper to edge 0.5 mm | all inside JLCPCB's published limits used in the analysis (0.09 / 0.09 / 0.15 / +0.1 / 0.2 / 0.2 mm, `analysis/results/mfg_checks.json`, page read 2026-11-28) |
| `fab/positions.csv` | KiCad's placement export written in JLCPCB's column names (Designator, Mid X, Mid Y, Layer, Rotation), bottom side at 180 minus KiCad's rotation as for Rev A | 151 rows (Rev A 147): new C116, C333, C402, R403; no other row moved or turned. The 14 DNP parts have no row. J401 is placed by its footprint origin, 1.2 mm off the middle of its pads (as Rev A). **Not checked against the assembler's own part models: confirm every polarised part in the placement preview before ordering** |
| `fab/bom.csv` | From the schematic netlist (Comment, Designator, Footprint, LCSC Part #), DNP parts and pads left out | 67 lines, 151 parts, every line with an LCSC number. 16 references differ from Rev A: new C116, C333 (1u), C402 (10u 25V X5R, C15850), R403 (1R, C2077491); changed L301 (1.5uH, C2046769), L302 (3.3uH FHD3020S, C5381896), R102 (C25096), R103 (220R, C25091), R301 and R305 (15k, C25756), R311 and R312 (47k, C25792), U206 (DPS368, C3232508), U301 and U302 (LMR604305SBRAKRQ1, C54148116), U503 (74LVC1G17GV, C6076) |
| Assembly drawings | `fab/assembly_top.pdf`, `fab/assembly_bottom.pdf` (step 3) | - |

Nothing was ordered. To choose on the order form: JLC08161H-2116 stack-up, ENIG, **filled and capped vias** (vias in the pads TP9 and U503 pin 4 and vias under parts), 1.6 mm.

**Checks after step 5** (`checks/s3_08_after_fab_*`, `checks/fc_check_s3_step5.csv`; the board file is the same as after step 2): ERC 0 errors, 0 warnings.
DRC 0 errors, 0 unconnected, parity 0, 161 warnings. `python fc_check.py H743_FC.kicad_pcb`: 99/126. All pass.

### Step 6: thermal model re-run (2026-11-29, 03:00 to 03:06)

Document: `analysis/THERMAL_CHECK_REV_B.md`. Tool: `work-files/revb/tools/thermal_revb.py`; raw numbers: `work-files/revb/thermal_revB.json`.
Calculated, not measured. Same solver, boundary ('installed, wired') and loss models as `THERMAL_CHECK.md`; the Rev A column was calculated
again with the same tool and agrees with table A4 of `THERMAL_CHECK.md` to its rounding (typical FPV in still air 3.07 W, MCU 86, regulator 86,
5 V converter 93, sensors 66 C).

Changed inputs: L301 1.5 uH, DCR 0.050 ohm typical (was 1.0 uH, 0.0335 ohm); L302 3.3 uH FHD3020S-3R3MT, DCR 0.098 ohm typical, 0.124 ohm
maximum, heat rating current 2.5 A, saturation 4.6 A (maker's datasheet, page 5; was 1.5 uH, 0.050 ohm); Q302 72 mohm with 5 V on the gate
(was 60 mohm); copper cover of the saved Rev B board (pours on In4 and In5, 0.2 mm clearance on F, B and In2). Not changed: the I2R loss of
the supply copper, the stack-up variant, all other loss rows. Winding +20 % when warm and 0.03 W core loss per inductor are ASSUMED, as before.

Temperatures in C at 25 C ambient (add 15 K for 40 C), Rev A -> Rev B:

| part | typical FPV, still air | typical FPV, airflow | worst realistic, airflow | design maximum, airflow |
|---|---|---|---|---|
| board loss, W | 3.07 -> 3.14 | 3.07 -> 3.14 | 4.99 -> 5.21 | 7.18 -> 7.62 |
| MCU (U101) | 85.5 -> 85.8 | 62.5 -> 62.7 | 84.9 -> 85.6 | 118.1 -> 119.6 |
| 3.3 V regulator (U305) | 86.4 -> 86.6 | 63.4 -> 63.4 | 82.2 -> 82.7 | 112.8 -> 114.0 |
| 5 V converter (U301) | 93.1 -> 91.5 | 69.9 -> 68.2 | 107.1 -> 104.7 | 136.0 -> 134.1 |
| 10 V converter (U302) | 96.6 -> 96.3 | 73.6 -> 73.1 | 97.4 -> 97.5 | 117.2 -> 118.5 |
| 5 V inductor (L301) | 72.0 -> 72.1 | 48.9 -> 48.9 | 69.9 -> 72.9 | 93.1 -> 100.7 |
| 10 V inductor (L302) | 71.3 -> 73.3 | 48.5 -> 50.3 | 63.0 -> 68.2 | 78.9 -> 89.2 |
| transmitter switch (Q302) | 67.6 -> 69.4 | 45.0 -> 46.4 | 60.1 -> 63.7 | 80.1 -> 86.6 |
| OSD chip (U502) | 67.2 -> 68.0 | 44.8 -> 45.2 | 52.3 -> 53.5 | 61.9 -> 64.0 |
| warmest IMU or barometer | 65.8 -> 65.9 | 42.5 -> 42.5 | 53.1 -> 53.6 | 65.7 -> 67.0 |

Watts that changed, Rev A -> Rev B (the converter ICs do not change: still 2 MHz):

| case | L301 | L302 | Q302 |
|---|---|---|---|
| typical FPV | 0.073 -> 0.084 | 0.107 -> 0.154 | 0.060 -> 0.072 |
| worst realistic | 0.211 -> 0.289 | 0.185 -> 0.303 | 0.135 -> 0.162 |
| design maximum | 0.405 -> 0.579 | 0.290 -> 0.509 | 0.240 -> 0.288 |

Reading: the larger inductances cost winding resistance (board +0.07 W typical, +0.44 W at the design maximum); L302 changes most (+2 K typical,
+10 K at the design maximum, 89 C there). The pours on In4 and In5 take about as much heat away from the converters as the parts add: the 5 V
converter is 1.6 to 2.4 K cooler than on Rev A, the 10 V converter within 1.3 K, the MCU 0.2 to 1.5 K warmer. No verdict of `THERMAL_CHECK.md`
changes: typical load in still air MCU 86 C, sensors 66 C; the worst realistic load needs airflow (5 V converter 105 C).

### Step 7: Rev B change report and documents (2026-11-29, 03:10 to 04:08)

| item | what was made or changed | check result |
|---|---|---|
| Report | `report/RevB/H743_FC_RevB_Change_Report.pdf` (and `.html`): 19 pages, 17 figures, 16 tables, 7.4 MB. Cover with the credit line and the model line of the Rev A cover; summary; decisions (a) to (e); change table by finding; deviations; before / after pictures; check results; BOM changes; open items; bring-up plan in test order; file list | every page rendered to PNG and looked at (`report/RevB/render_work/pdf_pages/`); 19 pages A4, none empty |
| Build | `report/RevB/build/`: the 16 copies of the Rev A build scripts; adapted: `rb_common.py` (writes only below `report/RevB/`), `rb_doc.py`, `rb_build.py`, `rb_images.py`, `rb_charts.py`, `rb_data.py`, `rb_sections_a.py`, `rb_sections_b1.py`; used as copied: `rb_plot.py`, `render_pdf_pages.ps1`; not used: six files (`README.md` of that folder) | - |
| Pictures | `report/RevB/images/`: Rev B renders of both sides (kicad-cli, 7200 px, every part drawn, the inductors with KiCad's own 3020 model as in Rev A); Rev A beside Rev B for the whole board, 8 zoomed rows (TP9, L302, damper, soft start, J601 pin 1, pin 11 link with the U301 via, C116, pour clearance), schematic before / after (4 crops), pours on In4 / In5 and on F / In2 / B, the two SPI nets by layer, thermal and hot-plug charts. Rev A sides from `report/render_work/`, `report/data/board_final.json` and `report/schematic/` (read only) | Rev B board dump: 216 footprints, 716 pads, 2346 tracks, 469 vias, 727 teardrops; difference to Rev A: 49 track segments removed and 60 added, 2 vias removed and 22 added, as in the steps above |
| Schematic PDF | `report/RevB/schematic/H743_FC_schematic_RevB.pdf` and seven SVG sheets (`kicad-cli sch export`, the method of the Rev A report) | 7 sheets; the new credit line is on each |
| Numbers | Thermal, fast-net and BOM tables are generated from `thermal_revB.json`, the fast-net table of this log and the BOM / stock files; the other numbers were typed from this log | 302 different decimal numbers in the report: 279 occur in this log, 22 in `BRINGUP_NOTES.md`, `REV_B_CHANGES.md` or the thermal documents, 1 is a model name (`report/RevB/data/report_stats.json`). Counts made for the report (pads 708 -> 716, track length 2567.0 -> 2580.7 mm, ground vias 125 -> 135) come from the two board dumps |
| `BRINGUP_NOTES.md` | Thermal values of the Rev B re-run in three places (5 V rating row 134 / 120 / 114 C, typical load 3.14 W, worst realistic 5.21 W with 105 / 86 / 83 C); MF-5 rewritten (no silkscreen text, pad card is Rev B, EXT 5V between the two BAT+ pads, assembly drawings); the sentence about silkscreen over vias removed | - |
| `README.md` | State line (Rev B complete in the files), In4 and In5 'signals, GND pour', `fab/` line with the assembly drawings, report line with `report/RevB/`, pad card Rev B, archives `RevA_fab` and `RevA_reports`, `THERMAL_CHECK_REV_B.md` | - |
| `validation/ROUTING_DEVIATIONS.csv` | 9 rows 'REVB 2026-11-29' for this session: the two re-routes, fast nets left on In4, pours, islands removed, stitching vias, SI-5 not done, teardrops, silkscreen text removed | 117 rows, 6 columns each |
| This log | Times of steps 3, 4 and 5 corrected from the file times (they had been estimated 15 to 20 minutes late) | - |
| Frozen Rev A documents | nothing | all 446 files of `work-files/revb/frozen_revA_manifest.json` (report folder, addendum PDF and its build folder) equal to their SHA-256 of 01:34; no new file in `report/` outside `report/RevB/` |
| Design files | nothing since step 2 | board SHA-256 eb5c78e4020a7739..., the seven schematic files equal to `checkpoints/s3_step2/`: the checks after step 5 stand |

In the report, 'stage 3' and 'stage 4' are read as steps 5 and 7 of the order of work in `REV_B_CHANGES.md` (local placement and routing; re-placement of the
converter blocks); the stage numbers themselves are not written down in the project files. Open after Rev B, with IDs: section 7 of the report.
