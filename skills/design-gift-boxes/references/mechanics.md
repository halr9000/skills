# Mechanics and printability

## Choose the retention path before modeling it

Compare at least two plausible join strategies when the fit or theme is novel, and check primary sources for the proposed geometry and print process. Map insertion, seating, retention, release (if desired), and the load path. Make the insert register against hard locating faces or lugs; do not make a tiny flexure resist all peel or shear.

| Approach | Use it when | Reject or change it when |
| --- | --- | --- |
| Fixed hook + flexible catch | Flush badge or crown, one end can toe in and the other click | The thin artwork would need to flex; put the spring in a hidden frame or shell instead |
| Sliding dovetail/keyhole + detent or captured end cap | Long curved face with a clear assembly direction; positive retention with little flex | Start can't be reached, later assembly blocks travel, or the undercut prints as a long unsupported shelf |
| Compliant friction ribs or split pins + hard stop | Small removable trims; easy-to-tune feel | Friction alone won't resist peel, wear or a foreseeable drop; add a positive catch |
| Annular lip, quarter turn or coarse thread | Rounder forms where fingers can actually turn; visible mechanical action | Pinch, poor grip, too-fine lead, cross-threading or a forced secondary wrist motion |
| Pinned hinge, captured slider, geared or cam reveal | A particular motion fits the theme; a printed or filament pin can be retained | End stops, pin creep, trapped supports, joint separation, inaccessible fingers, or a load path across weak layers |

Use a generous root fillet, a gradual lead-in, a beam long enough to flex, and where appropriate taper it toward the tip. Orient the beam so extrusion runs along its length instead of relying on interlayer adhesion at the root. Check that the catch relaxes after seating, has clearance behind its full deflection, and has a deliberate release or printed assembly order. Filament blends, repeated use and print orientation change allowable strain. A rectangular-beam screen, ε ≈ 1.5*t*δ/L², is only a first estimate; cycle the printed mechanism in the final material. Prefer robust catches and broad load paths over a high-interference press fit in brittle PLA.

If making a fit sample, measure the actual mating dimensions. As a *coupon sweep* for a small 0.4 mm-nozzle FDM slip fit, try 0.15 / 0.25 / 0.35 mm gap **per side** (0.30 / 0.50 / 0.70 mm total width). Add a looser option if the path is long or printers vary. Test detent projection independently of the running clearance. Print face, axes, line widths, first-layer treatment and materials must match the final pair. For a 1.75 mm filament hinge, measure the pin, if sampling, print candidate bores in the real orientation (e.g. 1.95, 2.10, 2.25 mm for a 1.75 mm pin), check fold/stop positions, and trap pin ends. These numbers are experiments, not defaults for every printer.

When an exterior view hides a snap, show a section through the seated catch and a view or arrow that explains insertion. If you print a fit sample for two-sided inlays, reproduce the full stack with both panels, their catches, and the intervening wall. Check that both catches engage and both faces sit flush when assembled.

## Supports, finish, and ergonomics

- Mark the show face, finger contacts, seam, print-bed face and hidden faces for *each part*. Test reach and grip when closed, partially open, and loaded. Locate thumb scoops, knurling or flutes at the contact, with a stable opposing grasp; avoid sharpness, pinch points and exposed catches. Include a way to retrieve the cash without tweezers.
- Prefer geometry where each layer grows off the last. Start with approximately 45° **from horizontal** for unsupported visible slopes, not a guarantee. Use chamfers instead of steep downward fillets, peaked/teardrop roofs above side holes, tapered hook noses, and local short bridges anchored at both ends. Split or reorient before adding large bridges or supports; test any critical bridge on the real printer in the same direction.
- Inspect the first unsupported line and the worst span in Actual Preview, not just slicer warnings. For 0.4 mm FDM, aim for two extrusion lines for robust thin raised geometry and clearance/grooves the toolpath actually retains; use real line width, not nozzle diameter alone. A thinner layer improves Z, not XY. Include first-layer lead-in / elephant-foot compensation where mating surfaces touch the bed; keep fuzzy/textured finish away from guides.
- Allow supports only where removal is reachable, damage is hidden and the functional seating surface still works. No trapped supports in a sleeve, track, pin bore, or captive mechanism. Clear a mating surface of strings/supports before fit testing; do not force it.

## Printed pivots, pins, and locks

- Use a printed shoulder or broad journal to carry lid loads. Retain a straight filament pin with a blind end and a printed plug or an assembled wall at the insertion end. Check migration, assembly access, and play throughout the motion. Where the lid rotates on a vertical axis, consider a headed printed axle captured during assembly.
- For a gated track, test both locked retention and unlocked travel with the final printed catch shape. Check the minimum overlap under lid lift and play. Use a hard stop to limit motion and a separate detent when tactile indexing is needed.
- Design each coupon around the actual failure mode. A rail section checks local running clearance. Use a representative travel length or full joint when bowing, bind, or alignment over distance matters. A catch coupon should include the real entry, capture and release geometry plus access for assembly. Match stock, profile, and orientations, and record which variant passed.

## Validation and sources

Record the CAD, slicer, and physical checks separately. In CAD, check cross-sections, interference (including one intentional failure pose), insertion sweep, relief seating, loading, stops, and reach. Record what the slicer produced on the final plate. Mark physical fit as untested until you have checked seating, feel, cycling, and retention on printed parts.

- [Covestro snap-fit guide](https://solutions.covestro.com/-/media/covestro/solution-center/brands/downloads/imported/1556891135.pdf) and [Formlabs printed snap-fits](https://formlabs.com/blog/designing-3d-printed-snap-fit-enclosures/): fillets, strain and load path. Do not transfer molded-resin or resin-printer tolerances directly to FDM.
- [Prusa design for FDM](https://help.prusa3d.com/article/modeling-with-3d-printing-in-mind_164135), [bridge tuning](https://help.prusa3d.com/article/poor-bridging_1802) and [support guidance](https://help.prusa3d.com/article/support-material_1698): orientation, short bridging and accessibility.
