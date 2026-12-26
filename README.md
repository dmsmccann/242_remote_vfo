# Ten-Tec Model 242 Remote VFO

The Model 242 gives the Ten-Tec Triton IV a second tuning dial. You can
leave the Triton tuned to one frequency and use the 242 to find another.
Then you can switch between them, listen on both, or listen on one and
transmit on the other. The Triton still does all the receiving and transmitting.

**VFO** stands for *variable frequency oscillator*. It generates the signal
the radio uses to tune to a station. The Triton has one inside it, and the
242 adds a second one in a separate box. On the front panel, **TRITON**
means the radio's own tuning signal and **REMOTE** means the one from the 242.

## From pin 8 back to pins 6 and 7

The 242 sits in the middle of the Triton's tuning circuit. With the 242
connected, the Triton sends its own VFO signal out through the accessory
socket to **pin 8 of the 242 cable plug (P1)**. The 242 can send that
signal back, substitute its own, or send both back together. All three
choices use the **same return line on P1 pins 6 and 7**.

The signal on that line is what the Triton's *mixers* use to set the
frequency you hear or transmit on. The antenna signal and microphone
audio stay in the Triton. Only the tuning signal makes this round trip.

```text
                         Inside the 242

Triton VFO ── P1 pin 8 ──► Triton buffer ──┐
                           Q35-6           │
                                           ├── OUT ── P1 pins 6 and 7 ──► Triton mixers
242 dial ───┐                              │
X-1 crystal ├── REMOTE ──► 242 buffer ─────┘
X-2 crystal ┘              Q35-5
```

Each path has a **buffer**, a transistor stage that passes the tuning
signal along while keeping the two sources from loading each other.
The [80335 control board](80335_control.md) switches power to the buffers
and the corresponding source output stages. The main oscillators can
keep running, ready for the next change between receive and transmit.

- **Triton path.** The 242 sends switched power (`ETRI`) back on P1 pin 5
  to enable the Triton's VFO output. The signal coming in on pin 8
  (`RFTRI`) passes through T35-2 and C35-8 to buffer Q35-6.
- **242 path.** A separate switched supply (`EREM`) enables the source
  selected by REMOTE and powers Q35-5. The selected signal (`RFREM`)
  passes through T35-1 and C35-6 to that buffer. With only this path
  enabled, the Triton dial has no effect on the returned signal.
- **Common output.** The two buffers feed a junction through R35-15
  and R35-12. Capacitor C35-7 passes the radio-frequency signal to
  `OUT` while blocking DC. Pins 6 and 7 are joined here, so there is
  no separate pin for each dial or for each direction of operation.

## How MODE chooses what goes back

The Triton tells the 242 when you key the transmitter. **P1 pin 3**
(called lowercase `t` on the drawing) rises from about 0.2 V on receive
to 10.4 V on transmit. Q35-1 and Q35-2 turn that change into two control
signals, `R` for receive and `T` for transmit.

The [80333 switch board](80333_switch.md) routes whichever control
signal is active through the MODE switch and its steering diodes.
The resulting commands go back to 80335, where Q35-3 switches on
the Triton path and Q35-4 switches on the 242 path. This is how one
MODE setting can select a different dial as soon as you press the
microphone button.

The table shows **what appears on pins 6 and 7**. The yellow RX lights
and red TX light show the two choices before you key the transmitter.

| MODE | Receiving | Transmitting | What changes when you key |
| ---: | --- | --- | --- |
| 1 | Triton | Triton | The pin 8 signal passes through the 242 and back in both states. |
| 2 | 242 | 242 | The 242 supplies both states. The pin 8 path stays off. |
| 3 | 242 | Triton | The 242 path turns off and the pin 8 path turns on. |
| 4 | Triton | 242 | The pin 8 path turns off and the 242 path turns on. |
| 5 | Both | Triton | Both buffers pass signals on receive. Keying turns off only the 242 path. |
| 6 | Both | 242 | Both buffers pass signals on receive. Keying turns off only the Triton path. |

Release the button and the circuit returns to the receiving column.
In modes 5 and 6 the two tuning signals travel together on the same
wire. Each lets the receiver pick up a different station. You hear
both through one speaker, and the stronger station can cause the
receiver's automatic gain control to turn down both signals. Only
one tuning signal remains during transmission.

## Following one contact through MODE 4

Suppose a station is calling on 14.200 MHz and listening for replies
5 kHz higher. This is called *split operation*. Set both BAND switches
to 20 meters, REMOTE to VFO and MODE to 4. Tune the Triton to 14.200 MHz
and the 242 to 14.205 MHz. The yellow RX light shows TRITON and the
red TX light shows REMOTE.

On 20 meters the tuning signal is 9 MHz below the dial frequency.
The Triton's mixers account for that 9 MHz difference.

1. **Listen.** The Triton sends 5.200 MHz into pin 8. Q35-6 passes
   it back on pins 6 and 7. You hear the station on 14.200 MHz.
2. **Press the microphone button.** Pin 3 goes high. The 242 switches
   off Q35-6 and enables Q35-5. The same return wire now carries
   5.205 MHz from the 242, so you transmit on 14.205 MHz.
3. **Release the button.** Pin 3 goes low. The 5.200 MHz signal from
   pin 8 returns to the mixers and you hear the station again.
   Neither dial has moved.

## Choosing the 242 frequency

The **REMOTE** switch gives you three choices. **VFO** uses the
[80277 VFO](80277_vfo.md) controlled by the 242 dial.
**X-1** and **X-2** each select an optional crystal that sets one fixed
frequency. A crystal is handy for a regular on-air meeting because you can
return to that frequency without moving the dial. The matching red light
shows which socket you selected. That socket needs a crystal for the
position to work.

Set the **BAND** switches on the Triton and the 242 to the same band.
If you use a fixed crystal, its operating frequency must also match the Triton's band.
The **OFFSET** knob on the Triton shifts only the Triton's own tuning.

On **10 meters**, the two units can use different parts of the band.
The [80334 selector](80334_ten_meter.md) selects a half-megahertz range for the dial.
The two factory-installed crystals cover 28–29 MHz. Optional Models 212
and 213 extend coverage to 29.5 and 30 MHz respectively. These crystals
change the dial's range and are separate from X-1 and X-2.

## Reading the schematic

The pin numbers above refer to the 242's **P1 cable plug** at the
Triton end. The rear socket on the 242 is **S1**. In the saved schematic
S1 pin 6 carries OUT and S1 pin 7 is open. Check the accessory arrangement
before tracing a physical cable, especially with a Model 244 in the chain.

## About this project

This is an independent KiCad reconstruction of Ten-Tec's design for
study and restoration. Start with the [main schematic](242_remote_vfo.kicad_sch)
to see how the boards connect. The board guides above cover individual
circuits and troubleshooting. The [component references](datasheets/README.md)
and [simulation notes](spice/README.md) give more detail.

The operating descriptions follow Ten-Tec's *Model 242 Remote VFO*
owner's manual, part 74065, pages 1–4. The buffer references follow the
80335 drawing on page 6 and the KiCad schematic. The text on page 3
reverses Q5 and Q6 relative to that drawing.

For installation, check the
Triton's modification history and the accessory wiring against the
manual and service note SN-1-540. The simulation results describe the
model. This project has yet to verify operation on the physical equipment.
