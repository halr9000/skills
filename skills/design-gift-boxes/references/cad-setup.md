# CAD and slicer setup

## Model in build123d

Use [build123d](https://build123d.readthedocs.io/en/stable/) for editable, parametric CAD for FDM printing. Keep the Python model in the project, export the printable parts, and finish in the printer's slicer. Use the same path for simple parts and for assemblies. Make parameters explicit and use named joints or poses where motion needs checking.

## Start CAD

1. Discover the text-to-CAD `cad` skill and check whether `cad --version` works. If both are ready, read its setup instructions and run the first useful build123d part or joint. Let that skill handle the environment, viewer, geometry checks, and exports. `cad run` detects `import build123d` and uses uv to provision it in its managed environment.
2. If the skill or CLI is missing, recommend installing or finishing setup for [text-to-CAD](https://github.com/earthtojake/text-to-cad) before CAD. Say what is missing and explain that it supplies the build123d environment and viewer. Let the user handle installation. Continue with the brief and concepts while they decide. If they choose to proceed without the pack, use their project Python environment with build123d.
3. Keep the gift-box decisions here. This skill sets the opening gesture, fit and print requirements, proof, and editable slicer handoff. Follow the companion skill for CAD commands when using it. Use the intended slicer for plates, profiles, and color assignments.

- The text-to-CAD `cad` skill covers build123d parameters, posing, interference checks, and exports. It can also flag thin walls, overhangs, and bridges in exported STLs from other CAD tools. Check the part in its print orientation. Pose other moving parts explicitly when a gate or lock changes joint travel. Check that the exported mesh preserves critical clearances.
- Reach for `print3d` only when an OrcaSlicer or G-code handoff is needed.
- Reach for `render` only when a cutaway or motion sequence would explain construction. Use a CAD view for a routine proof.

## First run

1. Identify the printer, nozzle, bed surface, and material. Find the installed CAD app and intended slicer. Check their versions and supported export or slicing commands. If a required tool is missing, explain the blocked step and link the official installer.
2. Use the first real part or joint to check export and slicer import. Confirm scale and slice it with the intended profile. Use a temporary test block only when diagnosing a setup or import problem.
3. Save editable parts and enough information to regenerate the exports, including tool versions and external inputs. Reopen the final slicer project and verify its plates, colors, settings, and toolpaths. If the final profile or slicer is unavailable, provide the editable CAD and available part exports and state which slicing step remains.
