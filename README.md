# H743 Flight Controller (Rev B)

A 36 x 36 mm, 8-layer STM32H743 flight controller designed in KiCad 9, with redundant sensors, aimed at Betaflight, iNAV and ArduPilot. Rev B is the second revision, produced after a full review of Rev A.

**Status: not built or tested.** Every figure below is calculated or comes from KiCad checks and the review scripts. Nothing has been measured on a physical board.

![Rev B top, annotated](docs/images/top-annotated.jpg)

## Key results (Rev B, calculated)

- 216 footprints, 469 vias, 151 fitted parts.
- KiCad DRC 0, ERC 0, schematic/PCB parity 0.
- `tools/fc_check.py` review checker: 99 of 126 checks pass. 43 review findings in total: 0 critical, 6 high, 14 medium, 23 low. 5 of the 6 high findings were fixed in Rev B.
- USB hot-plug voltage peak (calculated): 9.04 V to 5.05 V.
- Fast-net track with no ground reference: 93.2 mm to 48.4 mm.
- One item (DC-2) is still open; see `analysis/REV_B_CHANGES.md`.

## What is in here

    hardware/   KiCad project (.kicad_pro/.sch/.pcb/.dru), sheets, custom symbols and footprints, 3D models, BOMs
    fab/        gerbers, positions, assembly PDFs
    tools/      fc_check.py (review checker)
    validation/ check results and open-connection list
    analysis/   findings, Rev B changes and log, thermal checks
    docs/       notes (assumptions, bring-up, layout, routing lessons) and reports (PDF)
    docs/images annotated top/bottom, signals, power tree, routing charts

Reports: `docs/reports/H743_FC_Design_Report.pdf` (Rev A design report), `docs/reports/H743_FC_RevB_Change_Report.pdf` (what changed and why), `docs/reports/H743_FC_Analysis_Addendum.pdf`.

## How it was made

Designed with AI agents under my direction: GPT Astra 6.2 and Claude Fable 5.2 drove the KiCad schematic, layout and routing work, and Claude wrote the prompts and `fc_check.py`. Routing went through several stages (a stalled first attempt, a restart block by block, 8 layers with an open-source router, power regions and manual routing, then a route optimiser). The notes in `docs/` record what worked and what did not.

## Before you build one

Check the open items in `analysis/REV_B_CHANGES.md`, review `docs/ASSUMPTIONS.md`, and verify the BOM against current stock (`hardware/H743_FC_BOM_fitted.csv`). Part availability changes.

## Licence

The hardware design (KiCad files, fab outputs, documents) is licensed under the CERN Open Hardware Licence Version 2, Strongly Reciprocal (CERN-OHL-S-2.0); see `LICENSE`. Third-party parts models and library items keep their own licences.
