# Project folders and guide

The folder name defines the project name and file prefix. Keep it stable across revisions. Default to lowercase names for files and folders. Follow established conventions where they apply, such as `README.md` and `AGENTS.md`. The layout needs no agent instructions file unless the project calls for one. Use ordinary capitalization in visible titles.

```text
project name/
  project name - v02.3mf
  guide.html
  README.md
  cad/
    project name - v02.py
    validation/
  images/
    project name - concepts - v01.jpg
    project name - cad proof - v02.jpg
  archive/
    v01/
      project name - v01.3mf
      project name - cad proof - v01.jpg
      cad/
```

Keep exactly one current print package at the project root once there is a printable release. For a concept-only project, the guide is the entry point. Create subfolders as files arrive. Put active models, source dependencies, scripts and validation in `cad/`. Put concept boards and proofs in `images/`. Use versions in filenames so current files can sit in flat folders.

Concept boards and CAD have separate version sequences. Match each proof and print package to its CAD revision. Use a numbered edition suffix such as `- r02` for a proof-only revision. When a release is superseded, put its print package, matching proof and source together in `archive/vNN/`. Keep superseded image editions there as applicable. Keep any optional sample linked from the relevant guide section.

When a part fails and its mates are already printed, preserve their interfaces and offer a labeled single-part repair plate. Link it from the repair steps in the guide and list which part revision it replaces, which mates it fits, and what remains physically untested. Keep the current full-box package as the main print link.

## README

Use this pattern. Update the links when the current release changes. Keep instructions in the guide.

```markdown
# Project Name

[Open the guide](guide.html) · [Editable CAD v02](cad/)
```

Include the CAD link once it exists.

## HTML guide

Start with [guide.template.html](guide.template.html). Use relative links and local media so the project works offline and can move as one folder. Show the current concept or actual CAD proof at a useful size, link to the full-size file, and add other images where they explain a choice, motion or join. Give each image useful alt text. Mark concept art as a concept. Use the [proof rules](proof-templates.md) for the image and its copy.

Once a release is sliced, link to the root-level 3MF near the top. Follow the proof with print instructions for that revision. State the verified profile, plate order, filament, supports and estimate when known. Add assembly only when needed, with a picture or short steps for unfamiliar joins. Place a swatch immediately before each named filament in reading order, including each material in a layer-swap sequence. Use the known filament or slicer color and keep the name visible. A palette without names is useful in concept art, where the colors are suggestions. Omit unavailable sections and put previous versions out of the main path, such as in a collapsed history. Keep personal queues and printer routines in the batch workspace.

Reuse the template's swatch markup and replace the sample name and color with the project values.

```html
<span class="filament"><span class="swatch" style="--filament:#d45926" aria-hidden="true"></span>Marquee orange</span>
```

## Copy check

Before delivery, open the README, guide and rendered images at their reading sizes. Apply No AI Slop to titles, buttons, labels, captions and prose if installed. Use the checks below in any case. For each line, name what it helps the reader find, choose, print, assemble or check. Delete the line if it only narrates the stage of work, repeats an adjacent image or link, or fills a slot in the template. Remove the empty slot. Write the action or design-specific fact directly and put it beside the relevant part, plate or step.

Keep evidence in revision records. Bring it into the guide when it changes a decision or gives the reader a check to perform. Put that information by the relevant print or assembly step. Read the guide aloud once for jargon, slogans, clipped fragments and generic claims. Inspect the rendered images too. Text baked into a proof counts as copy.
