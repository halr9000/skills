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

Design a 3D-printed gift box around the way someone opens it. Use the [size presets](skills/design-gift-boxes/references/sizing.md) for gift cards, folded cash, jewelry, and small keepsakes. Check the riskiest joint in build123d and [review the modeled artwork at finished size](skills/design-gift-boxes/references/proof-templates.md#motif-check). Compare color options in the slicer before handing over editable CAD, a CAD proof, and an offline print and assembly guide.

Use the [printed-joint guide](skills/design-gift-boxes/references/mechanics.md) to choose how a lid closes and how trim attaches. If a lid prints loose, [check the fit with a small sample](skills/design-gift-boxes/references/mechanics.md#fit-check-before-a-full-lid) before reprinting it. The [CAD setup guide](skills/design-gift-boxes/references/cad-setup.md) covers build123d in your own Python environment. If you prefer a managed build123d setup, [text-to-CAD](https://github.com/earthtojake/text-to-cad) is an optional third-party companion you can review and install separately.

For lids that glide with resistance, click into place, or open with a button or dial, see [tactile closures](skills/design-gift-boxes/references/tactile-closures.md).

The [slicer handoff guide](skills/design-gift-boxes/references/color-and-handoff.md) covers plate sequence, support previews, and layouts that reduce bed clears. The [project layout guide](skills/design-gift-boxes/references/project-layout.md) covers single-part repair plates.

For layered filament artwork on a lid or insert, use [Filament Studio](https://github.com/halr9000/filament-studio).
