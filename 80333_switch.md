# Ten-Tec Model 242 • 80333 switch assembly

[Schematic](80333_switch.kicad_sch) · [Chassis](242_remote_vfo.kicad_sch) · [Control board](80335_control.md)

MODE chooses which unit supplies injection on transmit and receive.
REMOTE chooses what the 242 supplies whenever selected. The vertical
board behind the panel carries both switches and the fixed-frequency
oscillator. D1–D6 on the chassis are panel LEDs. References such as
D33-1 identify diodes on this board.

## MODE switch S33-1

On transmit, T from Q35-2.3 reaches common pin 7 through D33-1.
Throws 1, 3 and 5 feed BTRI to R35-7. Throws 2, 4 and 6 feed BREM
to R35-6. On receive, R from Q35-1.3 reaches common pin 14.
The table gives the selected receive throw and diode path.

| MODE | TX | RX | RX pin and steering | Panel LEDs |
| ---: | --- | --- | --- | --- |
| 1 | Triton | Triton | 8 via D33-3 to BTRI | D3, D5 |
| 2 | 242 | 242 | 9 via D33-2 to BREM | D4, D6 |
| 3 | Triton | 242 | 10 via D33-2 to BREM | D3, D6 |
| 4 | 242 | Triton | 11 via D33-3 to BTRI | D4, D5 |
| 5 | Triton | Both | 12 via D33-4 to BREM and D33-5 to BTRI | D3, D5, D6 |
| 6 | 242 | Both | 13 via D33-4 to BREM and D33-5 to BTRI | D4, D5, D6 |

The LEDs show the selected combination even before keying. S33-1.21
gets +12 through R33-8. BROWN (15/17/19) drives red D3 and RED
(16/18/20) drives red D4. Grounded common 28 selects which yellow
LED to shunt. Pins 22/25 ground YELLOW (D6), 23/24 ground ORANGE
(D5), and 26/27 leave both lit. R33-7 and R33-6 feed those lines.
BLACK returns the MODE LEDs to GND at P1.1. If the indicators look
right, still check BTRI/BREM and the switched rails independently.

## REMOTE switch S33-2

| Position | Gate common 4 | Indicator common 8 | EREM common 12 | RFREM common 16 |
| --- | --- | --- | --- | --- |
| 1 VFO | 1 to ground | 5 open | 9 to +OSC | 13 from OSC OUT |
| 2 X-1 | 2 to J33-1.2 | 6 to X1, D2 | 10 to Q33-2.3 | 14 from C33-6.2 |
| 3 X-2 | 3 to J33-2.2 | 7 to X2, D1 | 11 to Q33-2.3 | 15 from C33-6.2 |

EREM comes from Q35-4.1. In VFO, +OSC feeds [80277](80277_vfo.md)
at L77-103.2 and its output returns from R77-21.2. In either crystal
position, R33-1 returns the selected red LED to ground. Both LED anodes
use chassis +12. RFREM goes to T35-1.3 in all three positions.

P1.2 supplies +12 continuously through R33-2 and the D33-6 regulator
to Q33-1. D33-7 limits oscillator level. The source signal passes
through R33-3 and C33-5 to follower Q33-2. Only the follower needs
EREM for crystal output. Check the sheet's scan estimates for R33-2,
R33-3, C33-3, C33-4 and L33-1 against the actual parts.

## Fixed-frequency checks

Ten-Tec's Model 242 manual (74065), PDF/printed pp. 1–4 and 7, gives
the operating combinations, crystal specifications, circuit and photo.
X-1 is nearest the switch decks. Pin 1 of each socket returns through
its own trimmer, C33-1 or C33-2, to ground. These are the only alignment
controls on 80333. The modeled 30 pF settings are estimates.

For a fundamental parallel-resonant HC-6/U crystal at 20 pF load,
start with the desired operating frequency. Add 9.000000 MHz on
80/40 m or subtract it on 20/15/10 m for SB-N. For CW use 9.000750 MHz
with the same signs. These sockets bypass the tunable VFO and its
[ten-meter selector](80334_ten_meter.md).

In MODE 3 with X-1 fitted and selected, p. 7 gives Q33-1 drain
9.1 V in both states. Q33-2 collector/base/emitter should read
0/0/0 V TX and 11.1/5.0/4.3 V RX. If bias is correct, check RF at
C33-6 and RFREM before trimming. The saved [DC sweep](spice/results/states.csv)
shows about 9.02 V drain and 4.19 V RX emitter even with
[empty sockets](spice/results/sockets.csv). Bias alone cannot establish
oscillation or the frequency of a fitted crystal.
