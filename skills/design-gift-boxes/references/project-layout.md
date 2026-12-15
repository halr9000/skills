# Model folders and pages

Keep the design folder name stable. Create subfolders as needed. The only file at the root is `index.html`. Omit the README and separate guides.

```text
Maple Box/
  index.html
  art/v01-concept.png
  renders/v02-closed.png
  renders/v02-open.png
  models/v02-maple-box.3mf
  models/v02-preview.stl
  models/v02-parts/lid.stl
  source/page.json
  source/v02/build.py
  checks/v02/assembly.json
```

Use lowercase kebab-case for new asset names. Start with the two-digit revision, then the subject. For alternatives within one revision use `v01-01-maple.png`, `v01-02-oak.png`. Group individual parts by revision. Keep STEP, STL, 3MF and other geometry out of source. Put slicer profiles, temporary slices, measurements and logs in checks. Resolve exports from the design folder so rebuilding never drops models beside scripts.

Increment once per shared design change, including a new concept, geometry change or revised plate layout. Use the same number on everything produced together. Keep earlier iterations in place. Reference unchanged art by its original name. A typo or new view of unchanged geometry keeps the revision. During migration back up the originals outside the folder, preserve build instructions in source, update incoming links, compare print file hashes and record any renumbering. Use recorded times or identify file modification times in the log. Never invent dates.

## Generate the page

Copy [the starter](../assets/page.json) to `source/page.json` once. Edit only the data. Run `python "<skill>/scripts/index.py" "<design>"` with Python 3.11+ from any folder. Use the installed skill directory for `<skill>`. Open the resulting index offline. No server or npm install is needed for the gallery.

- Start with title, description paragraphs, gallery pairs and log. Use relative paths with forward slashes. Each gallery pair is a file and a short caption that also serves as alt text. Put the current render first, then other useful views and labeled concept art. Before CAD, lead with the concept.
- Append log rows oldest first. Each row holds revision, ISO timestamp with UTC offset, what changed and why, then optional file paths. The last row selects the current revision. The page shows newest first. Keep old print links in the log only. Supply plain paths, one per resource. The generator adds icons and labels in a fixed order from concept art through renders, models, print projects, source and checks. Use descriptive filenames for views and variants.
- For a model, add `"mesh":"models/v02-preview.stl"` for an offline orbit view. Export a compact binary STL in assembled coordinates with outward normals, Z up and front toward negative Y. The viewer embeds it in the index. Leave it out for large meshes or loose parts. Always include a render.
- Add `"project":"models/v02-maple-box.3mf"` for the editable project. Use a static page. When served over HTTP(S), link to the project with Studio’s built-in protocol. For local files, link the 3MF directly. Never install a handler, add a launcher, start a server or upload a project.
- Optional fields use the shapes below. Omit unknown values and unused sections. Keep the listing below the gallery. Describe the model, what fits and how it opens in plain language. Omit eyebrows, status lines and generic testing disclaimers. Keep evidence in checks. Use profile fields for printer, bed, nozzle, layer height, walls, infill, supports, material, time and weight when known. The page counts plates and colors. List swatches in filament order and use per-plate time and weight from the slice. Name the parts and orientation for each plate. Add assembly for separate parts that must join or align. Multiple plates of independent objects need only plate instructions. Give insertion direction, retention and a final functional check. Put a needed fit test before assembly.
- For repairs, keep the matching full project and link a clearly named repair plate via `links`. State which revision it fits, what to retain and what still needs testing. Preserve interfaces to printed mates.

```json
{
  "profile":{"Printer":"Bambu Lab P1S","Nozzle":"0.4 mm","Layer height":"0.20 mm","Material":"PLA"},
  "print":["Print the tray upright without supports."],
  "colors":[["#C39363","Maple PLA"]],
  "plates":[["42 min","Tray and lid, openings up."]],
  "assembly":["Slide the lid into both rails from the thumb notch.","Pull it back to check that it moves freely."],
  "sample":["models/v02-fit-sample.3mf","Optional rail test","Slide the strip along the rail and check for binding."],
  "checks":"The rails clear in CAD. Sliding friction remains untested.",
  "links":[["source/v02/build.py","CAD source"]]
}
```

## Copy check

Open the index at desktop and phone widths. Try each view, the full-size images and every file link. Check that the first image, project and profile describe the same revision. Read the description on its own as a model listing. Keep the use, size, gesture and relevant printing constraints. Cut stage narration, unsupported claims and repeated captions. Apply No AI Slop when installed. Check text in the images too. Keep personal queues in the batch workspace.
