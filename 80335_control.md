# Ten-Tec Model 242 • 80335 control assembly

[Schematic](80335_control.kicad_sch) · [Chassis](242_remote_vfo.kicad_sch) · [MODE and REMOTE](80333_switch.md)

This plug-in board turns the Triton's key signal into receive and transmit
commands. The MODE switch returns one or both enable signals. Each enable
powers a source and its RF follower. Both followers feed the same mixer line.
There are no alignment controls here.

## Terminal readings in split operation

Ten-Tec's Model 242 manual, part 74065, PDF/printed pp. 4–6, shows the
chassis, voltage tables and board drawing. These are **factory DC volts
to ground, MODE 3, REMOTE at VFO**. The paths follow the saved KiCad
hierarchy. A suffix such as `.3` means symbol pin 3.

| Terminal | TX | RX | Path |
| --- | ---: | ---: | --- |
| GND | 0 | 0 | P1.1 and S1.1, Q35-1 and Q35-2 emitters |
| t | 10.4 | 0.2 | KEY from P1.3 and S1.3 through R35-1 to Q35-1.2 |
| R | 0.05 | 12.8 | Q35-1.3 to S33-1.14 and through R35-4 to Q35-2.2 |
| T | 12.5 | 0.05 | Q35-2.3 to D33-1.2 |
| BREM | 0.05 | 12.3 | MODE return through R35-6 to Q35-4.2 |
| +12 | 13.8 | 13.8 | P1.2 and S1.2 to R35-3, R35-5, C35-2 and both power collectors |
| BTRI | 12.0 | 0.05 | MODE return through R35-7 to Q35-3.2 |
| RFREM | 0 | 0 | S33-2.16 to T35-1.3 |
| EREM | 0 | 11.2 | Q35-4.1 to C35-5, R35-9, R35-10, Q35-5.3 and S33-2.12 |
| GND1, GND2 | 0 | 0 | Both RF returns share GND with T35-1.1 and T35-2.1 |
| OUT | 0 | 0 | C35-7.2 to chassis R2 (100 Ω to ground), P1.6, P1.7 and S1.6 as drawn |
| ETRI | 10.8 | 0 | Q35-3.1 to C35-4, R35-8, R35-16, Q35-6.3 and P1.5 |
| RFTRI | 0 | 0 | P1.8 and S1.8 to T35-2.3 |

**Check the power transistor identities before probing.** The p. 5
semiconductor table gives Q3 emitter 0/11.2 V and Q4 emitter 10.8/0 V
(TX/RX). The p. 6 drawing and KiCad put Q35-3 on ETRI and Q35-4 on EREM,
the opposite assignment. With power removed, trace the ETRI terminal to
the emitter before using the reference numbers. Both tabs are collectors.
The pin sketch looks down on the board.

## Following a missing signal

1. Check lowercase `t` first. A high input pulls R low and lets T rise.
   If R and T change correctly but BREM or BTRI does not, trace the
   [steering diodes](80333_switch.md) before replacing a power transistor.
2. Compare each B input with its E rail. MODE 4 reverses the MODE 3
   assignments. In MODE 5 or 6 both rails should be up on receive.
3. Use a low-capacitance RF probe. On receive in MODE 3 follow T35-1.3
   through pin 2 and C35-6 to Q35-5.2, then Q35-5.1 through R35-12.
   On transmit follow T35-2.3 through pin 2 and C35-8 to Q35-6.2,
   then Q35-6.1 through R35-15. The two resistors meet at C35-7.1.
   The coupling capacitor explains why OUT can read zero DC with RF present.

## Simulation limits

The saved [DC sweep](spice/results/states.csv) gives 11.12 V ETRI on TX
and 11.03 V EREM on RX in MODE 3/VFO. The [transient](spice/README.md)
shows residual charge during transitions. Compare settled readings separately.
The [RF sweep](spice/results/rf.csv) substitutes a source at the remote
tap and uses estimated windings and loads. Actual gain, switching time
and accessory cable continuity still need bench checks.
