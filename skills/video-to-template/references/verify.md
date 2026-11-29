# Check and deliver the project

> **Reel Studio translation (read first).** This reference is ported from OpenMotion, which authored HyperFrames HTML in its own cloud Studio. In Reel Studio the engine is **raea**; read every engine term through [raea-engine.md](../../production/references/raea-engine.md): `index.html` / `compositions/*.html` / `data-composition-src` → the raea `src/Video.tsx` and its registered compositions and component files; root variables / Studio Variables panel → `src/data/`; HyperFrames `lint`/`timeline`/`info` → `raea check --quick` + a still render; `hyperframes render` / `openmotion_export_request` → `raea render` + `production/scripts/verify_export.py`; `openmotion_get_project` → reading the video folder; `openmotion_import_assets` → copying into `src/media/` with a `sources.json` row; GSAP timelines → frame-pure `interpolate`/`spring`; Canvas/WebGL hosts → a `<canvas ref>` callback or three.js in raea. The method (what to measure, keep, check and record) applies unchanged.

Native directory workflow: run the pinned CLI lint/timeline/info and render commands in the project directory, then inspect the actual output. The MCP calls below are alternatives for projects managed by the plugin, not requirements for portable projects.

## 1. Inspect the project

Run `raea check --quick src/Video.tsx`, render stills at the key times (`raea render src/Video.tsx --at …`), and fix actual errors. Things the original genuinely has (its colours, its small text) stay when they're valid content — keep matching the original. Check each element's timing against `TEMPLATE.md`.

## 2. Render and compare with the original

1. Render the preview from the template source: `raea render src/Video.tsx -o preview-raw.mp4` (background job in the cloud), mux the template's audio when it has sound, and make `preview.mp4` (libx264 + AAC). Use `--audio required` in `production/scripts/verify_export.py` when the reference has sound to keep, `silent` for a silent reference.
2. On failure, read the error, fix the source and render again; don't start a second render while one is running.
3. Compare the actual rendered file with the local reference using frames at the same timestamps (`recreate/scripts/measure_frame.mjs`) and `production/scripts/measure.py cuts` on both. Produce the original-versus-template comparison video with ffmpeg (side by side or stacked), outside the template ZIP. If a capability is unavailable, record the missing evidence rather than inventing results.

When comparing:

- Apply the shared [fidelity checks](../../production/references/reference-video.md#check-fidelity-and-edit-dependencies) at the same actual timestamps, including composition, motion, pacing and missing stretches.
- Open the relevant source/rendered frames; optional similarity diagnostics only locate differences, never define visual acceptance.
- Before packaging, run the shared cut audit on the reference and the rendered preview. List each unpaired cut that remains under `Differences from the original`.
- Check duration, retained sound and audio offset through actual media evidence. A stream can contain only silence; inspect decoded audio before choosing the export mode and verify the actual content and synchronization when sound is present. At a cut, cue or narration anchor that depends on precise timing, compare its position in the decoded source and final file; container timestamps alone do not establish alignment. Record listening separately from decoded timing using the [shared audiovisual evidence rules](../../production/references/verification.md#verification-scope). For mixed-media shots, compare representative start, action and cut frames for product/subject continuity and for the intended layering and readability. Check narration against the actual voice and caption timing when present.

Fix locatable issues relevant to the request, then re-export the changed source. When a fix stops reducing the difference, follow the shared bounded repair in the same fidelity checks and record the issue in `TEMPLATE.md`. A limitation note does not turn an unresolved defect into a passed check. Similarity scores locate differences; humans decide visual acceptance. The package self-containment check is below.

**Record checks in one of three states** in `TEMPLATE.md`:
- Ran, passed
- Ran, did not pass (say where it differs)
- Did not run (environment, tooling, timeout). **A check that didn't run is never reported as passed**, and never left out.

## 3. Package the native project

Follow the [portable project contract](../../production/references/portable-project.md). Deliver the complete project directory or ZIP with source, required assets, preview, cover and `TEMPLATE.md`. Rendering must not require a local template ID, custom `template.json` or a custom registration tool.

Check that intended content and motion remain reasonably editable and follow [readable multi-line source](../../production/references/native.md#readable-multi-line-source). A whole reference video, full-frame sequence or unadaptable contour transcription is not a substitute for that work; ordinary time-driven arrays and functions are allowed. Keep optional root variables as convenient edits, not the only allowed changes. Check local file references and required Studio manifests before packaging. For mixed media, render one representative edit from a separate copy: change visible copy independently of its footage and, where the template promises a replaceable media slot, substitute its asset and verify crop, timing and unaffected overlays. For a product or brand that repeats, verify the edit at each affected shot, including marks on the product itself. Do not send an unchanged render or this local edit back to a generation model.

`preview.mp4` must come from exactly the source being delivered. If source changes after export, re-export before packaging.

## 4. Verify the delivered copy

This checks that the ZIP works on its own, so later edits can render. It is not a pixel comparison or a new model run: `preview.mp4` is the packaged baseline, while unchanged reuse follows the selected template workflow.

Unpack the ZIP into another directory. Do not use a registered template ID or read files back from the original working project. Run raea there; consult `raea help` for the runtime's supported options. For example:

```sh
cd /absolute/path/to/unpacked-project && raea render src/Video.tsx -o /absolute/path/to/reproduced.mp4
```

- The render completes without missing files, fonts or assets, creator-machine paths or undeclared remote dependencies.
- Frame rate, actual decoded frame count and duration equal those of `preview.mp4`.
- A few representative frames look like the preview.

Do not compare every frame, and do not spend repair rounds on pixel differences that are not visible (for example GPU antialiasing). Fix a failed render, a missing file or a visible difference. Record the result in `TEMPLATE.md` as passed, failed or not run.

Run `raea check --quick src/Video.tsx` and a still render on the unpacked copy for every template, because later template use starts from it; structural errors there are delivery failures. When the handoff includes Studio import, also validate the exact ZIP in an isolated workspace using the [native ZIP import flow](../../production/references/portable-project.md#import-a-native-zip-into-studio). Import has its own native validation. If the linter or import rejects nested timeline media, use top-level timed layers or the pinned guide's native sub-compositions, then rerender and repackage the corrected source. Record the import and version-read results separately from the unpacked render.

This is a self-containment check, not independent-agent proof. Do not claim an independent test happened inside the creating session.

## 5. Delivery

Reply briefly with absolute local file paths, not relative paths (they break when the reply is copied or opened in another host) or a temporary localhost URL that stops when the session ends. Put only the plain path in each link target. Link the preview, the folder/ZIP and the original-versus-template comparison video for human review (saved next to the ZIP, outside the package). Then state what can be changed (the Studio Variables panel or source) and the remaining differences from the original in plain words. Leave measurements, scores and check states in `TEMPLATE.md` unless one affects the user. A score is diagnostic, not a visual-quality verdict. Optional catalog IDs are secondary and never replace the portable files.
