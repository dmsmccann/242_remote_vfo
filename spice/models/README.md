# Model 242 SPICE library

See the [component index](../../datasheets/README.md) for semiconductor
assignments. Model names and pin orders are in the individual files.

## Sources and limits

- The 540 project supplied all nine model files referenced by its 80289 VFO
  schematic, plus MPS3693, MPSU01_FITTED and SW_ROTARY_1X4. The 1N4154 file
  also matches the 244 copy. The 540 magnetics, transistor fits and MC1496P
  are simulation estimates. Keep the VFO transformer separate from 80335.
- KiCad-Spice-Library supplied 2N3866 and DI_1N4739A from its BJT and zener
  libraries. The latter uses anode then cathode. The library's Bordodynovs
  collection supplied XTAL and the red/yellow 5050 diode cards. Source paths
  appear in file headers. See [library license](KiCad-Spice-Library-LICENSE.txt).
- Panel_LEDs.lib omits LTspice metadata. Both colors share one electrical
  curve. These represent indicator loading only. Lamp.sub adapts Helmut Sennewald's lamp0
  from the same collection for ngspice. LA1-LA3 use estimated filament
  parameters. See the [fixture and results](../README.md).
- XTAL.sub is a generic series RLC branch with shunt capacitance. Set FREQ
  to series resonance, RS to motional resistance, C to shunt capacitance
  and Q to the crystal quality factor. The manual's 20 pF external load
  differs from C. Fit the series resonance to obtain the loaded frequency.
  The defaults do not represent an installed crystal. Loaded_242.sub uses
  a separate loaded-frequency model with explicit motional capacitance,
  shunt capacitance and series resistance for the socket and load studies.
- SW_Rotary_1x3 and 1x6 adapt the 540 1x4 model for 80333 REMOTE and MODE.
  The live 80333 uses SW80333_REMOTE and SW80333_MODE instead, with
  ganged poles and pin order matching the local switch symbols. Use 1x4 on 80334 and
  4x5 for the VFO band switch. These static contacts omit switching transients.
- 80335_tapped.lib adapts the tapped winding in the 540 driver library
  for T1/T2. Inductance, tap fraction, coupling and losses need measurement.
  LEND now includes mutual inductance. RCORE and CTAP allow fitting
  additional loss and tap capacitance.
  Use native SPICE values for ordinary R, L and C parts.

## Library check

Run `ngspice -b spice/validation/models_242.cir` from the project root.
The fixture loads all files and exercises DC and AC analysis. Each selected
single-pole throw should give about 1 V and the zener about 9 V. Grounded
mixer and band-switch pins check model loading only. This fixture does not
test the assembled radio, oscillator startup, calibration or break-in timing.
