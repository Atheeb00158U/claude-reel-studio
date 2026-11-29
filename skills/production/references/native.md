# Native raea authoring

(Ported from OpenMotion `openmotion-production/references/native.md` — "Native HyperFrames authoring" — and rewritten for raea. The section anchors are kept so ported links still resolve. Engine facts: `producer/references/engine-raea.md`; concept map: [raea-engine.md](raea-engine.md).)

## Engine guidance boundary

Use raea's own guides (`raea skill`, `raea guide craft`, `raea guide motion`, `raea guide rendering`) for composition structure, timing, media, seekable animation, CLI commands, checks and rendering constraints. They are technical references, not an additional production skill.

Reel Studio's selected skill and shared rules own creative decisions, material sourcing, provider selection, authorisation, project operations and delivery. raea's own workspace/feed flow (brief.ts, plan.org, `raea show`, fingerprints) is used when working inside a raea workspace on the Mac; it doesn't replace Reel Studio's style lock, rights mode or QA. Don't import raea's or any upstream's default story workflow, music-by-duration defaults or provider routing as automatic requirements; sound needs follow the brief and the locked style.

Read raea's references only for the technical question at hand. Use a documented command only when the installed raea version exposes it (`raea --version`; read `raea skill` when it differs from the version the docs were written for).

## Project loop

1. New work gets its dated video folder and a raea project in `03_project/` (copy `_Global library/raea_kit`; or `raea init` / `raea project new` in a raea workspace on the Mac). A prompt/reference creates a carrier, not a finished film. Existing work reuses its folder.
2. Read the project: README, `STATE.md`, `style.lock.json`, `01_source/sources.json`, `src/` file list and the last render. Never infer another conversation's "active" video.
3. Read source files directly (device_bash on the Mac copy, or the cloud working copy you pulled); media bytes stay out of text reads — inspect media with contact sheets, `ffprobe` and listening.
4. Import media by copying into `03_project/src/media/` with a meaningful name and a `sources.json` row; fonts as files in `src/media/` with their licence beside them, loaded via `@font-face`. Only when acquiring a catalogue font, use the [font resource guide](fonts.md); ordinary media imports and wording edits with an existing usable face don't load the font catalogue.
5. Save source edits as targeted in-place replacements (see [edit](edit.md)); keep a before-copy/hash of files you change; after a conflict (the user edited on the Mac), re-read and re-apply, never overwrite.
6. Once the requested video is complete, do the [editable preview hand-off](#editable-preview-handoff). For original creation, recreation and template production this is the first final output; existing-project edits apply [continuing edits](#continuing-edits).
7. Inspect actual motion, timing, sound and affected joins on real renders. Return to step 2 after any outside edit.

## Pin source for independent deliverables

For already accepted content, record the project state (git commit or file hashes) before rendering or packaging. Bind every requested output (MP4, project zip, CapCut export) to that same state. A source change after pinning invalidates the pending package: re-read and reconcile before continuing. Reuse an existing render only when the project state, spec and actual file hash match.

## Editable preview handoff

The first output of original creation, recreation and template production includes a preview the user can react to and the editable raea project. Once the final requested video and its supporting files are ready:

- In the cloud: send the draft or final MP4 (and a stills sheet when useful) with `SendUserFile`, and make sure the raea project is in the video's `03_project/` on the Mac (`device_commit_files`), so the user can open, render or edit it.
- On the Mac with the raea app installed: `raea show out/<name>.mp4 --project WORKSPACE/ID` posts it to the project's feed (never open renders in Preview while the app is installed).
- An explicitly requested draft or editor-only preview keeps its scope; intermediate drafts don't trigger the hand-off. An explicit instruction to keep working in the background wins.

Report what was actually delivered and where (folder and file name). A file sent is not proof the user watched it; keep "preview delivered" separate from "user approved".

### Continuing edits

Every content-editing round saves silently while authoring and presents one preview only when the final edited video is ready. Render the new version beside the old (`-v2`, `-v3`), present it once, and say what changed and what was kept. Before writing, confirm the video folder and the current source state. Only an explicit "show me now" justifies presenting mid-work.

## Native composition contract

- Root: `registerRoot` with one `<Composition>` per deliverable shape (id, width, height, fps, durationInFrames).
- Scenes: `<Sequence from durationInFrames name="scene-id">` or `<Series>`; a scene's clock starts at its own frame 0.
- Media: `<Video src={staticFile("…")} startFrom muted>`, `<Img>`, `<Audio>` — files under the composition folder's `media/`.
- Stable names: keep component names, scene names and data ids across edits.
- Motion: frame-pure, clamped `interpolate`, `spring`; cues from `word("…")` / data files; seeded randomness.
- Duration long enough for every scene, animation and media; dimensions/fps chosen for the deliverable.

### Readable multi-line source

Format compositions, components, styles and data with readable indentation and per-scene comments so later edits apply targeted in-place replacements. Don't minify. Keep replaceable copy in data files or marked constants.

When the selected entry keeps a reference video's pacing or structure, express it with real clips and source trims; import reference media locally for analysis or authorised final use. A style-only reference doesn't require copying its pacing or importing it into the finished project. Don't promise semantic or pixel-perfect reconstruction without comparison evidence.

## Versions and export

Keep every rendered version (`04_renders/drafts/`, `earlier versions/`). Restoring an earlier version means checking out its source state and re-rendering to a new file; later versions stay.

Only when the scope includes export/final delivery: render, mix and mux, re-encode the delivery copy, then verify per [verification](verification.md) (`production/scripts/verify_export.py`, `raea check`, `qa-delivery`). A later edit never changes an already delivered file.

Export and review follow the scope set by the [shared quality rule](context.md#shared-quality-applied-by-role). Record real review evidence in `STATE.md`/DELIVERY_NOTES; never invent evidence or treat a user's statement as verified adoption. Keep documents and evidence outside `src/`.
