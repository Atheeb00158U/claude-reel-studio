# Unchanged template file export

> **Reel Studio translation (read first).** This reference is ported from OpenMotion, which authored HyperFrames HTML in its own cloud Studio. In Reel Studio the engine is **raea**; read every engine term through [raea-engine.md](../../production/references/raea-engine.md): `index.html` / `compositions/*.html` / `data-composition-src` → the raea `src/Video.tsx` and its registered compositions and component files; root variables / Studio Variables panel → `src/data/`; HyperFrames `lint`/`timeline`/`info` → `raea check --quick` + a still render; `hyperframes render` / `openmotion_export_request` → `raea render` + `production/scripts/verify_export.py`; `openmotion_get_project` → reading the video folder; `openmotion_import_assets` → copying into `src/media/` with a `sources.json` row; GSAP timelines → frame-pure `interpolate`/`spring`; Canvas/WebGL hosts → a `<canvas ref>` callback or three.js in raea. The method (what to measure, keep, check and record) applies unchanged.

Use this branch when the user selects an editable catalog template, accepts its existing content/assets/timing/specification, and requests HTML/project files or MP4. Empty additional requirements mean the selected sample defaults. A new brand, supplied replacement material, copy edit, sound change or new output specification returns to the template edit flow. A request to browse/open only remains editor-only.

## Read once, then execute (raea)

This page is the complete unchanged-export procedure. Reuse prior operations. Read the template's `TEMPLATE.md` when not already available. Apply [shared verification scope](../../production/references/verification.md#verification-scope); technical checks and the file checks below remain required for a new MP4.

1. **Resolve once.** Copy the template into the new video's `03_project/` (or reuse the copy this intent already made). Keep the source identity (template id + its ZIP hash) and the output dimensions/fps/duration/audio policy from `TEMPLATE.md`.
2. **Pin the source.** Apply [source pinning](../../production/references/native.md#pin-source-for-independent-deliverables): hash the copied `src/` before any delivery work.
3. **Deliver what was asked.** MP4: if the template's `preview.mp4` decodes, belongs to this exact source and matches the requested spec, deliver its exact bytes; otherwise render once (`raea render src/Video.tsx -o …`, background job in the cloud). Project files: zip the pinned `src/` + `TEMPLATE.md` (exclude caches, renders, frame dumps) and verify the ZIP lists every referenced file.
4. **Check the actual MP4 once** (when one was requested): `production/scripts/verify_export.py` with the template's spec, then frames at start/middle/end and the opening, main content and closing. Real-time playback is user-pending in the cloud; say so. Listen when sound matters and listening is available; otherwise mark it unavailable. A changed or broken result returns to the affected repair flow.
5. **Deliver immediately after checks:** `SendUserFile` and the video's `04_renders/final/`; the ZIP when requested. One compact receipt (template id, source hash, file hash, verifier result, what was and wasn't watched). No unrelated cleanup or publication.

## Reuse and timing

Reuse an existing render only when it is bound to the same pinned source, output specification, complete asset/dependency identity and actual file hash. An arbitrary template preview or matching template ID is insufficient. If this provenance is absent, render once. An explicit fresh-render benchmark always renders again and records cache/environment state.

For timing comparisons, start when executing the same creation brief, before guidance/connection work for that run. End at actual final delivery; also record files/checks-ready separately. Exclude Skill development/installation from the replay metric and report that exclusion, warm-context/runtime caches, version differences and the number of trials. One faster replay is a case result, not proof of a stable speedup. Keep the technical/normal-speed playback requirements comparable with the baseline.
