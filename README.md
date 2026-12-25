# DESK//01

**A screen-free physical focus timer, built from repurposed hardware.**

![DESK//01 enclosure concept, not a photograph of the finished product](enclosure/DESK01-preview-v2.png)

DESK//01 turns an original Raspberry Pi and PiFace Digital expansion board into a standalone desk timer. Four tactile buttons select a focus session; a six-light progress bar counts down without a screen, phone, network connection, or keyboard.

## Features

- 5, 10, 15 and 30-minute presets.
- Six onboard LEDs for progress, with a blinking final-minute warning.
- Repeating completion animation until acknowledged.
- Long-press cancellation, boot animation and a two-button safe shutdown gesture.
- Automatic startup with systemd; only power is needed once configured.
- Custom two-piece enclosure designed in OpenSCAD (first-fit prototype).

## Hardware

| Component | Used for |
| --- | --- |
| Raspberry Pi 1 Model B Rev 2 | Linux host |
| Original 26-pin PiFace Digital | Four buttons and onboard LEDs over SPI |
| SD card | Raspberry Pi OS Lite / Raspbian |
| Suitable micro-USB power supply | Standalone power |

The two PiFace relay-linked LEDs are deliberately excluded. No relays, external displays or external loads are required. Do not wire mains voltage to the board.

## Controls

The button row, from the USB/Ethernet end toward the SD card end, is labeled **30 / 15 / 10 / 5** on the enclosure. Press and release a button to start from idle. Hold one button for approximately 1.2 seconds to cancel. When the timer finishes, press a button to clear the animation.

Hold **15 + 30** together for five seconds to request a safe shutdown when the included systemd configuration is installed. The light bar steps down and goes dark; this indicates a shutdown request, not that power removal is safe yet. Wait for the Pi to finish shutting down, check that SD-card activity has stopped, and allow another 20–30 seconds before disconnecting power. The red power light may remain lit. Start the device again by reconnecting power; wait for the startup sweep. On the tested old Pi this can take around two minutes.

## Implementation

- Python 3 and `pifaceio` for PiFace SPI input/output.
- Monotonic clock, input debouncing, and an idle/running/done state machine.
- Six LEDs mapped to bits 2–7; relay outputs stay off.
- systemd restarts the timer on failure and performs a fixed power-off action only after exit status 42.

## Setup

See [INSTALL.md](INSTALL.md) for a fresh-device installation. Existing working installations do not need to be overwritten.

## Enclosure

[Editable OpenSCAD source and printable STL files](enclosure/) are included. The enclosure render illustrates the proposed design, not a finished physical print. Nominal dimensions: 76 × 108 × 42.6 mm. Board clearance and button alignment must be checked on a first-fit print before considering the shell complete.

## Project status

- **Hardware prototype:** tested on the original Pi and PiFace, including a real timed session, completion animation, power-only startup, and shutdown gesture.
- **Repository source:** reconstructed from the original setup and update commands; not yet compared byte-for-byte against the installed file.
- **Enclosure:** STL geometry checked; physical print and fit pending.
- **Development:** built by Jage Jennings with AI-assisted coding and CAD guidance.

No cloud account or subscription is required to run the timer.

## Offline tests

Run `python3 -m unittest discover -s tests -v` on a computer with Python 3. The five tests simulate all four presets, startup, cancellation and shutdown gestures without accessing SPI or powering off the machine. These are software checks, not a replacement for testing on the actual hardware.
