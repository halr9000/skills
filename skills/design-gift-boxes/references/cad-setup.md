# CAD and slicer setup

## Model in build123d

Use [build123d](https://build123d.readthedocs.io/en/stable/) for editable, parametric CAD for FDM printing. Keep the Python model in the project, export the printable parts, and finish in the printer's slicer. Use the same path for simple parts and for assemblies. Make parameters explicit and use named joints or poses where motion needs checking.

## Start CAD

Use build123d in the project's Python environment. Follow the linked build123d docs for installation and exports. Open the exports in a local viewer to inspect the geometry, then use the intended slicer for plates, profiles, and color assignments.

If the user selects their installed text-to-CAD companion for this project, use that local setup for modeling and exports. If it is missing, continue with build123d. Installation or updates to the companion are a separate user choice.

Check the part in its print orientation. Pose other moving parts explicitly when a gate or lock changes joint travel. Check that the exported mesh preserves critical clearances. Use a CAD view for a routine proof and a cutaway or motion sequence when it explains construction.

## First run

1. Identify the printer, nozzle, bed surface, and material. Find the installed CAD app and intended slicer. Check their versions and supported export or slicing commands. If a required tool is missing, explain the blocked step and link the official installer.
2. Use the first real part or joint to check export and slicer import. Confirm scale and slice it with the intended profile. Use a temporary test block only when diagnosing a setup or import problem.
3. Save editable parts and enough information to regenerate the exports, including tool versions and external inputs. Reopen the final slicer project and verify its plates, colors, settings, and toolpaths. If the final profile or slicer is unavailable, provide the editable CAD and available part exports and state which slicing step remains.
