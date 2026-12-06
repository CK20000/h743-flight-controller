# H743 Flight Controller (Rev B)

![Rev B top and bottom renders](docs/images/title.jpg)

A 36 x 36 mm, 8-layer flight controller built around an STM32H743, designed in KiCad 9 for Betaflight, iNAV and ArduPilot. Rev B (Nov 2026) is the second revision, made after a full analysis of Rev A. The images above are the top side (left) and bottom side (right), rendered from the board file. The board has 46 edge pads.

**Status: designed, not built.** Nothing has been ordered or measured. Every figure below is calculated, or comes from KiCad checks and the review scripts.

## What is on the board

- STM32H743 MCU, with redundant IMUs (ICM-42688-P and BMI270) and two barometers.
- Two buck converters: 5 V, and 10 V for a video transmitter with an on/off switch.
- USB-C, an AT7456E OSD chip and a W25Q128 flash chip.
- Made for JLCPCB assembly: 216 footprints, 470 vias (469 in the reports, see the DC-2 note below), 151 fitted parts on 67 BOM lines, each with an LCSC number. The stack-up is JLCPCB's default 8-layer 1.6 mm build, with no impedance-controlled nets.

| Top | Bottom |
|---|---|
| ![top 3D](docs/images/top-3d.jpg) | ![bottom 3D](docs/images/bottom-3d.jpg) |

## Key results (Rev B, calculated)

| Check | Result |
|---|---|
| KiCad DRC / ERC / schematic parity | 0 / 0 / 0, fully routed |
| Acceptance checker `tools/fc_check.py` | 99 of 126 items pass; the other 27 are accepted and recorded one by one |
| Analysis findings (Rev A) | 43: 0 critical, 6 high, 14 medium, 23 low |
| High findings fixed in Rev B | 5 of 6 |
| USB hot-plug peak at the mux input (simulated, 1,260 corners) | 9.04 V to 5.05 V, limit 6.0 V |
| Fast-net track with no ground copper above or below (23 nets) | 93.2 mm to 48.4 mm |
| 5 V converter temperature, typical FPV load, still air, 25 C ambient | 93.1 C to 91.5 C |
| DC-2 (10 V transmitter path, single vias) | Open in the reports. Fixed by hand afterwards with one extra via in the board file; not re-verified (see below) |

The typical FPV load in the thermal model is 3.14 W. The 5 V converter runs 1.6 to 2.4 K cooler in Rev B and the 10 V inductor 2 K warmer at typical load (10 K at the design maximum). No thermal verdict changes.

## The systems on the board

The arrows and boxes in these images point from each name to its part.

**Top side: main parts.** MCU, both IMUs, both barometers, OSD, flash, the two 5 V muxes, crystals and LEDs. Parts not fitted are marked DNP.

![top annotated](docs/images/top-annotated.jpg)

**Bottom side: main parts.** The converters, USB-C, connectors and the power parts.

![bottom annotated](docs/images/bottom-annotated.jpg)

**Signal connections around the MCU.** Every bus and port that reaches the STM32H743, with its sensor or connector. Arrows show the direction of the signals.

![signals](docs/images/signals.jpg)

**Power tree.** How the battery and USB feed each rail on the board.

![power tree](docs/images/power-tree.jpg)

## Improvements over the revisions

### Rev A routing: from 326 open connections to 0

The routing took about two and a half days and 179 saved DRC reports (26 to 28 Nov 2026). The first attempt stalled at 61 open connections. I restarted block by block, then moved to 8 layers and used an open-source router, which got it to 23. Power regions, path-first routing and routing by hand took it to 8 and then to 0.

![open connections over time](docs/images/open-connections.jpg)

A final optimiser pass on 105 signal nets cut the weighted layout cost by 41 %. Plane-gap crossings fell 36 %, bends 42 %, vias 7 % and coupling on victim nets 78 %. Each bar is relative to the state before the pass (100 %).

![route optimiser before and after](docs/images/route-optimiser.jpg)

### Rev A to Rev B

Rev B is Rev A with the analysis findings worked in as far as possible without moving a part. It has the same outline, placement and 8-layer build. Changed are part values, four new small parts, the land pattern of one inductor, 20 more vias, a few short tracks, ground pours on two signal layers and the route of two SPI nets. Five design decisions (inductor, VBUS protection, transmitter switch and others) were each backed by a pre-check.

| | Rev A | Rev B |
|---|---|---|
| Battery input pad (DC-1) | one via | four vias in the pad |
| 5 V converter inductor (L301) | 1.0 uH | 1.5 uH |
| 10 V converter inductor (L302) | 1.5 uH | 3.3 uH, own land pattern |
| USB hot-plug peak at the mux input (simulated) | 9.04 V | 5.05 V (limit 6.0 V) |
| Fast-net track with no ground copper above or below | 93.2 mm | 48.4 mm |
| 5 V converter temperature, typical FPV, still air | 93.1 C | 91.5 C |
| Parts out of stock (converters, barometer, small parts) | yes | replaced by stocked parts |
| Footprints / vias / fitted parts | 212 / 449 / 147 | 216 / 470 / 151 (reports: 469) |
| 10 V transmitter path (DC-2), single vias | open | open in the reports; one via added by hand afterwards, not re-verified |

Temperatures are calculated at 25 C ambient. Nothing has been measured. The MCU itself must be bought or consigned.

**Top side, Rev A (left) and Rev B (right).** Window 1 is the battery pad vias, 2 a decoupling capacitor and 3 the USB VBUS damper.

![before and after, top](docs/images/before-after-top.jpg)

**Bottom side, Rev A and Rev B.**

![before and after, bottom](docs/images/before-after-bottom.jpg)

**Ground pours on In4 and In5.** The new pours in Rev B that give the fast nets a ground reference.

![ground pours](docs/images/pours-in4-in5.jpg)

**Power layer (In3).** Separate copper regions for the battery, 5 V, 3.3 V and 10 V rails.

![power regions](docs/images/power-regions.jpg)

**SPI routes, before and after.** SPI3_SCK left In4 completely and SPI2_MISO kept 6.43 mm there.

![SPI routes](docs/images/spi-routes.jpg)

**Thermal model, Rev A vs Rev B.** Calculated temperatures at 25 C ambient for two load cases. Red lines mark each part's limit.

![thermal model](docs/images/thermal.jpg)

## What is still open

- **Not built:** the Rev B change report includes a bring-up plan with the ratings to use until the board has been measured.
- **DC-2, changed after the reports:** the reports and `analysis/REV_B_CHANGES.md` list the 10 V transmitter path as still open, with single vias carrying the full load. After they were written I added one more via on that path by hand, so the board file has 470 vias instead of the reported 469. It has not been re-checked: DRC, the current per via and `fc_check.py` have not been re-run on it, and the PDF reports still say DC-2 is open. I will inspect it on the real board. Treat DC-2 as addressed but unverified.
- **Accepted compromises:** 6.43 mm of SPI2_MISO stays on In4. The longer SPI routes and the 30 removed pour islands are listed as open decisions in the report.

## What is in the repository

    hardware/    KiCad project (.kicad_pro/.sch/.pcb/.dru), sheets, custom symbols and footprints, 3D models, BOMs
    fab/         gerbers, positions, assembly PDFs
    tools/       fc_check.py (acceptance checker)
    validation/  check results and open-connection list
    analysis/    findings, Rev B changes and log, thermal checks
    docs/        notes (assumptions, bring-up, layout, routing lessons), images and reports

Reports in `docs/reports/`: `H743_FC_Design_Report.pdf` (Rev A design report, 115 pages), `H743_FC_Analysis_Addendum.pdf` (63-page analysis of Rev A) and `H743_FC_RevB_Change_Report.pdf` (19 pages, with before and after pictures).

## How it was made

Designed with AI to test how far it can go on a real board. An AI agent edited the KiCad files directly: schematic, placement, routing and the Rev B changes. It ran on GPT Astra 6.2 for the first half of the project and on Claude Fable 5.2 for the rest. A second assistant (Claude) wrote the agent's task prompts, reviewed its reports, and wrote `tools/fc_check.py`, a standalone acceptance checker with 126 items, so the agent was never the only judge of its own work. I set the requirements, reviewed everything, made every design decision, did the verification, and routed the last nets by hand.

The agent finished the board, but only with constant steering, and placement and routing stayed the slow part. I wrote its failures down (`docs/FAILURE_LOG.md`, `docs/ROUTING_LESSONS.md`), and those notes became the start of [pcbx](https://github.com/CK20000/pcbx), an offline placer and router for KiCad.

## Before you build one

Check the open items in `analysis/REV_B_CHANGES.md`, review `docs/ASSUMPTIONS.md`, and verify the BOM against current stock (`hardware/H743_FC_BOM_fitted.csv`). Part availability changes.

## Licence

The hardware design (KiCad files, fab outputs, documents) is licensed under the CERN Open Hardware Licence Version 2, Strongly Reciprocal (CERN-OHL-S-2.0); see `LICENSE`. Third-party parts models and library items keep their own licences.
