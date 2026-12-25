DESK//01 | ENCLOSURE — FIRST FIT PROTOTYPE V2

Rev 2: button labels now read 30 / 15 / 10 / 5 from top (USB end) to bottom (SD end).
Design: two-piece matte charcoal shell; nominal outside 76 x 108 x 42.6 mm
with 2.4 mm walls. Lid rests in a locating lip; lift it to service the device.
Two printed locating posts match the published Pi Model B Rev 2 mounting holes.
The open finger well exposes the four PiFace buttons, top light window exposes
the LED row, and the end openings allow the full-size SD card and micro-USB
power cable access. Other side openings accommodate the Pi's original ports.

THIS IS A DIMENSIONED FIRST PROTOTYPE, NOT A VERIFIED PHYSICAL FIT.
The board footprint and Pi mounting hole positions are reference dimensions.
Stack height, button and LED offsets, protruding connectors and SD clearance
were estimated from the provided photos, so a physical fit check is essential.
Do not force the board, HAT, SD card, power cable, or lid into the enclosure.
Only fit while safely shut down and unplugged. No metal fasteners are required
for the locator pegs, and no conductors should contact the PCB underside.
Confirm the case does not contact the PiFace components or hold any button down.
Leave ventilation clear.

Files:
- DESK01-enclosure-draft.scad: editable OpenSCAD source; choose part "assembly",
  "exploded", "base", or "lid_print" in the file. All dimensions in millimeters.
- DESK01-base-PROTOTYPE.stl: upright printing orientation.
- DESK01-lid-PROTOTYPE.stl: top-facing-down printing orientation for the lip.
- DESK01-preview-v2.png: CAD render, includes approximate electronics
  visualization. The lettering is engraved in the printable lid.
- No electronics models are included in the printable STL parts.

Suggested initial print: PLA or PETG, 0.20 mm layer, 3 perimeters, 15–20% infill.
Use the slicer's preview to determine if supports are needed around access
openings. Print a low-cost test fit first before printing both full-height parts.
Adjust H, bx/by, button and LED slots, fit_gap and port cutouts in the SCAD file.
Both STL meshes checked as closed, one connected region, with no non-manifold
or boundary edges; this is a geometry check, not a guarantee of physical fit.

Reference:
Pi Rev 2 mounting holes https://www.raspberrypi.com/news/upcoming-board-revision/
PiFace Digital footprint https://www.electronicoscaldas.com/datasheet/PiFace-Digital-Datasheet.pdf#page=2
