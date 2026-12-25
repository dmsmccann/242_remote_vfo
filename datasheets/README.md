# Ten-Tec 242 component references

See the [local 242 manual](../literature/242%20Remote%20VFO%20Owner%20Manual.pdf)
pp. 4-7 and the 540 manual p. 3-13. The 540 drawing labels the complete VFO
80289 and the oscillator circuit board 80277. References below follow those
factory drawings. The PDFs came from the 540 datasheets folder.

| Datasheet | Factory application | SPICE files |
| --- | --- | --- |
| [2N5486](Motorola_2N5486_2N5484-D_1997.pdf) | 80333 Q1 and VFO Q1/Q3 | [2N5486.lib](../spice/models/2N5486.lib) |
| [MPS3693](Motorola_MPS3693_DiscreteSemiconductorData_1974.pdf) | 80333 Q2, reading of handwritten label | [MPS3693.lib](../spice/models/MPS3693.lib) |
| [MPS6514](Motorola_MPS6514_DeviceData_undated.pdf) | 80335 Q1/Q2 and VFO Q2/Q4 (6514), VFO Q5 (6512) | [MPS6514.lib](../spice/models/MPS6514.lib) [MPS6512.lib](../spice/models/MPS6512.lib) |
| [MPSU01](Motorola_MPSU01_TechnicalData_undated.pdf) | 80335 Q3/Q4 | [MPSU01_fitted.lib](../spice/models/MPSU01_fitted.lib) |
| [2N3866](RCA_2N3866_File80_1974.pdf) | 80335 Q5/Q6 | [2N3866.lib](../spice/models/2N3866.lib) |
| [1N4154](Fairchild_1N4154_DiscretePowerAndSignal_1998.pdf) | VFO D1, provisional for 80333 D1-D5 and D7 | [1N4154.lib](../spice/models/1N4154.lib) |
| [1N4728A](DiodesInc_1N4728A-1N4761A_DS18007_2015.pdf) | 80333 D6, 1N4739A as a 9.1 V proxy | [DI_1N4739A.sub](../spice/models/DI_1N4739A.sub) |
| [MV2201](Motorola_MV2201_DiscreteSemiconductorData_1974.pdf) | VFO D2/D3 | [MV2201.lib](../spice/models/MV2201.lib) |
| [MC1496](onsemi_MC1496_MC1496-D_Rev11_2025.pdf) | VFO IC1 | [MC1496P.sub](../spice/models/MC1496P.sub) |

The MPS6514 PDF covers MPS6512 through MPS6519. Confirm 80333 device markings
on the unit before ordering replacements. The factory specifies D6 by voltage.
The diode proxies do not establish the original part numbers or ratings.

For 80333 X-1/X-2, manual p. 2 specifies HC-6/U, fundamental mode, parallel
resonance and 20 pF load. The 244 HC-49/U sheet describes a different holder.
For 80334 use pp. 2, 4 and 5 for socket positions and Model 212/213 options.
No matching HC-6/U, original panel LED, lamp, custom rotary switch or 80335
transformer datasheets were identified in the supplied collections.

See [model assumptions and checks](../spice/models/README.md).
