# H743_FC — current placement and routing constraints

**PLACEMENT FROZEN — 2026-11-25**

**Board SHA-256:** `e0d76d4d5b6108f9536acce3fccf9af7837deb088662d7b45b44eb4b87c61335`. Placement remains frozen. The board now has partial routing; the current measurements and outstanding connections are in the ROUTING section. Not ready for fabrication.

## Geometry and locked interfaces

36 × 36 mm, R3 corners; four 4 mm grommet bores on a centred 30.5 mm square. Grommet keep-out diameter 6.5 mm, no notches. Six layers, nominal 1.6 mm: F signal, L2 GND, L3 signal, L4 split power, L5 GND, B signal. The saved dielectric stack must be confirmed against the JLC06161H-2116 production build before impedance sign-off.

MCU and external pin assignments are locked. U101: (11.480, 14.810) mm, 90.0°, F. OSD stays on F.Cu. U204: (16.440, 16.550) mm, 180.0°, B; U205: (22.073, 17.520) mm, 0.0°, F. Board rotations are placement data, **not firmware-axis constants**. Establish driver axis remapping with pin-1 drawings and a six-orientation bench test.

The 46 uniform 1.5 × 2 mm external contacts remain in their original top-side positions. JST-SH and all-SMT USB-C remain on the underside; main BAT+ and GND each have two parallel pads. J605: two 10 V and two GND contacts; nominal 1 A per SH contact, not a guarantee of equal sharing. For sustained VTX loads above 1.5 A use the 10 V solder pad. J601 was retained at [14.0, 32.725] mm: explored slides did not yield a validated stronger board. The PCB has no silkscreen text; the separate top-view pad card includes a true underside SWD inset.

**Courtyard fill, fitted population including copper contacts:** front 68.70%, back 73.18%. Including DNP lands: front 70.44%, back 76.85%. Denominator 1118.16 mm² per face: rounded board inset 0.50 mm, less the four grommet exclusions clipped to that inset. Numerators sum native courtyards on each face (excluding the four holes). This is an area budget, not a routability proof.

## Power and clock placement

U301: (11.680, 26.260) mm, 0.0°, B; L301: (8.559, 25.885) mm, -90.0°, B. U302: (18.020, 27.580) mm, -90.0°, B; L302: (22.200, 26.240) mm, 0.0°, B.

The unchanged corrected checker was run on the saved board. All ten specified capacitor placements passed: C209 0.96 mm, C210 0.65 mm, C213 0.61 mm, C302 1.61 mm, C303 0.84 mm, C314 0.63 mm, C315 2.15 mm, C331 1.46 mm, C504 0.98 mm, C508 1.35 mm. C302 is on F.Cu opposite U301, with two 0.20 mm drill / 0.40 mm diameter vias within its VIN pad and two within its GND pad. C310 stays on the same face as U302. Both switch-node tests, both IMU centre tests and all 20 keep-out tests pass. The main MCU, external connectors and edge contacts did not move. The ICs, inductors and switch nodes remain on the bottom; the allowed opposite-face exception is for the bulk input capacitor, not SW copper.

Freeze acceptance: **66/68 capacitor checks; TOTAL: 101/126 pass, 25 fail**. The two formally failing cap gaps are the accepted near-misses C306 → L301.2 (3.40 mm, limit 3 mm) and C503 → U502.21 (1.53 mm, limit 1 mm). The other 23 fails are previously accepted MCU-net distances. The checker therefore returns exit 1; placement freeze does not imply all-rule acceptance or fabrication readiness. C302 vias were checked independently from the native pad geometry because the checker scores projected distance but does not count access vias.

IMU change: U204 is now on the underside at 180°, and U205 is on the top at 0°. Do not reuse either previous driver alignment without a pin-1/axis review and physical six-orientation bench test. Rerun sensor-alignment and bring-up checks before flight.

## Routing requirements — future work only

- Place short, wide B.Cu connections from each buck input capacitor directly to VIN/PGND. Close each high-di/dt loop locally; minimize SW copper between IC and inductor. No switching copper under the MCU, either IMU, feedback divider or crystal. Connect C302 using its paired VIN and paired ground vias. Verify the routed loop, solid ground return and filled/capped via-in-pad fabrication process; a passing projected gap is not a routed-loop measurement.
- Give each IMU regulator its own 5V_SYS feed and each decoupler an adjacent plane-return via. Verify capped/plugged via-in-pad requirements before assembly. No unrelated signals underneath the IMUs. Do not interpret placement vias as completed pin connections.
- USB D+/D−: fab-confirmed 90 Ω differential geometry over continuous ground, minimal deviation and no routes under IMUs or bucks. Connector orientation/ESD placement, return continuity and pair matching must be checked after routing.
- VIDEO_IN/OUT: fab-confirmed 75 Ω single-ended inner-layer geometry. Use L3 over continuous L2 GND and reserve a grounded L4 corridor below the video route; do not cross an L4 power split. Route away from SW/inductors, minimize transitions and add a nearby return via at unavoidable transitions.
- Keep each Y501 oscillator trace ≤ 2 mm by copper; provide a grounded guard and keep unrelated signals out below it. Also keep HSE wiring and its ground return short. A passing load-cap gap alone does not establish oscillator startup margin.
- Wide VBAT/5V_BEC/10V_VTX conductors or pours, ≥ 0.8 mm where tracks are used. 5V_SYS/3V3 ≥ 0.4 mm; nominal signals 0.15 mm; through vias nominal 0.40/0.20 mm. Review thermal return, stitching, current handling and mask/drill requirements before generating any order files.

## Verification boundaries

Native ERC: 0 errors, 0 warnings, all six children loaded. Native schematic/PCB parity: 0 differences. PCB DRC: 326 unconnected items; zero DRC errors (J401 peg-to-ground-land clearance 0.285 mm nominal, 0.25 mm required); no non-mirrored back-side text warnings. Remaining library-footprint warnings include intentional project model and Fab-only artwork changes. CAD checks do not establish flight safety, current capacity, temperature or USB/analog signal integrity.

The read-only geometry exporter adapts the geometry stage of [STM32 Digital Twin](https://github.com/CK20000/STM32-Digital-Twin-Project-Status-Architecture) to H743 project paths, rails, board-local coordinates and fitted/DNP populations. No F4 PLC firmware, live Renode telemetry, ngspice power predictions or trace-resistance results were assumed or executed for this unrouted PCB.

## J401 peg clearance — local footprint revision, 2026-11-25

J401 retains the GCT USB4110-GF-A and its frozen B.Cu mounting position. The project library footprint is `H743_parts:USB_C_GCT_USB4110_PegRelief`. A local copper relief on the peg-facing corner of each shared outer ground land (A1/B12 and A12/B1) preserves the original land envelope, nominal contact centre, hole drill and hole positions. B.Mask and B.Paste follow the revised land outlines. Native geometry check: minimum copper-to-peg clearance 0.28495 mm; approximately 97.0% of original roundrect land area retained. The 0.25 mm board rule was not weakened or excluded. All other pads, the four SMT shell joint locations, board outline and connector model are unchanged. This profile is a project-specific deviation from the manufacturer's recommended land shape, not a GCT-qualified revision. Check the two ground-tail solder joints and stencil in assembly DFM/first article before a production order. The board can now proceed to routing; DRC error count 0, warnings 173, unconnected items 326 and parity issues 0.

## Historical routing preflight — superseded by revised constraints

**No routing stage was started.** Saved board SHA-256 `8b8ea447d28bc7726f572592025a231651d3f04026c169c6ea3167195d134412` matches the pre-routing archive byte for byte. The live PCB editor had unsaved changes; these were not incorporated, discarded or overwritten. No footprint, schematic, rule, keep-out, via, fill or copper was edited. This was a constraint preflight on the earlier revision, not a route or a fabrication release.

**Stack read from the saved board.** Nominal 1.6 mm; L1/L6 copper 0.0350 mm, L2–L5 copper 0.0152 mm. Dielectrics from top to bottom (thickness mm / relative permittivity): L1–L2 0.2234 / 4.25 (2116 + 2313 prepreg); L2–L3 0.3000 / 4.30 (FR4 core); L3–L4 0.4168 / 4.40 (7628 + 7628 prepreg); L4–L5 0.3000 / 4.30 (FR4 core); L5–L6 0.2234 / 4.25 (2313 + 2116 prepreg). All dielectric entries specify loss tangent 0.02. Both masks are modelled as 0.010 mm; no mask permittivity is specified in the PCB. The file does not certify the exact fabrication stack variant or finished etch geometry.

**Layers and impedance.** Existing GND zones: L1, L2, L3, L5 and L6. L4 has split VBAT, 5V_BEC, 5V_SYS, 10V_VTX and 3V3_MCU power zones; there is no named L4 GND corridor beneath the intended L3 video route. L2/L5 contain no signal tracks. For a restart preserve their continuous references; coordinate the L4 ground corridor before assigning a 75 Ω geometry. The 90 Ω USB and 75 Ω video geometries **were not selected or used**. The saved USB rule's preferred 0.30 mm width and 0.18 mm gap are preferences, not evidence of impedance. Obtain the stack-specific outer differential and inner single-ended geometries from the fabricator (distinguish the signal-to-reference separations and the actual L4 reference; account for mask and finished copper profile). Native custom rules specify 0.10 mm minimum track/clearance, 0.40 mm via diameter and 0.20 mm drill; 130 existing vias use that size. The general settings specify 0.10 mm minimum annulus and 0.50 mm copper-to-edge. No dimensions were reduced.

**Physical impossibility with frozen placement.** These are straight-line *lower bounds* between actual KiCad pad-copper polygons, not centre-to-centre or Manhattan lengths. The polygons were generated with a 0.001 mm outside approximation, so they do not overstate the obstruction. Pad-to-pad copper cannot be shorter than these bounds; bends, guards and matching cannot help.

| Net | Ends | Minimum possible mm | Against 2 mm maximum |
|---|---|---:|---|
| `/MCU/HSE_IN` | U101.12 → Y101.1 | 0.764 | not ruled out by this bound |
| `/MCU/HSE_OUT` | U101.13 → Y101.3 | 3.266 | blocked |
| `/Memory_OSD/OSD_XIN` | U502.5 → Y501.1 | 7.407 | blocked |
| `/Memory_OSD/OSD_XFB` | U502.6 → Y501.3 | 9.141 | blocked |

The fixed SW land at L301.1 also puts **the entirety** of U101.9 (`/IMU1_CS`) within 2.361 mm in projection, U101.7 (`/IMU2_CS`) within 2.350 mm, and U101.12 (`/MCU/HSE_IN`) within 2.906 mm. At U301.3, the complete Y101.1 HSE land is within 1.729 mm, and the complete U101.15/U101.16 ADC lands are within 3.473/3.721 mm, respectively. No choice of breakout direction gives these endpoints 8 mm clearance. The SPI1 MCU and IMU1 surface pads are on opposite faces (U101 top, U204 bottom); a strictly single-layer end-to-end SPI1 route is impossible. C302 is an intentional opposite-face bulk capacitor with two properly netted vias per pad; C303 is the bottom-side local 100 nF. C310 is bottom-side with U302.

**Verification on saved bytes.** ERC 0 errors/0 warnings; PCB DRC 0 errors/173 warnings; 326 unconnected items; parity 0. Warnings: 154 onboard footprints differ from their library masters, 16 dangling vias, 3 isolated copper findings. Of the footprint mismatches, 73 are capacitors and 42 resistors. For example R502 and C501 have two former silkscreen segments moved to Fab; some other instances also have project model/mark changes. Native DRC reports a whole-footprint comparison, not 154 electrical failures. No warning was excluded or repaired during this preflight. Placement checker: 101/126 total and 66/68 caps, unchanged.

**Deliverable state.** Zero routed tracks. USB length/skew, video lengths, crystal trace lengths, SW trace lengths and enclosed buck loop areas are **not available on an unrouted board**. No routing rule was waived. To proceed, approve a placement revision or explicit net-specific routing exceptions for the conflicting clocks, SW endpoint keep-outs and SPI1 transition, and confirm controlled-impedance geometry against the selected production stack. Preserve the user's unsaved editor state before any file writer is allowed.

## ROUTING — revised rules, saved partial routing

**INCOMPLETE — do not fabricate, power or flight-test this routing.** All four stages were attempted and saved, but not all connections or sensitive-route requirements were met. Date: 2026-11-25T18:43+00:00.

**Source integrity.** Backup `_archive/pre_routing/H743_FC.kicad_pcb`; selected board SHA-256 `e0d76d4d5b6108f9536acce3fccf9af7837deb088662d7b45b44eb4b87c61335`. Re-read the saved PCB: all 212 footprint sides, rotations, XY positions, pad coordinates, numbers and nets are unchanged. No schematic, footprint or DRC exclusion edits. `1214` track segments and `319` through vias, all 0.40/0.20 mm. The unchanged placement checker is 101/126, caps 66/68.

**Stage results (native unconnected count).** Start 326; bottom buck/ground and rail routing 183; sensitive signals 159; general routing 124; final cleanup/negotiated repair 89. The last two higher-congestion rip-up trials did not outperform the retained checkpoint and were rolled back. Native final DRC: 0 rule errors, 89 unconnected items, 0 parity issues. ERC: 0 errors, 0 warnings. There are no remaining native track/via-dangling, isolated copper, silk overlap/over-copper or text-height findings. There are no silkscreen text labels; graphical orientation marks remain.

**Layer use.** No signal tracks or slots were added on L2 or L5; both are filled GND planes with normal antipads and mounting exclusions. L1/L6 carry parts, routes, local power copper and GND fill. L3 carries signals and power joins in addition to ground fill; L4 carries signals between remaining rail regions. The original regional 5V_SYS and 10V_VTX L4 fills were entirely floating, so they were removed rather than hiding isolated copper. Other active splits and connected rail pours were retained. Local high-current fanouts use nominal 1 mm tracks or clearance-shaped solid pours with narrower pad-entry throats. 5V_SYS, MCU/sensor supplies and auxiliary logic rails used 0.4 mm nominal under the controller-only load assumption. Tiny sensor-pin branches and cap returns do not have the ampacity of a 1 mm bus; no validated full-load power/thermal result is available. The motors draw directly from the external ESC, not this board.

**USB calculation and implementation.** Outer-layer edge-coupled microstrip, IPC-2141 nominal approximation: \(Z_0=87\ln[5.98h/(0.8w+t)]/\sqrt{\epsilon_r+1.41}\), \(Z_{diff}=2Z_0[1-0.48e^{-0.96s/h}]\). From the saved stack: h=0.2234 mm, εr=4.25, t=0.035 mm. At w=0.30 mm and edge gap s=0.18 mm the estimate is 90.00 Ω. This nominal formula neglects mask and finished etch variation. It is **not** the impedance of the retained USB route: a legal coupled L1/L6 spine with the frozen escapes was not obtained. Separate L3 bridge sections and short narrow breakouts were used. ESD-output→MCU in-plane paths: D+ 31.745 mm, D− 40.169 mm, skew 8.424 mm versus 0.30 mm target. J401 D− reversible-contact/ESD input is not fully joined; an end-to-end 90 Ω/no-stub USB path is NOT claimed.

**Clocks.** HSE_IN U101.12→Y101.1 is 0.857 mm; HSE_OUT U101.13→Y101.3 remains open. A competing ADC access via and the opposite HSE leg blocked the available same-face corridor; the via was retained and no oscillator via was substituted. OSD_XIN U502.5→Y501.1 is 10.045 mm and OSD_XFB U502.6→Y501.3 is 10.168 mm; skew 0.123 mm. Both OSD legs are F.Cu/no-via but slightly exceed 10 mm. Pours provide local ground, not a proven continuous two-sided guard. These are surviving minimum connected track-centreline paths, not the sum of all copper on a branched net.

**Video.** Video sections were laid on L1/L6 with at least 0.15 mm trace width; no L3 video trace is present, so no L4 video corridor was assumed. J605.6→C508.1 and C508.2→U502.22 are incomplete. U502.26→C509.1 is 0.600 mm; C509.2→R507.1 remains open; R507.2→J605.5 is 8.587 mm. One surviving branch violates the three-width neighbour spacing. U503 is a digital SPI MISO buffer, not an analog video-output stage. Full input and output path lengths are therefore undefined.

**Buck copper.** B.Cu solid SW pours, no SW vias. Shortest straight adjacent pad-edge spans through the saved filled copper: U301→L301 1.036 mm and U302→L302 0.880 mm. SW pour areas are 4.963 and 5.351 mm² respectively, **not** commutation-loop areas. Same-face local input capacitor C303 / C311 goes to the respective VIN region; opposite-side C302 access is preserved. VIN–100 nF–PGND land-centre quadrilateral projections are 2.504 and 1.196 mm², respectively. Actual loop area is unverified: current divides in the local pours and plane/via returns, and power/control connections remain open.

**Other exceptions.** Unresolved pad escapes, crowded via fields, current-width power corridors and occupied channels were the dominant blockers. Some individual SPI/USB/general transitions exceed the requested via budget, and not all layer transitions have adjacent ground stitching. Seven signal nets exceed two through vias across their branches: /CAN_STB (3), /CURR_ADC (3), /FLASH_CS (3), /I2C2_SCL (3), /M3 (3), /UART1_TX (3), /VBAT_ADC (4). There are 83 non-GND vias without a ground via within the 1.05 mm adjacent-stitch audit radius, five capacitor ground pads without a via within 0.5 mm, ten foreign-signal courtyard projections, four bottom SW-proximity segments, and one video-neighbour spacing violation. The projected-area audit includes short forced escapes and conservative courtyard extents rather than silicon boundaries. Ground cap-return tracks may be 0.30 mm locally; reduced signal escapes, sensitive-region crossings and any via-in-pad manufacturing requirements are itemized in the deviation ledger. IMU SPI buses have open members; neither within-5-mm bus matching nor a no-stub topology is established. Do not treat plane fill alone as proof of a dedicated cap-to-IC path. 14 perimeter GND stitches were added initially; the approximately 3 mm pitch was interrupted by connector bodies, their copper, holes and keep-outs. High-current parallel via capacity and shortest-path return continuity have not been qualified.

**Library warnings.** All 154 remaining rule findings are library-footprint mismatch warnings, unchanged in nature: locally altered assembly/Fab/silk or project model references differ from installed library masters. For R502/C501, for example, two stock silk strokes are Fab art on the board. The warning is a whole-footprint comparison, not evidence of 154 electrical shorts; no library footprint or original board instance was edited during routing.

**Full measured handoff.** `validation/ROUTING_DEVIATIONS.csv` lists every native open item pair, plus measured width, via, clearance and sensitive-area exceptions with references/XY. `validation/ROUTING_LENGTHS.csv` gives the point-to-point measurement endpoints; OPEN means a length cannot be certified. Values exclude via barrel length and travel within one solder land. The native DRC report is the authoritative connectivity result. Net groups still open: /3V3_MCU (1), /5V_BEC (5), /BUZZER (1), /CAN_STB (1), /FDCAN1_TX (1), /GND (4), /I2C1_SCL (4), /I2C1_SDA (4), /I2C2_SDA (3), /IMU2_CS (1), /IMU_HEAT_PWM (1), /IO/BUZZ_NEG (1), /IO/CANH (1), /IO/CANL (1), /IO/ESC_SENSE_ISO (1), /IO/ESC_VBAT (2), /IO/STRIP_DATA (1), /LED_STRIP (1), /M1 (1), /M2 (1), /M4 (1), /M5 (1), /M6 (1), /MCU/BOOT0 (2), /MCU/HSE_OUT (1), /MCU/LED1 (1), /MCU/NRST (1), /MCU/SWCLK (1), /MCU/SWDIO (1), /Memory_OSD/NAND_HOLD (1), /Memory_OSD/OSD_MISO_5V (1), /Memory_OSD/OSD_VIN (1), /Memory_OSD/VIDEO_AC (1), /OSD_CS (2), /PINIO1 (1), /Power/10V_RAW (1), /Power/5V_AUX (1), /Power/BUCK1_BOOT (1), /Power/VTX_GATE (1), /SPI1_MISO (1), /SPI1_MOSI (1), /SPI1_SCK (1), /SPI2_MISO (1), /SPI2_MOSI (1), /SPI2_SCK (1), /SPI3_SCK (1), /SPI4_MOSI (1), /SPI4_SCK (1), /Sensors/3V3_IMU1 (1), /Sensors/HEAT_DRAIN (1), /Sensors/HEAT_GATE (2), /UART1_RX (1), /UART2_RX (2), /UART2_TX (2), /UART3_RX (2), /UART4_RX (1), /UART4_TX (1), /UART7_RX (1), /UART7_TX (1), /UART8_TX (1), /USB_C/CC1 (1), /USB_C/VBUS_RAW (1), /USB_DM (2), /VBAT_PAD (1), /VBUS (1), /VIDEO_IN (1).

### Session 2026-11-26 — rule change and results

- **Deliberate deviation: hole-to-copper clearance 0.25 mm → 0.20 mm** (board setup, `min_hole_clearance`). Verified against JLCPCB 6-layer capabilities (via hole to track 0.2 mm). Every other rule unchanged; no DRC exclusions added; J401 peg relief untouched.
- SPI4 to U205 completed without moving the 10V_VTX trunk: MOSI and IMU2_INT on the top layer through the via slot east of the MCU; SCK and MISO on L4 round the trunk end (SCK 0.10 mm neck between the OSD_CS and STRIP_BUF vias); IMU2_INT hops on L3 to a via in U205 pad 4; MISO via in pad 1; SCK via under U205. I2C1_SCL on L4 jogged 0.48 mm west so the L4 3V3_MCU pour still links the LDO side to the rest.
- U303: M4 and VBAT_ADC moved to inner layers past U303; 5V_AUX pins 2/7 and C322 joined; orphan VBAT_ADC copper removed. 5V_AUX from U303 to C323/U304 is still open.
- Also closed: I2C1_SDA (J602 ↔ TP610), UART4_TX, one 5V_BEC link, two VBAT_PAD links, VBUS at U-pad 1.
- State: 61 open connections (48 nets), 0 DRC rule errors, parity 0, fc_check 101/126. Remaining nets and blockers: `validation/ROUTING_BLOCKERS.csv`.

## BLOCK STATUS (placement + routing v2, started 2026-11-26)

Overall progress: 96 % (8-layer board; 23 connections open on 17 nets, 0 DRC errors, parity 0; not frozen).

Working board restarted from `_archive/pre_routing/`; the 61-open board is in `_archive/routed_61_open/`. Hole-to-copper rule 0.20 mm.

| Block | State | Result |
|---|---|---|
| 0 Archive and strip | done | 212 footprints, 0 tracks, 130 placement vias, 0 DRC errors, 326 open |
| 1 Layer plan | done, locked | GND planes on In1/In4, GND pours top/bottom/L3. L4 regions (mm²): 5V_BEC 355, 3V3_MCU 249, 5V_SYS 160, VBAT 104, 10V_VTX 40, 10V_RAW 22. PROVISIONAL: drawn for buck 2 at the bottom-left, which is not placed yet. Archive: `_archive/block_1/` |
| 2 MCU + edge pad + JST fan-out | done, locked | 170 pads; vias and stubs in place. Archive: `_archive/block_2/` |
| 3 Feasibility gate | passed, done | Gate fixes applied (below). 0 DRC errors, parity 0, 299 open, fc_check 101/126 (caps 66/68, buck 2/2, IMU 2/2, keep-out 20/20). Archive: `_archive/block_3/` |
| 4 Bucks | done, locked 2026-11-26 | Fix A, no part moved. In3 regions redrawn: six rails, one contiguous piece each, zone min width 0.8 mm (10V_RAW, 10V_VTX, VBAT, 5V_BEC) and 0.4 mm (5V_SYS, 3V3_MCU). 10V_RAW column 21.1 mm x 1.5 mm; 10V_VTX strip 22.1 mm (>= 1.0 mm) + L3 jumper 5.2 mm x 1.0 mm. Both bucks: VIN, SW and output pours on the bottom, vias into the regions, BOOT/RT/FB routed (FB and RT of buck 2 on L3). 0 DRC errors, parity 0, 267 open, fc_check 101/126 (caps 66/68, buck 2/2, IMU 2/2, keep-out 20/20). Archive: `_archive/block_4/`. Left for block 5: D301, R313, R603 (VBAT), R312 (10V_RAW). Deviations in `validation/ROUTING_DEVIATIONS.csv` (class 'Block 4'). |
| 5 Power parts | done, locked 2026-11-26 | Buck 2 feedback fixed by MOVING the divider (not guarded): R306 -> (152.04, 108.95), R307 -> (151.04, 109.95), rot 90, 5.9 mm from the FB pin; FB net 10.8 mm (was ~22), RT 8.1 mm (was 10.7). All of VBAT, 10V_RAW, 5V_SYS, 5V_BEC, 5V_AUX, EXT_5V, VBUS, VBUS_RAW, VTX_CTL/GATE/PULL and 3V3_BARO are fully connected; U305 output has its region via; LDO outputs reach IMU1 (C209) and IMU2. EXT_5V In2 run widened to 0.6 mm; 5V_AUX stays 0.4 mm. 0 DRC errors, parity 0, 188 open, fc_check 101/126. Six In3 regions still one piece each. Archive: `_archive/block_5/`. Left for block 7: 5 pin-level IMU supply connections. Block-4/5 local pours are named Local_* (router treats them as fixed copper). |
| 6 Crystal + USB | done, locked 2026-11-26 | Y101: HSE_IN 1.25 mm, HSE_OUT 4.5 mm, both on F.Cu, no vias, top GND pour both sides (HSE_OUT runs under the crystal body between pads 1 and 4). USB full speed: J401 -> U401 -> MCU, DM about 42.9 mm, DP about 44.6 mm, skew about 1.7 mm, 2 vias per line, 39 mm on In2 under the In1 GND plane, side by side on 60 % of the run. CC1, CC2 routed. 0 DRC errors, parity 0, 174 open, fc_check 101/126. Archive: `_archive/block_6/`. |
| 7 IMUs + barometers | done, locked 2026-11-26 | IMU1 (SPI1, CS, INT, supply), IMU2 (SPI4, CS, INT, supply) and both barometers (I2C2) fully connected. R201 moved to (141.25, 106.50) and R202 to (158.50, 103.75) so their CS pull-ups could connect. EXT_5V rerouted clear of IMU2. 0 DRC errors, parity 0, 151 open, fc_check 101/126. Archive: `_archive/block_7/`. Deviations: class 'Block 7' in `validation/ROUTING_DEVIATIONS.csv`. |
| 8–10 | not started | 8 OSD | done, locked 2026-11-26 | Y501 turned 180 deg, legs on F.Cu without vias (XIN 10.65 mm, XFB 9.92 mm). EXT_5V moved out of the MCU-U502 gap: still on L3 but east of U502 (61.3 mm at 0.4 mm, 4 vias, one 7.3 mm top-layer hop); an In3 strip was tried first and rejected because it cuts the east half of the 5V_BEC region off. OSD_CS 23.8 mm (with R505 branch), SPI2_MOSI 12.2 mm, SPI2_SCK 25.0 mm, SPI2_MISO 45.7 mm, OSD_MISO_5V 20.2 mm; IMU2_CS 30.5 mm, 3 vias (pull-up branch crosses under the crystal legs on the bottom, 0.78 mm of it at 0.10 mm); VTX_GATE 7.0 mm on the bottom, no vias; VBUS 17.5 mm at 0.3 mm; U602/C603 5V feed 13.4 mm (bottom 9.9 mm at 0.10-0.20 mm as zone strips + L3 3.5 mm at 0.4 mm); GND via (158.1,105.3) for J401 A1/B12. Video: VIDEO_IN 66.9 mm (6 vias on the net, 3 on the long path), VIDEO_AC 63.4 mm (5 vias), VIDEO_OUT 8.7 mm, all 0.15 mm, >= 1 mm from SW nodes and inductors; spacing to other signals 0.13-0.45 mm. Parts moved: R312 -> (153.6,100.6), R207 -> (144.0,94.4) rot 90. 0 DRC errors, parity 0, 129 open, fc_check 101/126. Archive: `_archive/block_8/`. |
| 9 remaining signals | PARTIAL, stopped 2026-11-26 | 50 of 129 connections routed in two passes (shortest first). 79 connections on 55 nets are still open (12 <= 3.5 mm, 30 of 3.5-12 mm, 37 > 12 mm; list in `validation/OPEN_NETS_block9.csv`). Evidence: a further full pass on F/L3/B with up to 4 vias routed nothing; L2/L5 hops for slow nets under the 3 mm rule routed 0 of 25, and 3 of 28 even with the video/USB track distance cut to 0.6 mm, so the limit is boxed-in pads and saturated outer layers round the MCU, not the plane rule. UART1_RX fan-out via (163.2,98.5) removed. Archive: `_archive/block_9_partial/`. |
| 10 clean-up | done on the partial board 2026-11-26 | 0 DRC errors, parity 0, ERC 0, no isolated copper, six In3 rails one piece each, fc_check 101/126. Removed one dead-end VIDEO_AC stub and one duplicate RX3_PAD via. Left: 68 via_dangling warnings (fan-out vias of the open nets) and 1 silk_over_copper (B.Silkscreen circle at (152.35,109.77), footprint graphic). Board is NOT frozen: 79 connections open. |
- U206, C212, C213 moved 1.5 mm right; MCU pins 72–74 and TP605 re-fanned. SWDIO now has a via.
- TP601: top-layer 5V_BEC pour to J604 pin 1's via (no new via).
- TP629 and TP616: DEVIATION from the decision. J608 and J605 are on the bottom and the MCU pin column sits between, so no top-layer link exists. Each has a new via touching the pad edge, hole 0.05 mm outside the pad.
- J605 pin 7: DEVIATION. U203 was not moved (it collides with C218, and C203 belongs to U202). The pad is joined on the bottom layer to TP617's existing UART5_TX via (4.3 mm).
- TP101: 0.25 mm escape, drawn as a pour so the 0.4 mm track rule is not broken. Accepted deviation.
- MCU pin 74 (GND) and pin 19 (GND) rely on the top GND pour; no via of their own.

## Routing resume point

2026-11-27: board converted to 8 copper layers (F / In1 GND / In2 sig / In3 power / In4 sig / In5 sig / In6 GND / B; GND plane moved In4 -> In6). Blocks 8/9 re-routed in the new order, then KiCadRoutingTools 0.22.1 run C adopted (layers F,In2,In4,In5,B costs 3/2/1/1/3, grid 0.05, via cost 25, max-ripup 6, track 0.15, clearance 0.10, via 0.4/0.2, supply nets excluded, temporary keep-outs over Local_* pours and narrow In3 areas). Stage krt_gnd_fix: 0 DRC errors, 23 open, 5 via-in-pads (work-files/route_work/via_in_pad.json). The rest are reported 'boxed_in_static' by the tool. Work files: work-files/autoroute/. SHA-256 `0759b0ae6d34166a200cad8d9345fc33a0af6d1d48abc195145b2499c2135fc8`.


## POWER REGIONS — In3 re-shaped by optimiser, 2026-11-27

Board: `H743_FC_manual_routing/H743_FC.kicad_pcb` (the copy with the manual routing of 2026-11-27). Backup before this work:
`_archive/before_power_opt/H743_FC.kicad_pcb`.

**Method: grid region-growing with rip-up local search** (scripts in `work-files/power_opt/`: `po_regions.py`,
`po_negotiate.py`, `po_search.py`). A genetic algorithm or annealing was not used: on a 0.1 mm grid almost every random
change breaks "one piece" or the neck rule, so they converge badly. Negotiated congestion (PathFinder) was tried first and
did not converge (16 rail pairs still clashing after 40 rounds), which shows the real limit: the rails cross each other
and one layer cannot hold all of them.

1. Grid 0.1 mm over In3; keep-outs rasterised at 0.02 mm (board edge 0.5 mm, 3.0 mm round the M3 centres, other-net
   via antipads 0.30 mm).
2. Each rail is routed as a minimum-width tree that joins its vias (Prim/Dijkstra on the free-distance field), started
   inside the old regions so that no via that was covered is lost; then extended to the vias the old regions missed,
   with branch rip-up moves.
3. Each branch is widened to twice the IPC-2221 inner-layer width for its current (20 K rise, 17.5 um copper assumed);
   contested space is split by a weighted Voronoi rule with a 0.2 mm gap.
4. Outlines are smoothed (Gaussian contour, 0.02 mm simplification) and written as the six `L4_*` zones with
   priorities VBAT 6, 5V_BEC 5, 10V_RAW 4, 10V_VTX 3, 5V_SYS 2, 3V3_MCU 1. All figures below are from KiCad's own fill.

**Fitness (minimised):** current-weighted voltage drop from a resistor-grid solve (0.98 mOhm/sq) + 0.02 x area (mm2)
+ 2 x area under the switch nodes + 0.5 x other-net vias punched through + 1000 x uncovered vias (each weighted
1 + 20 x its amps), plus a heavy charge for any pad group the region does not reach.
Assumed loads: VBAT 3 A, 5V_BEC 3 A, 10V_RAW 1.2 A, 10V_VTX 1.2 A, 5V_SYS 0.8 A, 3V3_MCU 0.5 A (not measured).

| Rail | Amps | Vias covered before | now | Area before (mm2) | now | Neck before (mm) | now | Worst drop before (mV, model) | now |
|---|---|---|---|---|---|---|---|---|---|
| 5V_BEC | 3.0 | 14/18 | 18/18 | 372.4 | 261.2 | 0.5 | 0.64 | 55.51 | 67.0 |
| 3V3_MCU | 0.5 | 11/27 | 17/28 | 145.8 | 42.9 | 0.41 | 0.42 | 2.25 | 10.02 |
| 5V_SYS | 0.8 | 11/13 | 14/15 | 91.1 | 45.8 | 0.45 | 0.4 | 11.37 | 23.37 |
| VBAT_PAD | 3.0 | 10/11 | 10/11 | 146.5 | 79.9 | 0.98 | 0.98 | 13.69 | 21.96 |
| 10V_VTX | 1.2 | 4/6 | 4/6 | 38.5 | 46.5 | 0.43 | 0.63 | 19.37 | 15.87 |
| 10V_RAW | 1.2 | 4/6 | 5/6 | 70.4 | 59.7 | 0.95 | 0.95 | 21.59 | 17.8 |

- Total: **68 of 84 power vias inside their region** (was 54 of 81); rail copper **536 mm2 = 42 %** of the layer (was 865 mm2, 67 %).
- Every rail is one piece. The drop figures are a model with assumed loads; trimming raised them on 5V_BEC, 5V_SYS,
  VBAT and 3V3_MCU (worst 67 mV at 3 A) and lowered them on both 10 V rails.
- **Neck rule not met in two places** (both are the only passage between two vias): 5V_BEC 0.64 mm at board-local
  (6.99, 4.04) between the BOOT0 via and a 3V3_MCU via; 10V_VTX 0.63 mm at (24.15, 15.93) between the
  STRIP_BUF via and a GND stitch via (was 0.43 mm). KiCad's zone minimum width does not prevent such short pinches.
- **16 vias still outside** (board-local mm): 3V3_MCU 11, 10V_VTX 2 (J605 and TP611/TP612, joined on the bottom layer),
  5V_SYS 1 (U203), 10V_RAW 1 (R306), VBAT 1 (R603, no room for 0.8 mm). They sit behind another rail and stay joined by
  tracks on other layers.
- 3V3_A and EXT_5V stay as tracks: each fits on In3 alone, but with the six rails in place only one via of each
  can be reached.
- Step 1 removed 7 leftover stub tracks (the earlier pass had removed 15 stray and 3 duplicate vias). Step 2 added
  2 vias (for C504.1 and C203.1); 17 power pads have no legal via site within 1.6 mm and stay on their existing copper.
  Step 4 removed 49 inner-layer power tracks (40 mm) and 7 link pours that the regions replace.
- In4 now has less reference copper above it where In3 was trimmed; the tracks there are slow signals.

## ROUTING — path first, room second, 2026-11-27

For each open connection: a zero-width line is searched across F, In2, In3 (gaps), In4, In5 and B (0.025 mm grid for
short gaps, 0.05 mm for long ones), then the neighbouring tracks are nudged sideways by relaxation until the line has
its width plus 0.1 mm each side; vias may shift up to 0.5 mm. Each result is kept only when KiCad's DRC is clean, no
net lost a connection and every rail is still one piece (`work-files/power_opt/po_push.py`).

| Net | Result | New vias | Tracks nudged | Largest shift (mm) |
|---|---|---|---|---|
| NRST | NRST 1.0 mm | 0 | none | 0.0 |
| 3V3_A | /MCU/3V3_A 1.22 mm, 1.4 mm of track at 0.4 | 0 | M2 | 0.006 |
| 3V3_MCU | 2.37 mm gap, 5.9 mm laid at 0.4 | 1 | CAN_STB, I2C1_SCL, UART6_TX | 0.226 |
| ESC_SENSE_ISO | 12.15 mm gap, 23.0 mm laid at 0.15 | 1 | CURR_ADC, EXT_5V, 5V_AUX | 0.328 |
| BUZZ_GATE | 15.05 mm gap, 22.1 mm laid | 2 | FDCAN1_TX, I2C1_SDA, M1, UART7_RX | 0.028 |
| OSD_CS | 6.43 mm gap with a via nudge | 2 | GND, UART3_TX | 0.008 |

One GND via was moved 0.35 mm (to board-local (22.07, 10.22), now inside C505's GND pad) for OSD_CS, and one GND
stitch via 0.40 mm (to (29.94, 31.86)) to widen a 5V_BEC neck. No part was moved.

**Still open: 8 connections** (details and fixes in `validation/OPEN_CONNECTIONS.csv`):

| Net | Between | Gap (mm) | What blocks it |
|---|---|---|---|
| I2C1_SCL | U208.1 (bottom) to In2 track end | 1.5 | Pad 1 is fenced on the bottom by U208.16's via-in-pad (I2C1_SDA) and the 0.4 mm 3V3_MCU track round U208; a via in the pad is ruled out by the VIDEO_IN track on In4, 0.26 mm from the pad centre. Short of room by 0.16 mm. |
| 3V3_MCU | C602.1 (bottom) to 3V3 copper | 4.0 | C602 sits beside IMU1 (U204): every way out crosses SPI1/IMU1 copper or pads, and no via may go inside the IMU keep-out. |
| SPI2_MOSI | U502.9 to via beside the MCU | 7.7 | U502 pins 8-11 are fenced on the top layer by the crystal copper (OSD_XIN/XFB), U502's unused pads 7 and 12, C505 and MCU pins 49-51; no via fits in the pad. |
| OSD_CS | U502.8 to pad at (159.5, 104.5) | 9.3 | Short of room by 0.11 mm on In4 beside UART3_RX near (156.2, 93.7); the other lines pass between U502's fixed pads. |
| OSD_MISO_5V | U502.11 to pad at (156.0, 113.7) | 14.2 | U502.11 has no free way out: unused pad 12 on one side, the OSD_XFB crystal track 0.03 mm away on the other, and no via fits in the pad. |
| SWDIO | pad at (145.9, 109.2) to via at (137.6, 95.2) | 16.3 | A path exists only at 0.10 mm width for 10.5 mm in one stretch (limit is 2 mm), along the bottom past R201, C218 and the VIDEO_AC via. |
| BUZZER | R610.1 to track end | 21.2 | Short of room by 0.13 mm on In4 beside SWCLK near (137.6, 104.5) and by 0.12 mm near (149.3, 111.6). |
| EXT_5V | C321.1 / U303.6 to TP3 side via | 24.8 | A 0.3 mm link is short of room by 0.2 mm on In2 beside the 10V_RAW link and via at (152.4, 107.4); the other ways cross the IMU2 supply copper. |

State of the saved board on 2026-11-27: DRC 0 errors, schematic parity 0, ERC 0, 8 unconnected, fc_check 101/126
(buck 2/2, IMU 2/2, keep-out 20/20). Six escape vias remain on the nets that are still open (EXT_5V 2, SWDIO 2, BUZZER 1, SPI2_MOSI 1).


### Final pass, 2026-11-27 16:40
A last timed pass on the eight open connections (0.10 mm accepted for SWDIO, neighbours and vias allowed to move up to
0.5 mm) closed none: SWDIO at 0.10 mm is still short by 0.09 mm on In4 beside SWCLK at board-local (7.03, 17.50);
no free via position within 0.5 mm opened OSD_CS, EXT_5V, I2C1_SCL or BUZZER. Moving passives (approved up to 1 mm) was
not attempted: the nudging tool cannot move parts yet. The board stays at 8 open connections, DRC clean.

### Progress checkpoint, 2026-11-27 17:47 (saved on the master, stage s8_09)

State of `H743_FC.kicad_pcb`: DRC 0 errors, schematic parity 0, 5 connections open, fc_check 101/126 (buck 2/2, IMU 2/2, keep-out 20/20).

Closed since the "no time limit, finish all 8" instruction (8 open -> 5 open):

| Connection | How | Laid | Neighbours nudged (largest shift) |
|---|---|---|---|
| BUZZER | path first, room second | 29.0 mm at 0.15 mm, 3 vias | 3V3_MCU, BUZZ_NEG, ESC_VBAT, FDCAN1_TX, NRST, UART2_RX (0.42 mm) |
| SPI2_MOSI | path first, room second | 15.9 mm at 0.15 mm, 2 vias | I2C1_SCL, I2C1_SDA, LED_STRIP, SPI2_SCK, UART3_RX, UART3_TX, UART4_TX, VTX_GATE (0.29 mm) |
| 3V3_MCU to C602 | C602 turned 180 deg about its own centre, then a bottom-layer track to the 3V3_MCU via at (148.30, 107.33) | 5.0 mm at 0.4 mm, no new via | ESC_SENSE_ISO (0.04 mm) |

Part changes: C602 (100 nF, not fitted, belongs to the not-fitted CAN transceiver U601) is turned 180 deg in place; its centre did not move,
each pad moved 0.96 mm. Reason: with the 3V3 pad on the north side it was boxed in on the bottom layer by the IMU1 supply strip (west),
U201 (north) and C201 (east), and the MCU pin row on the top layer leaves no via site within 3.3 mm. Its GND pad now takes ground from
the bottom pour beside U201.

Still open: OSD_MISO_5V (U502.11 to U503.2), SWDIO, OSD_CS, I2C1_SCL, EXT_5V.

### Progress checkpoint, 2026-11-27 22:34 (saved on the master, stage s8_11)

State of `H743_FC.kicad_pcb`: DRC 0 errors, schematic parity 0, 3 connections open
(OSD_CS to R505.2, SWDIO to TP101.2, EXT_5V), fc_check TOTAL: 101/126 pass, 25 fail.

Closed since the previous checkpoint:

| Connection | How | Laid | What had to give way |
|---|---|---|---|
| OSD_MISO_5V (U502.11 to U503.2) | by hand | 28.3 mm, 3 vias; 1.3 mm of it at 0.10 mm on the top layer beside U503 pin 5 | SPI2_MOSI via moved 0.93 mm north, SPI2_SCK via 0.13 mm; 10V_RAW In2 link shifted 0.30 mm (0.8 mm wide kept) and its via at (154.0, 110.1) moved 0.17 mm south; CURR_ADC 0.49 mm, ESC_SENSE_ISO 0.49 mm, UART7_TX 0.35 mm; 5V_BEC region on In3 widened locally (+1.2 mm2) so its corridor stays 0.97 mm beside the new via at (153.5, 116.5) |
| I2C1_SCL to U208.1 (U208 not fitted) | by hand | 1.9 mm on the bottom, 1 via | the 0.4 mm 3V3_MCU bottom link round U208 pin 1 to C216.1 (not fitted) is replaced by a via in the C216.1 pad and 3.6 mm at 0.4 mm on In3 |

New deviations to carry into the final list: SPI2_MOSI via 0.12 mm from VIDEO_IN on In5 (inside the 3-track-width band);
OSD_MISO_5V via at (152.30, 114.75) is 0.56 mm from the buck-2 switch-node pad L302.1 on the bottom layer (rule 1 mm);
via in pad at C216.1; found while working: the ESC_SENSE_ISO bottom track laid earlier runs 1.8 mm between the pads of L302, 0.12 mm from that switch-node pad.

Not kept: SWDIO has a DRC-clean 24.8 mm route (7.4 mm at 0.10 mm), but its bottom-layer part cuts the GND pour between C328.2 and C112.2,
which is the only ground connection of C328.2 (no via site under the MCU pin row).
OSD_CS: every path needs a fourth via north of the U502 ground pad, where the UART4_TX, UART4_RX and UART3_RX vias already stand.

### Pad changes requested on 2026-11-27 23:13 (applied on the board as saved by hand at 22:51)

- SWD probe row TP101 (bottom): pad 3 SWCLK moved to (136.20, 94.30), pad 2 SWDIO to (139.30, 94.20), either side of C108. Pads 1, 4, 5 stay.
  The old SWCLK route to the old pad is removed (23.3 mm, 1 via); its top-layer escape and via at (137.005, 96.06) are kept.
- TP3 EXT_5V edge pad moved from the top edge (151.5, 88.5) to the bottom edge (153.5, 121.5).
- TP1, the left BAT+ pad, now sits at (151.5, 88.5) as a GND pad (root schematic: its label VBAT_PAD -> GND, value GND). The old EXT_5V stub and via there are now GND.
- Battery via moved from (153.56, 120.39) to (154.55, 119.85) with a 0.8 mm track into the remaining BAT+ pad TP9; the In4 VBAT strip outline is grown round the via.
- One GND via added at (152.5, 119.5) for the top-layer ground round U601.
- Left open for hand routing: SWDIO, SWCLK, EXT_5V. DRC 0 errors, parity 0, fc_check 101/126.


## ROUTE OPTIMISATION (2026-11-28)

Scope: signal routing on In2, In4, In5 and the outer-layer segments of the same nets. No part moved. Untouched:
In3 power regions, GND planes, all supply nets, USB D+/D-, both crystals, buck nets (SW, BOOT, FB, RT), and the
logged deviation nets SPI2_MOSI and ESC_SENSE_ISO (OSD_MISO_5V was only widened). Start board frozen in
`_archive/ROUTED_COMPLETE_2026-11-27/`. Work copy and scripts: `work-files/route_opt/`.

Layer facts used for the score: the board has 8 copper layers. F.Cu and In2 are referenced to the In1 GND plane,
In5 and B.Cu to the In6 GND plane. In4 has no GND plane next to it; it is scored against the In3 power regions,
so every In4 track over a gap between regions counts as "over a plane gap". In4 and In5 are adjacent signal
layers, so parallel runs on top of each other count as coupling.

Cost per net (weights): void_mm 8.0, stitch_sensitive 6.0, stitch_other 1.0, coupling_mm 4.0, sw_mm 4.0, narrow_mm 3.0, via 2.0, acute 2.0, off_angle_mm 0.5, excess_mm 0.3, bend 0.1. Units: per mm, or per item for vias, bends and missing stitch vias.
"Missing stitch via" = a layer change with no GND via within 1 mm (weight 6 on SPI, clock and video nets, 1 elsewhere).
SPI bus spread is scored and reported but has no weight.

Methods that ran, in order:
- 3.1 geometric clean-up: three passes (before, between and after re-routing). Pull-tight shortcuts on 45 degree
  directions that never cross to the other side of a pad, via or track; off-45 segments converted; 24 narrow
  segments widened to 0.15 mm.
- 3.2 rip-up and re-route, one net at a time, highest cost first, three passes (45, 17 and 43 nets kept).
  Search: exact shortest path (Dijkstra, i.e. A* without a heuristic) on a 0.05 mm grid over F, In2, In4, In5, B
  with the cost above as edge cost and vias as layer-change edges. Pad escapes were kept; the old copper of the
  net was offered back as edges so a net is only changed where a cheaper path exists.
- 3.3 negotiated congestion: did not run. No channel was identified where nets kept blocking each other.
- 3.4 simulated annealing over net order and layer preference: 90 of the 200 allowed candidates (stopped on time).
  Each candidate lifted two neighbouring nets and re-laid them in a random order with a random layer bias;
  11 batches were kept.
- Step 4: 5 GND stitch vias added beside layer changes on SPI/video nets. 32 such layer changes still have no
  legal site within 1 mm.

Gate for every kept change: lower cost of the affected nets in the model, then KiCad zone refill + DRC on the
working board: 0 errors, 0 unconnected, parity 0, no dangling track or via, every In3 rail one piece, frozen
copper unchanged. 45 gated steps were kept. Video and IMU/baro nets were only changed when no metric got worse.

Before -> after (105 signal nets):
- total length 2294.0 -> 2201.3 mm; excess over pad-to-pad minimum 884.7 -> 792.0 mm
- vias on signal nets 233 -> 216 (GND vias 120 -> 125)
- narrow 0.10-0.12 mm track 14.1 mm in 35 segments -> 2.8 mm in 6
- track over a plane gap 433.3 -> 223.3 mm (1053 -> 673 crossings); In4 alone 308.7 -> 96.4 mm
- layer changes without a GND via within 1 mm 154 -> 132 (SPI/clock/video nets 37 -> 32)
- coupling on victim nets 19.1 -> 4.2 mm
- bends 2327 -> 1340; acute bends 43 -> 14; off-45 track 76.3 -> 30.5 mm
- within 1 mm of a switch node 8.9 -> 8.9 mm (buck area not touched)
- total cost 5121 -> 3003
- SPI spread (mm): IMU1 10.5 -> 10.5, IMU2 19.3 -> 18.7, flash 9.1 -> 12.7, OSD 7.7 -> 14.2. The flash and OSD spreads grew
  because single lines got shorter; about 0.1 ns, not a timing problem at these clock rates.

Deviations removed: the three In5 tracks inside the 3.0 mm mounting-hole radius (BUZZ_NEG, VIDEO_AC, UART4_RX);
all narrow track on SPI1_MISO; narrow track cut on UART2_TX, PINIO1, OSD_MISO_5V, IMU1_INT, IMU2_CS.
Deviations that remain: 2.8 mm of narrow track (UART2_TX 0.70, IMU1_INT 0.83, IMU2_CS 0.38, PINIO1 0.53,
OSD_MISO_5V 0.33); SPI2_MOSI via 0.125 mm from VIDEO_IN on In5; OSD_MISO_5V via near L302; ESC_SENSE_ISO between
the L302 pads; 96 mm of In4 track over gaps between In3 regions.

fc_check reads 99/126, the same as the start board: C102 (1.05 mm) and C106 (3.04 mm) were already just over
their limits in the saved board, and no part was moved in this task.

Nets changed (79): BOOT0, BUZZER, BUZZ_GATE, BUZZ_NEG, CANH, CANL, CAN_STB, CC1, CC2, CURR_ADC, ESC_CURR, FDCAN1_RX, FDCAN1_TX, FLASH_CS, HEAT_DRAIN, HEAT_GATE, I2C1_SCL, I2C1_SDA, I2C2_SCL, I2C2_SDA, IMU1_CS, IMU1_INT, IMU2_CS, IMU2_INT, IMU_HEAT_PWM, LED0, LED1, LED_STRIP, M1, M2, M3, M4, M5, M6, M7, M8, MAG_C1, NAND_HOLD, NAND_WP, NRST, OSD_CS, OSD_MISO_5V, OSD_RESET, OSD_SAG, PINIO1, SPI1_MISO, SPI1_MOSI, SPI1_SCK, SPI2_MISO, SPI2_SCK, SPI3_MISO, SPI3_MOSI, SPI3_SCK, STRIP_BUF, STRIP_DATA, SWCLK, UART1_RX, UART1_TX, UART2_RX, UART2_TX, UART3_RX, UART3_TX, UART4_RX, UART4_TX, UART5_RX, UART5_TX, UART6_RX, UART6_TX, UART7_RX, UART7_TX, UART8_RX, UART8_TX, VBAT_ADC, VIDEO_AC, VIDEO_IN, VIDEO_OUT, VTX_CTL, VTX_GATE, VTX_PULL.
Of these, re-routed in 3.2/3.4 (63): BOOT0, BUZZER, BUZZ_NEG, CANH, CANL, CAN_STB, CC1, CC2, CURR_ADC, ESC_CURR, FDCAN1_RX, FDCAN1_TX, FLASH_CS, HEAT_DRAIN, HEAT_GATE, I2C1_SCL, I2C1_SDA, I2C2_SCL, I2C2_SDA, IMU2_INT, IMU_HEAT_PWM, LED0, LED1, LED_STRIP, M1, M2, M3, M4, M5, M6, M7, M8, MAG_C1, NAND_HOLD, NRST, OSD_CS, OSD_RESET, SPI2_MISO, SPI2_SCK, SPI3_MISO, SPI3_MOSI, SPI3_SCK, STRIP_DATA, SWCLK, UART1_RX, UART1_TX, UART2_RX, UART3_RX, UART3_TX, UART4_RX, UART4_TX, UART5_RX, UART5_TX, UART6_RX, UART6_TX, UART7_RX, UART7_TX, UART8_RX, UART8_TX, VBAT_ADC, VIDEO_IN, VIDEO_OUT, VTX_CTL.
Scores: `validation/ROUTE_SCORE_before.csv`, `validation/ROUTE_SCORE_after.csv`.


## PRE-FAB PASS (2026-11-28)

Start board archived in `_archive/before_prefab/`. No part moved, no track or via changed (checked: track, via and
part lists identical before and after).

Placement near-misses, accepted (both <= 0.6 mm over, per the standing rule):
- C102 to U101 pin 27: 1.05 mm, limit 1.0 mm, 0.05 mm over.
- C106 to U101 pin 100: 3.04 mm, limit 3.0 mm, 0.04 mm over.
fc_check stays 99/126 (these two plus the 25 accepted failures).

Stack-up, 8 copper layers, 1.6 mm:
| Layer | KiCad name | Role |
|---|---|---|
| L1 | F.Cu | parts, signals, GND pour, small supply pours |
| L2 | In1.Cu | GND plane |
| L3 | In2.Cu | signal (GND fill between tracks) |
| L4 | In3.Cu | power regions: 3V3_MCU, 5V_SYS, 5V_BEC, 10V_RAW, 10V_VTX, VBAT |
| L5 | In4.Cu | signal (+ two local supply strips) |
| L6 | In5.Cu | signal |
| L7 | In6.Cu | GND plane |
| L8 | B.Cu | parts, signals, both bucks, GND pour, supply pours |

FLAG: In4 has no GND plane next to it. Its neighbours are the In3 power regions and the In5 signal layer.
96 mm of In4 track still runs over gaps between In3 regions, and In4/In5 can couple broadside. Keep fast or
sensitive nets off In4 in any later change.
FLAG: the Physical Stackup table stored in the board file still lists the old 6-layer build (5 dielectrics).
It does not affect the Gerbers. Re-enter it in Board Setup once the JLC 8-layer build is chosen.
JLC mapping: order as 8 layers, 1.6 mm, FR-4, outer copper 1 oz (0.035 mm), inner 0.5 oz (0.0152 mm, the values
the board file already uses). No impedance-controlled nets (USB is full speed), so any standard JLC 8-layer
1.6 mm build fits; the exact build code and dielectric thicknesses have to be read on jlcpcb.com/impedance at
order time (they could not be retrieved here). 49 vias sit inside SMD pads: needs filled and capped vias (JLC
applies this on 6+ layers).

Teardrops: KiCad teardrop tool, default values (length ratio 0.5, max 1.0 mm, width ratio 1.0, max 2.0 mm,
straight edges), switched on for the pads and vias of all 105 signal nets (265 pads, 216 vias); 715 teardrops
generated by the editor's zone fill. Supply nets, GND and the buck switch nodes have none.

Silkscreen: no text on silk at all (labels were removed earlier on request, so there are no reference
designators to check). 101 lines widened to 0.15 mm; 24 line segments trimmed and 9 removed where they crossed
a via pad or touched a pad opening; 11 pin-1 dots moved 0.05-0.5 mm. Result: no silk on any pad or via pad, the
silk-over-copper warning is gone.

lib_footprint_mismatch, 157 warnings, accepted (no footprint was updated from a library):
- 130: silk + fab + ref/value text
- 13: silk + fab + ref/value text + attributes
- 4: courtyard + ref/value text + attributes
- 2: silk + fab + ref/value text + 3D model
- 2: ref/value text
- 2: pads + silk + fab + ref/value text
- 1: silk + fab + ref/value text + 3D model + attributes
- 1: silk + ref/value text
- plus Q302 and SW101, new in this pass because their silk lines were widened.
Only two footprints differ in pads: TP101 (SWDIO/SWCLK pads moved on request) and J401 (the two peg-relief
holes list all copper layers instead of front and back; they carry no copper). Everything else is silkscreen,
fab layer, hidden reference/value text, 3D model or do-not-populate flags.

Final checks: DRC 0 errors, 0 unconnected, parity 0, 157 warnings (all lib_footprint_mismatch); ERC 0;
fc_check 99/126.

Fab outputs in `fab/` (made by KiCad 9.0 from the checked board): Gerbers for 8 copper layers, mask, paste,
silk, edge cuts; one Excellon drill file; `bom.csv` and `positions.csv` in JLCPCB's column names. 147 parts
placed, 14 not populated (C216, C217, C218, C601, C602, Q201, R205, R206, R207, R602, R606, R607, U208, U601).
Board minima against JLCPCB's published limits (jlcpcb.com/capabilities/pcb-capabilities): track 0.10 mm
(limit 0.09), clearance 0.10 (0.09), via hole 0.20 (0.15), via ring 0.10, hole to hole 0.26 (0.20), copper to
edge 0.50 (0.20). The via ring figure should be confirmed on that page before ordering.


## SCHEMATIC TIDY-UP (2026-11-28)

Readability only; no electrical change. PCB not touched (sha256 equal before and after).

- Archive of the untouched sheets: `_archive/before_sch_tidy/` (7 files).
- Sheet sizes: root, MCU, Sensors, Power, IO = A3 landscape; USB-C, Memory/OSD = A4 landscape (all were A2).
- 39 labelled group boxes (dashed rectangle + title + note): root 2, MCU 8, Sensors 5, Power 6, USB 3, Memory/OSD 4, IO 11.
- Every label turned to point away from its wire end; all label text 1.0 mm; Reference/Value fields placed clear of pins, wires and labels.
- Existing sheet notes kept (moved into the group they describe); added: bus per sensor, I2C addresses
  (DPS310 0x76, BMP388 0x77, IST8310 0x0C with CAD1 = CAD0 = GND), DNP lists, rail descriptions.
- Title block on every sheet: title, date 2026-11-28, rev A. Credit line reworded later the same day on request (text only, original sheets in `_archive/before_titleblock_credit/`). Final text: "Design lead: K.D.C.S. Kalubowila | Implementation: AI agent", with "Drawing tidy-up: the AI agent (Claude Fable 5.2)" on the line above. Checks re-run after it: netlist identical (179 nets, 668 pins, 208 parts), ERC 0, DRC 0 errors / 0 unconnected / parity 0 / 157 warnings, PCB hash unchanged.
- Method: each part with its stub wires and labels was moved as one rigid piece, in multiples of 1.27 mm
  (scripts in `work-files/sch_tidy/`: sx.py, sch_model.py, sch_boxes.py, tidy_engine.py, tidy_spec.py, tidy_lib.py).

Checks (files in `validation/`):
- Netlist before/after (`netlist_before_tidy.net`, `netlist_after_tidy.net`): identical. 179 nets, 668 pins, 208 parts;
  0 nets added/removed/changed, 0 parts changed (value, footprint, fields, DNP flags, sheet path, UUIDs).
- ERC 0 violations (`ERC_after_sch_tidy.json`). DRC with schematic parity on the master board: 0 errors, 0 unconnected,
  parity 0, 157 lib_footprint_mismatch warnings as before (`DRC_after_sch_tidy.json`).
- Overlap count by script (text boxes from KiCad's own font metrics against text, symbol bodies, pins, wires, frames):
  835 before, 0 after. Cross-check on KiCad's SVG plot: 0 text-on-text; the only lines through text are KiCad's own
  DNP crosses on U601, J603, U208 and one no-connect mark at U208 pin 15.
- Summary numbers: `SCH_TIDY_CHECK.json`.

## DESIGN REPORT (2026-11-28)

- PDF: `report/H743_FC_Design_Report.pdf` - 115 pages (A4; the 7 schematic sheets and the 3 labelled board views are landscape), 117 figures, 53 tables, 37.3 MB.
- Roles as stated in the report (cover, section 1.2, Appendix A), wording set by K.D.C.S. Kalubowila on 2026-11-28: design lead K.D.C.S. Kalubowila (requirements, rules, decisions, review, last connections routed by hand); implementation by AI agent, a CAD copilot. Language models as stated by the design lead: GPT Astra 6.2 (effort high) for about the first half of the work, including the original schematic; Claude Fable 5.2 for the rest (high for about a quarter of the time, max for the optimisation stages), including the schematic tidy-up and the report. Not recorded: the the AI agent program version and the exact points where the model or its setting was changed.
- Source: `report/H743_FC_Design_Report.html`, build scripts in `report/build/` (run `rb_build.build()`; HTML printed to PDF with headless Edge, two passes so the contents page gets its page numbers).
- Figures: `report/images/` (PNG, 200 dpi or more; `history/` holds the 53 earlier review images), reduced copies used inside the PDF in `report/images_pdf/`, schematic exports in `report/schematic/`, data extracts in `report/data/`.
- 3D pictures of the final board (plain, angled, labelled, functional groups) show EVERY part, also the 14 marked DNP; the labels say "DNP" for those. Re-rendered on 2026-11-28 after the first set had left the DNP parts out. The earlier review images in `report/images/history/` are unchanged. In these pictures the buck inductors L301/L302 are drawn with KiCad's library model of the same 3 mm moulded package (`Inductor_SMD.3dshapes/L_Wuerth_MAPI-3020.wrl`, length scaled 3.2/3.0); the board file itself still points to the plain box `3dmodels/Envelope_SPM3020_LR.step`, which read as an empty grey patch from above. Scratch kept for re-rendering: `report/render_work/` (includes `H743_FC_all_parts.kicad_pcb`, a render-only copy of the board with absolute 3D-model paths - NOT a board to edit or order from).
- Checks on the final PDF: all 115 pages rendered and looked at; 0 missing pictures (109 pictures embedded); no ink in a side margin on any page; 69 contents entries / 138 links all land on the page that carries the heading and the printed page number; 25 labelled images with 233 labels, 0 label overlaps, 0 crossing arrows.
- 24 items are marked "not recorded" (listed in Appendix E of the report and in `report/data/report_stats.json`).
- Found while writing: `README.md` is stale (still 6 layers / partial routing) and `validation/ROUTING_DEVIATIONS.csv` still carries the 383 rows of the discarded first routing attempt. Both are stated in the report; neither file was changed.
- The PCB file was not changed by the schematic tidy-up or the report (sha256 equal to the value in `work-files/sch_tidy/pcb_sha_start.txt`).
- Copy for e-mail: `report/H743_FC_Design_Report_email.pdf` (23.9 MB), made from the full PDF by `report/build/shrink_pdf.py` (pictures stored as indexed colour, nothing re-rendered; pages pixel-identical). Make it again after every rebuild of the report.
