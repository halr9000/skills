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

Design a 3D-printed gift box around the way someone opens it. The skill covers concept boards, printed closures and cut-filament pins, snap-in ornament, CAD proofs, and an editable Bambu Studio 3MF with an offline print and assembly guide. Bring a CAD tool, the actual printer profile, and Bambu Studio for the final plate checks.

### Filament Studio

Use [Filament Studio](https://github.com/halr9000/filament-studio) when a lid or insert calls for a photo or illustration in layered filament. I built it to preview the image in your filament palette, then hand off an editable 3MF to Bambu Studio on supported setups. Use your CAD tool for the box and its moving parts.

[See the source image and finished print](https://github.com/halr9000/filament-studio#from-image-to-print) · [Install with Pinokio](https://github.com/halr9000/filament-studio#install-with-pinokio)
