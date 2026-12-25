# Ten-Tec 242 simulation checks

## Top-sheet split operation

Run the schematic's `.tran 5u 12m` in KiCad. Plot **KEY** (P1 pin 3),
**ETRI** (P1 pin 5) and **EREM** (Q35-4 emitter) at about 1 ms/div.
The red dashed box supplies the Triton interface. V3 drives lowercase
`t` from 0.2 V to 10.4 V at 1 ms and back down at 6.01 ms, with 10 us
edges. The switched supplies discharge gradually through their loads.

| Sample | State | ETRI | EREM |
| --- | --- | ---: | ---: |
| 0.5 ms | 242 receive | 0.00 V | 11.03 V |
| 4 ms | Triton transmit | 11.08 V | 1.92 V |
| 12 ms | 242 receive | 0.32 V | 11.03 V |

These are modeled voltages for `MODE33=3 REMOTE33=1` (VFO). Change
`MODE33` on the main sheet to 4 for the opposite split or 2 for the 242
on both TX and RX (242 manual pp. 1, 5, 7). V4 provides an AC analysis
stimulus only. This transient checks supply steering. It does not establish
RF output, oscillator startup or actual break-in timing.

## Batch checks

From the project root run the first command for the saved baseline. The second
is a separate example with all sockets occupied. The X-1 and X-2 frequencies
are examples. No crystal installation is assumed.

```powershell
python spice/run_242.py
python spice/run_242.py --options --x1 12.75 --x2 16.25 --out spice/example
```

Requires Python 3.10+, KiCad CLI and ngspice with XSPICE. Tested with KiCad
10.0.4 and ngspice 46. Set KICAD_CLI and NGSPICE_EXE to executable paths
if needed. The script also checks the local 540 runtime. Each run exports
the current schematic, then replaces the six summary CSVs after passing.
Add `--deck example.cir` to create a new standalone MODE 3 RX operating
point deck with absolute paths to the local models. Edit its MODE33,
REMOTE33 (1 VFO, 2 X-1, 3 X-2), V3, VFO_BAND and SEG34 to explore states.
See the [library notes](models/README.md) for provenance.

## Triton interface and controls

The 242 manual pp. 4-7 defines the connections and reference conditions.
The fixture uses ideal sources and estimated loads at the saved P1 terminals.

| Pin | Test condition |
| --- | --- |
| 1 | Ground |
| 2 | +12 rail driven at 13.8 V |
| 3 | Lowercase t at 0.2 V RX or 10.4 V TX |
| 4 | REG and OFFSET at 8 V |
| 5 | ETRI loaded by 330 ohms |
| 6, 7 | OUT with the drawn R2 of 100 ohms plus an assumed 1 kilohm input |
| 8 | RFTRI from 50 ohms through 100 nF |

[States](results/states.csv) checks all six MODE positions, three REMOTE
positions and both key levels. On thresholds are 1 mA for the LED models
and 6 V for logic and switched rails. With MODE 3 and VFO selected, ETRI
on TX is 11.12 V and EREM on RX is 11.03 V (manual p. 5 gives 10.8 and
11.2 V). On X-1, Q33-1 drain is 9.02 V and Q33-2 emitter is 4.19 V RX
and essentially zero TX (p. 7 gives 9.1, 4.3 and 0 V with crystal installed).
Open sockets can still pass DC tests. These static checks omit contact
motion, break-in timing and the physical accessory chain.

[Lamps](results/lamps.csv) isolates the two drawn branches for a 10 us
supply rise starting at 1 ms. All three use an assumed 6.3 V, 50 mA bulb,
12.6 ohms cold at 25 C and 50 ms thermal parameter. The model draws
626 mA combined at the end of the ramp and 103 mA after 500 ms. Verify
bulb markings, individual cold resistance and current versus time before
using these estimates for supply sizing.

## RF and oscillator checks

- [80335](results/rf.csv) sweeps 5-21 MHz in 50 kHz steps and reports
  voltage gain at band edges relative to the open-circuit source. T35-2
  uses P1.8. For T35-1 the fixture substitutes the same source directly at
  the tap in place of RFREM. Selected and deselected responses differ by
  at least 41 dB at sampled edges (regression threshold 20 dB). At 5 MHz
  T35-2 gives -3.11, +1.27 and +3.60 dB at 5, 10 and 20 uH respectively.
  Other cases change tap fraction, loss or coupling. The defaults remain
  estimates. Measure each isolated winding end-to-end with the tap open,
  each section with the opposite end open, DCR and unloaded Q. Derive
  coupling as (Lend - La - Lb) / (2 sqrt(La Lb)) and turns fraction as
  sqrt(La) / (sqrt(La) + sqrt(Lb)), with La on the grounded side. Fit
  stray capacitance to self-resonance and check gain under the actual load.
- [PTO](results/pto.csv) injects a small-signal current at L77-1/C77-33
  in MODE 2 RX with the VFO selected. The first inductive-to-capacitive
  crossing at Q=60 moves from 5.579 MHz at 9 uH to 4.978 MHz at 16 uH.
  At 12 uH it is 5.248 MHz. All 39 points have positive real impedance,
  even at Q=240. The model shows no startup margin at those crossings.
  Check Q77-5 bias, feedback, actual coil loss and dial endpoints before
  fitting L3 versus position. No startup or frequency calibration is claimed.
- [Crystals](results/crystals.csv) compares isolated impedance peaks at
  15, 20 and 25 pF with the alternate loaded model. The 20 pF specification
  is for the 80333 fixed crystals (242 p. 2). Applying it to other devices
  is a sensitivity study. The saved five crystals retain their original
  XTAL series-frequency models. Measure series resonance, motional resistance,
  shunt capacitance and resonance under known load to fit each device.
- [Sockets](results/sockets.csv) records empty positions or compares
  common and selected-contact AC magnitudes for each fitted option.
  The 212 and 213 use 14.990 and 15.490 MHz per the 540 project's 80289
  frequency plan. Both were exercised along with the two example X crystals.
  Contact continuity does not demonstrate oscillation or correct mixer output.
