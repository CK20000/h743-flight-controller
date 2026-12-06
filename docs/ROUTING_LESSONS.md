# Routing lessons — H743_FC (36 × 36 mm, 6 layers, JLC06161H-2116)

Written 2026-11-26. State at the time of writing: **61 open connections (48 nets), 0 DRC rule errors, parity 0, fc_check 101/126.**
Checkpoint: `_archive/checkpoint_61_open_*/`. Per-net blockers: `validation/ROUTING_BLOCKERS.csv`. Deviations: `validation/ROUTING_DEVIATIONS.csv`.

## 1. Facts about this board that drive everything

- Layers: F.Cu and B.Cu carry parts; In1.Cu (L2) and In4.Cu (L5) are GND planes; In2.Cu (L3) and In3.Cu (L4) carry signals and power.
- Effective rules: track 0.15 mm (0.10 mm minimum), clearance 0.10 mm, via 0.40/0.20 mm, hole-to-hole 0.25 mm, edge 0.5 mm, hole-to-copper 0.20 mm (was 0.25 mm until 2026-11-26).
- Custom rules in `H743_FC.kicad_dru`: 0.8 mm minimum track for VBAT_PAD, 5V_BEC, 10V_VTX, 10V_RAW; 0.4 mm for 5V_SYS, 3V3_MCU, 3V3_*.
- The netclass in `.kicad_pro` still says 0.2 mm clearance / 0.6 mm via. The `.kicad_dru` rules are what DRC enforces. Any external tool that reads only the netclass will route far too coarsely.
- The board is **via-starved, not track-starved**. A new 0.4 mm through-via needs 0.30 mm from foreign copper on all six layers. Around the MCU, U205, U303 and the JST sockets there are only a handful of legal sites.
- Three wide inner trunks cut the board into pockets: 10V_VTX on L4 and 10V_RAW on L3 between the MCU and U205, and the VBAT feed. Most remaining opens trace back to them or to pads with no via site.
- The L4 power pours (3V3_MCU, 5V_BEC, VBAT_PAD) refill around new tracks. A new L4 track can silently split a pour and open a power net elsewhere.

## 2. Failures, in order, and what each one taught

| # | What went wrong | Lesson |
|---|---|---|
| 1 | An IMU2_CS track on the top layer cut the 3V3_MCU link under U503 (count stayed at 76). | After every save compare opens **per net**, not just the total. A fix that opens another net is not a fix. |
| 2 | KiCad script crashed: `GetFilledPolysList` on a layer the zone is not on, `PCB_VIA.GetWidth()` without a layer. | Check `IsOnLayer` / `HasFilledPolysForLayer`; use `GetWidth(F_Cu)` for vias. |
| 3 | Python timeout: per-point via check re-rasterised six layers inside a search loop. | Compute the all-layer clearance field once and index it. |
| 4 | `tools.shell` raised on `fc_check.py`. | The script exits 1 whenever a check fails; that is expected at 101/126. |
| 5 | 5V_SYS link at U502 pins 24↔21 cut pin 23's ground pour. | Pads between two pads of another net lose their pour when you link round them; plan their escape first. |
| 6 | First SPI4 plans failed on ordering, not space. | In a dense fan-out, write down the pin order at both ends before drawing anything. If the orders are reversed, one net must change layer; no amount of searching fixes it. |
| 7 | SPI4 fix split the L4 3V3_MCU pour (LDO side from the rest). | Fixed by jogging I2C1_SCL 0.48 mm so the pour passes the new vias. Before adding L4 tracks near pour necks, check which pour fragment each via sits in. |
| 8 | Multi-layer search blocked the whole board. | My rasteriser draws polygon exteriors only; a keep-out with a hole fills solid. Build keep-outs from simple shapes. |
| 9 | Batch save gave 9 DRC errors. | (a) My board dump had no NPTH holes (J401 pegs). (b) Two same-net pours at the same priority overlap = error. Dump drill holes; give each new pour its own priority. |
| 10 | "Stalled at 61" was partly my own tooling. | A 0.004–0.008 mm raster safety margin closes every lane that is exactly one track wide. Search with margin 0 and let an exact geometric check decide. (Re-running with margin 0 still found nothing new, so the stall is real — but always test the tool before blaming the board.) |
| 11 | Autorouter trial ripped protected nets (HSE_OUT, OSD_XIN, SPI4, IMU, 10V_VTX). | `--rip-existing-nets` is not the only path to a rip. Lock protected copper in KiCad first; locked copper is never ripped. |

## 3. What worked

- **Small transactions.** One net or a small group → exact clearance check → save through KiCad's own Python → zone refill → native DRC → compare per-net opens → backup. Restore from the backup when DRC shows a new error or a new open.
- **Exact check before writing.** A raster search finds the path; a shapely distance check (copper 0.10, hole 0.20, drill-to-drill 0.25) on the real geometry accepts or rejects it. KiCad DRC is the final judge.
- **Pours instead of tracks for short power links** where no 0.8 mm corridor exists (10V_RAW gap, 5V_BEC and VBAT_PAD links). Pours are not track-width limited; record the neck width.
- **Reusing an existing same-net via** when a layer change lands within 0.3 mm of it, instead of adding one.
- **Removing my own GND stitch vias** when they sit in the only escape lane (two removed), and removing orphan copper (a dead VBAT_ADC branch was itself an "open").
- **Relaxing hole-to-copper from 0.25 to 0.20 mm.** With a 0.4/0.2 via this makes the hole rule equal to the copper rule, so two tracks fit between vias 1.0 mm apart. This is what made SPI4 possible without moving the 10V_VTX trunk.
- Results by step: 77 → 76 (crystals, USB, earlier sessions) → 73 (3V3_MCU, 5V_SYS, 10V_RAW) → 71 (SPI4) → 67 (U303) → 62 (batch) → 61 (VBUS).

## 4. What did not help

- Allowing more vias per net (up to 6) and vias in the net's own pads: 3 of 52 opens routed in a what-if, all three needing a via in a pad.
- Allowing slow signals on the GND planes (In1/In4), with the keep-outs you specified: 0 of 52. A boxed-in pad has no via site, and a through-via needs the same room on every layer, so extra layers do not create escapes.
- Hand-patching one net at a time beyond about 61: each remaining open needs a neighbour moved first.

## 5. Autorouter trial (KiCadRoutingTools 0.22.1, the installed add-on)

- It works on `.kicad_pcb` files from the command line with KiCad's Python: `D:\kicad\bin\python.exe <plugin>\py_router\route.py in.kicad_pcb out.kicad_pcb --nets … --rip-existing-nets …`.
- Settings used: 0.15 track, 0.10 clearance, 0.40/0.20 via, 0.05 mm grid, In1/In4 forbidden (`--layer-costs 1 -1 2 2 -1 1`), `--escalation off`, `--no-fix-drc-settings`, `--keep-input-copper`, edge 0.5 mm. Exact command: `work-files/autoroute/run1_cmd.json`; log: `work-files/autoroute/run1.log`.
- One run over 38 signal nets took about 35 minutes. It **connected 16 nets** (BUZZER, FDCAN1_TX, I2C1_SCL, I2C2_SDA, BUZZ_NEG, CANH, BOOT0, SWCLK, SPI3_SCK, HEAT_DRAIN, UART1_RX, UART2_RX, UART2_TX, UART4_RX, UART7_TX, CC1) by ripping and re-routing neighbours, but **broke 5** (FDCAN1_RX, BUZZ_GATE, M3, SPI1_MOSI, UART6_RX). Its own improvement gate rejected the run and wrote the input board back. Nothing reached the real board.
- This is the first method that showed a way below 61: rip-up and re-route is what the remaining nets need, and the tool does it with a restore when a re-route fails.
- Not yet verified on its output: KiCad DRC, the J401 peg holes, the 3 mm mounting-hole rule, the `.kicad_dru` width rules.

## 6. Recommended next steps (not started)

1. Use the prepared trial input `work-files/autoroute/H743_FC_work.kicad_pcb`: 1446 tracks and vias of protected nets are locked there (USB, crystals, IMU SPI/CS/INT, video, bucks, ADC, all power), and the mounting-hole keep-outs are drawn on User.2 (`--keepout`).
2. Run the autorouter **one net at a time**, chaining output to input, so the gate accepts or rejects each net separately instead of throwing away 16 gains for 5 losses. Start with the 16 nets it already connected.
3. After the chain: unlock the copper again, refill zones and save with KiCad, run native DRC with parity and `fc_check.py`, and only then copy the result over the real board (keep the checkpoint).
4. Power nets (5V_BEC, VBAT_PAD, 5V_AUX, 3V3_*) afterwards, with `--power-nets` widths from the `.kicad_dru` rules.
5. VIDEO_IN last, by hand, with the video rules.
6. If it still ends above about 10, the remaining fix is the one in `ROUTING_BLOCKERS.csv`: re-plan the 10V_VTX / 10V_RAW trunks or move a part.

## 7. A better algorithm for a board like this

1. **Order of work:** via sites first. Before routing anything, reserve escape vias for every pad that will need one; via sites are the scarce resource, tracks are not.
2. **Power as planned pours and edge-hugging trunks**, never as 1 mm tracks straight through the signal field. The two Q302 trunks cost more opens than any other decision.
3. **Topological check per fan-out** (pin order at both ends) before geometric search.
4. **Negotiated rip-up and re-route** for signals (what the add-on does), with protected nets locked — not one-net-at-a-time patching.
5. **Exact verification and per-net regression check after every write**, with a backup to roll back to.
6. **Stitch vias last**, only into sites nothing else needs.

## 8. Files

- Board: `H743_FC.kicad_pcb` (61 open, verified). Rules: `H743_FC.kicad_pro` (hole clearance 0.20), `H743_FC.kicad_dru`.
- My helpers: `work-files/route_work/route_tools.py` (dump, exact check, `route3d` multi-layer search, save + DRC), `ks_dump.py`, `ks_write.py`.
- Autorouter trial folder: `work-files/autoroute/`.
