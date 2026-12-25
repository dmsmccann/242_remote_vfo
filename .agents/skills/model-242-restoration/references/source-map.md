# Ten-Tec Model 242 source map

## Project and factory sources

Resolve paths from the 242 project root. Trace from `242_remote_vfo.kicad_sch`
in `242_remote_vfo.kicad_pro`. The initial saved root was empty. Recheck the
live hierarchy before assuming an assembly has its own sheet.

Keep the manuals local. Ten-Tec part 74065 and the attached service note are in
`literature/242 Remote VFO Owner Manual.pdf`. This copy has
imperfect OCR. A second ten-page scan at
`../vfo_ten_tec/docs/Model_242_Remote_VFOa946.pdf` has no text layer.

| PDF | Printed | Evidence |
| --- | --- | --- |
| 1 | 1 | Six MODE combinations, installation, early Triton modification |
| 2 | 2 | Optional ten-meter crystals and fixed-frequency crystal selection |
| 3 | 3 | Operating controls, dual reception, Model 244 behavior and theory |
| 4 | 4 | Main block diagram, P1 plug, S1 socket, lamps, LEDs, 80277 and 80334 |
| 5 | 5 | 80334 socket photo and 80335 terminal and semiconductor voltages |
| 6 | 6 | 80335 schematic and component photograph |
| 7 | 7 | 80333 schematic, photo, switch operation and semiconductor voltages |
| 8-9 | SN-1-540 pp. 1-2 | Accessory order, Triton VFO modification and supply wiring |
| 10 | SN-1-540 p. 3 | System-specific jumper table and footnotes |

PDF 4 directs service work to `../triton_540/literature/540 Triton Owner Manual.pdf`,
printed pages 3-1 through 3-3 for procedures and 3-10 through 3-13 for the
shared 80277 design. Keep the two physical VFOs and their wiring separate.

Use `datasheets/README.md` and `spice/models/README.md` for local parts, model assignments and approximations. The 540 drawing on printed page 3-13 identifies 80277 as the oscillator board within the complete 80289 VFO.

## Switching and RF checks

- **MODE** (PDF 1, 3, 7). Check TRITON and REMOTE simplex, both split
  directions and both dual-receive cases (5 and 6). Verify detent numbering
  from the contacts. Red indicates TX and yellow indicates RX. S1c/S1d drive
  the MODE indicators. D1 steers transmit and D2-D5 steer receive on 80333.
  Both units use the same main band but may use different ten-meter segments.
  Triton OFFSET affects only the Triton VFO. Dual reception shares AGC.
- **80335 control** (PDF 4-6). Keep lowercase `t` separate from `T`.
  Trace Q1/Q2, Q3/Q4 power switches and Q5/Q6 RF followers to common OUT.
  For MODE 3 with REMOTE at VFO, the table gives ETRI 10.8 V TX and 0 V RX,
  EREM 0 V TX and 11.2 V RX. Zero DC at OUT does not establish RF loss.
  Q3/Q4 tabs are collectors. Pin sketches on PDF 5 and 7 use the board top view.
- **80333 switch** (PDF 4, 7). S2a selects the crystal, S2b selects its LED
  and S2c switches the follower supply. Q1 remains powered. For MODE 3 with
  X-1 selected and installed, expect Q1 drain about 9.1 V in both states and
  Q2 emitter 0 V TX, 4.3 V RX. Identify C1/C2 from the photo before trimming.
- **80334 ten meters** (PDF 2, 4-5). Use PDF 4 for its circuit. Its S1 is
  separate from 80333 MODE and the chassis socket. Y1/Y2 cover 28-29 MHz.
  Model 212 and 213 sockets extend coverage to 29.5 and 30 MHz respectively.
  Keep these distinct from the X-1/X-2 sockets on 80333.

## Accessory wiring

Use PDF 8-10 with PDF 4. All listed 242 combinations require the Triton VFO
modification. PDF 1 flags serials below 1400 and PDF 8 describes units above
1400. Verify actual wiring, especially at serial 1400. Check plug versus socket
view before mapping pins.

- Triton to 242, with or without an intervening 240, uses a 6-7 jumper in
  the dummy plug installed on the 242.
- With a 244 following the 242, the 6-7 jumper moves to the 244 plug and
  no dummy plug is used. Preserve other leads on pins 6, 7 and 8. Avoid
  applying the 244-only row to this configuration.
