# Ten-Tec Model 242 • 80334 ten-meter assembly

[Schematic](80334_ten_meter.kicad_sch) · [Chassis](242_remote_vfo.kicad_sch) · [VFO frequency plan](80277_vfo.md)

The 28–30 MHz switch selects one of four crystals for the 242 VFO.
Each crystal moves the same 500 kHz tuning span to a different part of
ten meters. This passive board has no supply terminal or adjustments.
The active crystal oscillator is Q77-3 on the VFO sheet.

## Segment and socket identification

Ten-Tec's Model 242 manual (74065), PDF/printed p. 2, lists the options.
Page 4 contains the circuit inside the main block diagram. Use the p. 5
photo to orient the sockets. Model 212 is nearest Y34-2 and Model 213
is at the outside edge. Frequencies below are in MHz.

| S34-1 throw | Dial coverage | Crystal | Location | Nominal OSC OUT |
| ---: | --- | ---: | --- | --- |
| 1 | 28.0–28.5 | 13.990 | Y34-1 pin 1, wired | 19.0–19.5 |
| 2 | 28.5–29.0 | 14.490 | Y34-2 pin 1, wired | 19.5–20.0 |
| 3 | 29.0–29.5 | 14.990 | J34-1 pin 2, Model 212 (48009) | 20.0–20.5 |
| 4 | 29.5–30.0 | 15.490 | J34-2 pin 2, Model 213 (48010) | 20.5–21.0 |

The output column applies at the VFO after mixing and the 10 kHz
correction. For example, at the start of segment 3 the corrected
5.010 MHz PTO plus 14.990 MHz gives 20.000 MHz injection. Adding
the 9 MHz IF gives 29.000 MHz.

## Both board connections

- **XTALS** is the white wire from S34-1 common pin 5 to S77-1 pin 5.
  In the ten-meter position S77-1 connects pin 5 to common pin 6,
  D77-1.2 and Q77-3.3. S34-1 is independent of the VFO band switch,
  the MODE switch and chassis socket S1.
- **GND** returns C34-1 pin 2 to chassis ground at P1.1. C34-1 pin 1
  joins Y34-1.2, Y34-2.2, J34-1.1 and J34-2.1. This shared side is
  capacitively coupled to ground. A DC continuity test across a crystal
  or through C34-1 cannot verify the RF path.

## Troubleshooting by segment

1. Select MODE 2, REMOTE at VFO and the ten-meter band. X-1 and X-2 on
   [80333](80333_switch.md) use a separate oscillator and bypass 80334.
2. If only the upper segments fail, inspect the installed options and
   read their markings. With power removed, check continuity from
   S34-1.5 to the selected throw and the corresponding table pin.
3. If all four fail, check the white wire, C34-1 return and S77-1
   pins 5–6. Compare with 15 meters to check the shared Q77-3 and
   correction circuits. At a fixed dial setting each populated adjacent
   segment should move OSC OUT by 500 kHz.

The [baseline socket report](spice/results/sockets.csv) has both options
empty. The [optional SPICE run](spice/README.md) exercises selected
contacts with crystal models. For a complete VFO path use `VFO_BAND=5`
and set `SEG34` to the throw number. Physical socket population,
oscillator startup and output frequency remain unverified.
