---
name: model-242-restoration
description: Restore and review the Ten-Tec Model 242 Remote VFO in KiCad using factory scans, board photos and live project files. Use for 80333 switching, 80334 ten-meter selection, 80335 control, the 242's 80277 VFO, split or dual reception, crystal operation and Triton IV accessory wiring.
---

# Model 242 restoration

Preserve Ten-Tec's circuit, drawing layout and assembly boundaries. Distinguish
factory documentation, saved KiCad connectivity and evidence from the user's unit.

## Establish the evidence

1. Check project instructions, root and child sheets, local libraries and editor
   locks. Consult [the source map](references/source-map.md) for manual pages,
   assembly boundaries, switch conditions and plug variants.
2. Identify the assembly and revision. Compare the board drawing with the main
   block diagram, service text, photos and device datasheets. Use OCR for
   navigation. Enlarge scans to resolve junctions, handwritten values, dashed
   boundaries, view legends and letter case. Cite PDF and printed pages.
   Document discrepancies and label inferred values with their basis.
3. For installation issues, establish the Triton serial number, modification
   status and complete accessory chain before suggesting wiring changes.

## Trace and diagnose

- Record each factory terminal, KiCad reference and pin, root net, intervening
  components and far endpoint. Trace every power and ground branch. Report
  documented harnesses, drawn connections and continuity checks separately.
- Tabulate TX and RX for each relevant MODE. Trace steering diodes through
  the control board to the enabled RF paths. Check indicator contacts
  independently. Repeat for VFO, X-1 or X-2 as applicable.
- For frequency errors, establish band, ten-meter segment, source and OFFSET.
  Distinguish fixed-frequency crystal trim from VFO alignment. Give conditions,
  expected readings and the next diagnostic check before adjustments. Label
  simulations and bench measurements separately.

## Reconstruct and verify

- Keep reviews read-only. Preserve unrelated work and coordinate before
  rewriting documents with active `~*.lck` files.
- Retain factory placement, annotations, terminal order and signal names.
  Use the reference prefix, last two assembly digits, hyphen and factory
  number. Examples include S33-1 on 80333, S34-1 on 80334, Q35-1 on 80335
  and R77-1 on 80277. Apply this to terminals such as J35-1 too. Keep
  chassis parts and front-panel LEDs distinct from board parts.
- Prefer faithful KiCad library symbols, including US small passives. Check
  package pinouts, diode polarity, switch commons and detents. Gang sections
  of the same switch only. Use local symbols where stock parts misrepresent
  the original.
- Compare fresh root netlists and ERC before and after schematic edits.
  Check affected pin memberships and verify switch states separately. Compare
  rendered sheets with the scan for visual changes. Report unavailable checks.
- For board QC, report drawing fidelity, wiring, component data, documentation
  and validation separately. Number corrective actions and identify uncertainties.
