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

Design a 3D-printed gift box around the way someone opens it. Model and check the riskiest joint first in build123d, then finish the box and slice it with the intended printer profile. The handoff includes editable CAD, a CAD proof, and an offline print and assembly guide with a link to the editable slicer project when supported.

The [CAD setup guide](skills/design-gift-boxes/references/cad-setup.md) covers the text-to-CAD companion and how to use build123d in your own Python environment.

For layered filament artwork on a lid or insert, use [Filament Studio](https://github.com/halr9000/filament-studio).
