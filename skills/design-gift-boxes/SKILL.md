---
name: design-gift-boxes
description: Design FDM gift boxes with lift-off, sliding, twist, or hinged lids. Choose and check printed joints, then deliver editable CAD, printable parts, and a sliced handoff.
---

# Design gift boxes

Design one box around how the recipient opens it and what they find inside. By default the box assembles and works with printed parts and optional cut filament pins. Any other hardware needs to be part of the brief.

Use build123d for editable CAD and the printer's slicer for plate setup and toolpath checks. The [setup guide](references/cad-setup.md) covers a project Python environment and the optional text-to-CAD companion.

1. **Decide how it opens.** Find out what goes inside, who opens it, and what their fingers should do. Ask only for details that change the design. Research the motif and [mechanism precedents](references/printable-examples.md) when they can shape the lid, grip, or reveal. A lift, slide, or twist can be the whole gesture. If the direction is open, show distinct concepts with the tradeoff that matters for each.
2. **Build the riskiest joint first.** Use [mechanics and printability](references/mechanics.md) to choose how the lid closes and how separate parts attach. For a controlled drag, a closing click, or a second action that releases the lid, see [tactile closures](references/tactile-closures.md). Model what locates, guides, stops, and retains the parts, plus grip and assembly access. Expose the dimensions the user may tune. For a lock, check travel when unlocked and engagement when locked. For a lift-off lid, check seating and finger access. Start with digital checks. Offer a fit sample when it would save a costly full reprint.
3. **Finish the box.** Develop the silhouette, surface, and color around the gesture and contents. For a recognizable motif, pick two or three defining shapes from references and [check one detail at finished size](references/proof-templates.md#motif-check) before repeating it. Keep guides and seating surfaces clear. Choose layer swaps, colored parts, or simultaneous color with [color and plate economics](references/color-and-handoff.md). Check the finished geometry and slicer paths for critical walls, spans, supports, clearances, and color transitions.
4. **Hand over a box the user can print.** Save editable CAD. Put the current editable slicer project at the design folder's root when supported. Reopen and slice it with the intended profile. Use the [project layout](references/project-layout.md) and [proof rules](references/proof-templates.md). Link the print file from the guide, show the actual CAD proof, put labeled swatches beside filament names, and include any assembly steps the user needs. Run the [copy check](references/project-layout.md#copy-check) on the guide and images. Record what the geometry and slice checks established. Put any checks the reader should perform beside the relevant step. Start a print only with explicit authorization.
