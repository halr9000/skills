# Hal's Agent Skills

[![Agent Skills specification](https://img.shields.io/badge/Agent%20Skills-specification-226052?style=flat)](https://agentskills.io/specification)

I’m sharing the agent skills I use and consider ready for other people to try.

## Install

Run this from the project where you want to use the skill. The installer asks which agent to install it for.

```sh
npx skills add halr9000/skills --skill design-gift-boxes
```

Add `-g` to install for your user account. To browse the pack from a terminal, run `npx skills add halr9000/skills --list`.

## <img src="assets/maker.png" width="24" height="24" alt=""> Maker

**[Design Gift Boxes](skills/design-gift-boxes/SKILL.md)**

Design a 3D-printed gift box around the way someone opens it. [Explore print-in-place mechanisms](skills/design-gift-boxes/references/printable-examples.md#touch-references) for a dial that clicks into alignment, a rolling tread or an iris that frames the gift. Use the [size presets](skills/design-gift-boxes/references/sizing.md) for gift cards, folded cash, jewelry, and small keepsakes. Check the riskiest joint in build123d and [review the modeled artwork at finished size](skills/design-gift-boxes/references/proof-templates.md#motif-check). Compare color options in the slicer before handing over editable CAD and the print project.

Each model opens in a browser from `index.html`. The gallery starts with the latest render and can include concept art and a rotatable 3D preview. The page lists print settings, filament colors, plate layouts, assembly steps and a dated design log. Each revision links to its files by type, with an icon and a text label.

The agent uses Python 3.11 or later to [generate the page](skills/design-gift-boxes/references/project-layout.md#generate-the-page) from `source/page.json`. You can view it offline and download the 3MF. When the page and project are hosted together, you can also open the project in Bambu Studio.

Use the [printed-joint guide](skills/design-gift-boxes/references/mechanics.md) to choose how a lid closes and how trim attaches. Check [where both hands grip the box](skills/design-gift-boxes/references/mechanics.md#check-both-hand-positions) before finishing the shape. If you already have a print that feels right, [measure its joints](skills/design-gift-boxes/references/mechanics.md#learn-from-a-print-that-feels-right) and use [fit samples](skills/design-gift-boxes/references/mechanics.md#calibrate-a-family-of-joints) for the dimensions that still need checking. The [CAD setup guide](skills/design-gift-boxes/references/cad-setup.md) covers build123d in your own Python environment. If you prefer a managed build123d setup, [text-to-CAD](https://github.com/earthtojake/text-to-cad) is an optional third-party companion you can review and install separately.

The [Bambu PLA examples](skills/design-gift-boxes/references/mechanics.md#bambu-pla-starting-points) give starting clearances for pivots and captive wheels based on prints checked by hand on a P1S. The source projects include P2S and A1 profiles.

The [tactile closure guide](skills/design-gift-boxes/references/tactile-closures.md) covers sliders, buttons and dials. For a twist lid, [compare where the spring engages and releases](skills/design-gift-boxes/references/tactile-closures.md#compare-the-click-through-the-full-turn) as you turn the ring.

The [slicer handoff guide](skills/design-gift-boxes/references/color-and-handoff.md) covers plate sequence, support previews, and layouts that reduce bed clears. The [project layout guide](skills/design-gift-boxes/references/project-layout.md) covers single-part repair plates.

For a picture on a flat surface, [choose between an integrated top, a separate lid and a captured inlay](skills/design-gift-boxes/references/color-and-handoff.md#plan-the-artwork-before-cad) before modeling the shell. Use [Filament Studio](https://github.com/halr9000/filament-studio) to preview the picture with your filaments and plan the color changes.
