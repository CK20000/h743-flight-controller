# H743_FC Rev B - bring-up notes

Date 2026-11-28, updated 2026-11-29 (thermal values of the Rev B re-run, no silkscreen text, pad card Rev B). The board has not been built: every number here is calculated, not measured. Sources and derivations are in
`analysis/FINDINGS.md` under the item named in the first column; what changed for Rev B is in `analysis/REV_B_LOG.md`.
Firmware steps are in `analysis/firmware/BRINGUP_CHECKLIST.md`.

## Ratings to use until the board has been measured

| rail | rating | why |
|---|---|---|
| 5 V (5V_BEC) | **2 A continuous** | TH-1: at 3 A together with 10 V at 2 A the 5 V converter is calculated at 134 C (limit 150 C), the MCU at 120 C and its regulator at 114 C (limits 125 C), with airflow at 25 C ambient (Rev B re-run, `analysis/THERMAL_CHECK_REV_B.md`). The 1.5 uH inductor saturates at 4.4 A, 1.2 times the peak at 3 A |
| 10 V (10V_VTX) | **1.5 A through J605**, more only from the 10 V pads TP611 / TP612 | RA-1: JST SH contacts are rated 1.0 A each and two carry the current. The switch feeds the rail through one via (DC-2, not changed in Rev B) |
| battery input | **TP9 (BAT+) for the full load**; about 1 A through TP650 or the ESC cable | RA-5, DC-1: J601 pin 1 and TP650 are now on the battery net. One JST contact carries about 1 A (about 13 W on 4S, 20 W on 6S). TP9 has four vias in the pad into the inner battery region |
| USB | 0.5 A fuse kept | RA-2: the board draws 0.24 A typical and 0.52 A at the datasheet maxima on USB; the fuse holds 0.41 A at 40 C and 0.34 A at 60 C, so it can trip on a warm board |
| logic | 3.3 V only on UART7_RX and motor output 2 | FW-1, below |

Airflow is needed above about 3 W of board loss (TH-3). The schematic titles '5 V / 3 A' and '10.09 V / 2 A' are the converter design values, not released ratings.

## Powering the board

- RA-5: the board can be powered through the ESC cable alone: J601 pin 1 is joined to BAT+ and feeds the inner battery region through three vias (two new ones
  beside the connector and the one at TP650). The JST contact is good for about 1 A. With a transmitter drawing more than about 0.5 A at 10 V, or an LED strip, solder the battery lead to TP9.
  TP650 is a second BAT+ pad on the same net (the ESC_VBAT pad of Rev A). D601 and R603 are fitted as before.
- TR-5: power the board together with the ESC, so that the ESC capacitor sits on the same battery pads. Plugged in alone on 6S the input rings to
  32 to 36 V at the converters with the TVS (limit 42 V), and the TVS carries 57 to 82 A for a few microseconds against a 40 A rating for an 8/20 us surge.
- TH-2: on the bench, on battery with the transmitter on, use a fan. In still air at the typical load (3.14 W with the Rev B parts) the board is calculated at 63 C
  (48 to 101 over the cooling range of the Rev A check), the MCU at 86 C, the hottest sensor at 66 C and the flash at 68 C; with airflow the board is at about 40 C.
  On USB only (1.21 W, not run again for Rev B) the MCU is at 72 C.
- RA-4: a USB source at 5.5 V puts the mux U304 at its recommended limit and 5V_SYS at about 5.4 V, above the 5.25 V recommended maximum of the OSD chip
  (6 V absolute). The battery TVS stands off 27 V: 7 % above a full 6S pack, 3 % with 4.35 V cells. The 5 V converter is a 3 A part.

## Measure on the first board

| item | what to measure | calculated value to compare with | limit |
|---|---|---|---|
| TH-1, TH-3 | Temperature of U301, U302, the MCU (internal sensor) and U305 at 5 V 1 A, 2 A and, briefly, 3 A, with and without airflow. Efficiency of both converters | Worst realistic load 5.21 W with airflow (Rev B re-run): U301 105 C, MCU 86 C, U305 83 C. Datasheet efficiency of the 5 V converter 88.5 % at 2 A from 24 V | U301 and U302 150 C, MCU and U305 125 C |
| TH-4 | Gyro zero-rate and barometer offset cold and after 10 minutes | Hottest sensor 18 K above ambient with airflow, 41 K in still air: about +-0.09 deg/s (ICM-42688-P), +-0.26 deg/s (BMI270), +-13 Pa or 1.1 m (BMP388) | calibrate the gyros after warm-up |
| TR-4 | 5 V and 10 V with a load step (LED strip on and off, transmitter on and off) | 0.87 A to 3 A on 5 V: 72 / 190 / 505 mV droop (best / typical / worst, loop assumed, calculated with the Rev A inductor); 0.2 A to 2 A on 10 V: 38 / 103 / 276 mV | 5 V stays above 4.75 V |
| BK-5 | 10 V ripple and switch-node waveform on a low 4S pack and on 3S | No half-frequency oscillation with 3.3 uH; below about 10.6 V input the converter is in drop-out and the transmitter gets the battery voltage | - |
| BK-3 | Noise on CURR_ADC and VBAT_ADC with both converters loaded | Not quantified. CURR_ADC runs 4.05 mm under L301, VBAT_ADC 2.85 mm under U302; both have a 1.6 kHz filter at the MCU | - |
| SI-6 | 8 MHz on the MCO output and 27 MHz on the OSD CLKOUT pin, not at the crystals | Y101 sees 10.0 to 10.2 pF against 12 pF: +9 to +35 ppm. 15 or 16 pF load capacitors would centre it; decide after the measurement. Y501: no value to compare | - |
| RA-2 | USB current and fuse behaviour after 10 minutes on USB in a closed frame | 0.24 A typical; fuse margin 34 % at 25 C ambient, 23 % at 40 C | fuse must not trip |
| TR-3 | Peak at U304 pin 6 (VBUS) when a powered cable is plugged in, with every cable and charger that will be used. Scope with a short ground spring, 10 ns per division or faster | With the damper C402 (CL21A106KAYNNNE, 10 uF 25 V X5R) + R403 (CRCW04021R00FKEDHP, 1 ohm pulse-proof): 5.05 V from a 5.0 V source, 5.58 V from 5.5 V over 36 cable and tolerance corners, with the capacitance following Samsung's bias curve. With the capacitance frozen at its small-signal value (pessimistic): 5.51 V and 6.15 V, one corner of 36 above 6 V. Without the damper 9.0 V. The cables are modelled, not measured | 6.0 V absolute maximum of U304 |
| TR-1 | 10 V rail and the current into the transmitter when the transmitter switch turns on and off (PE5) | Soft start R311 47 k, R312 47 k, C333 1 uF: gate at -5.0 V, peak 1.2 to 4.6 A for 100 to 470 uF at the transmitter, on after 7 to 14 ms, the 10 V rail stays above 9.75 V, 7 to 58 mJ in Q302; off in 67 to 85 ms with 8 to 82 mJ in Q302 | Q302 (AO3401A): 4 A continuous, 30 A pulsed; on-resistance specified at -4.5 V and -2.5 V |
| SI-2 | Overshoot of SPI2_MISO at the MCU (PB14) with the OSD chip answering | Not calculated for Rev B. The 33 ohm series resistor at U503 was not fitted (no place within 4 mm of the buffer output without moving vias). PB14 is a 5 V tolerant pin | 4.0 V at a 3.3 V-only pin; PB14 tolerates 5.5 V |

## Notes for firmware and wiring

- FW-1: UART7_RX (PE7, J607 pin 6) and motor output 2 (PB1, J601 pin 6, pad TP655) are not 5 V tolerant (4.0 V absolute maximum). J607 pin 1 carries 5 V:
  connect only 3.3 V logic to UART7_RX, and keep bidirectional DShot lines at 3.3 V.
- FW-2: the fitted flash is W25Q128JVPIQ, 128 Mbit NOR (JEDEC EFh 4018h), 16 MB of log space. `H743_FC_pin_assignment.csv` still names W25N01GV; use the NOR driver.
- FW-3: the two IMUs are different parts (ICM-42688-P, BMI270): Betaflight uses one at a time. Two barometers on I2C2: DPS368 at 0x76 (same registers and
  product ID as DPS310) and BMP388 at 0x77: Betaflight and iNav use one. Betaflight bitbang DShot must use TIM8 (TIM1 drives the LED strip). ArduPilot
  bidirectional DShot needs PA0 and PA1 on TIM2, which leaves the buzzer on/off only. No SD card, no VBUS sense, no CAN transceiver fitted. The forward
  direction of the board is not recorded: fix it, then set the IMU alignment with a six-orientation test. The draft targets in `analysis/firmware/` were never compiled.

## Notes for manufacturing

- MF-3: the board meets JLCPCB's limits with 0.01 mm to spare and only with `H743_FC.kicad_dru` beside the board file: narrowest track 0.10 mm, smallest gap
  0.0996 mm, vias 0.4 / 0.2 mm with a 0.10 mm ring, holes 0.26 mm apart, copper 0.5 mm from the edge. U204, U301 and U302 have pad gaps of 0.15 to 0.175 mm:
  their mask dams survive only if the fab does not enlarge the openings.
- MF-4: in JLCPCB's placement preview check pin 1 of the 21 polarised packages listed in `analysis/results/step9_summary.md`, and the position of J401
  (its origin is 1.21 mm from the middle of its pads), before paying. Order with filled and capped vias (MF-2).
- MF-5: the board has no silkscreen text. The text added in stage 2 (labels at 6 of the 20 power pads, 12 reference designators, name and revision) was
  removed again on 2026-11-29; what does not fit is listed in `analysis/REV_B_LOG.md`. Keep the pad card with every board:
  `review_images/H743_FC_pad_card.pdf` is Rev B (TP650 is BAT+, J601 pin 1 is a battery input) and is drawn from the board file. The EXT 5V pad TP3 lies
  between the two BAT+ pads TP650 and TP9. The parts are named by the assembly drawings `fab/assembly_top.pdf` and `fab/assembly_bottom.pdf`.
- MF-2, DC-1: the four vias in the BAT+ pad TP9 and the via in U503 pin 4 are vias in pads: order epoxy-filled and capped vias (JLCPCB: via covering
  'Epoxy Filled & Capped').
- MF-1: the MCU STM32H743VIT6 has to be bought or consigned. The converter LMR604305SBRAKRQ1 had 20 pieces in stock on 2026-11-28: prototypes only.
  Stock figures change daily; read them again before ordering.
