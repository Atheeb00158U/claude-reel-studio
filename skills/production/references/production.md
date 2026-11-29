# Runtime adapter: raea

(Ported from OpenMotion `openmotion-production/references/production.md` — "OpenMotion runtime adapter" — and rewritten for raea. Anchors are kept so ported links resolve. Concept map: [raea-engine.md](raea-engine.md).)

Read [native authoring](native.md) and `producer/references/engine-raea.md` before authoring. Keep one raea project per video and one renderer (raea; Remotion only with approval). Creative code is authored by the agent.

| Responsibility | raea / Reel Studio |
| --- | --- |
| Create | dated video folder + `03_project/` from `_Global library/raea_kit` |
| Read | the folder: README, STATE.md, style.lock.json, sources.json, src/ |
| Import | copy into `src/media/` with a `sources.json` row; rights and quality per `footage-research` |
| Save | targeted in-place edits; before-copies/hashes of changed files |
| Preview | `raea render --at` stills, a short draft MP4, `raea check --quick` |
| Version | new file per render; git or project snapshots for source |
| Export | full `raea render` (nohup), offline mix + mux, libx264/AAC delivery copy, `scripts/verify_export.py` |
| Cancel | kill the background render by PID |

When selecting, obtaining or replacing media, apply the [shared material policy](materials.md) within the selected workflow and existing authorisation.

## Final video delivery

### Delivery scope

The current request selects the delivery stage. Editor-only, draft, review and existing-link requests do not create a render. Requested project files need packaging and source checks; an MP4 request also needs the finished render's technical and actual-file checks under [verification scope](verification.md#verification-scope).

File-only delivery of already accepted content follows [source pinning](native.md#pin-source-for-independent-deliverables) without a new authoring round or loading creative design.

During generation and editing, don't send progress videos for intermediate saves. Once the requested video is complete, render the final version once, wait for the render to finish and pass technical verification before presenting it. Explicit editor-only work, unchanged template opening, reviews and existing-link requests don't start a render.

### Choose one final-video preview

Show the verified final once: `SendUserFile` with the version-specific MP4 (in the cloud), plus `device_commit_files` into the video's `04_renders/final/` (≤30 MB per file; re-encode if needed), or `raea show` on the Mac. Never overwrite a path already delivered for an earlier version. Don't send the same final twice "for reassurance"; if presentation fails, give the folder and file name instead and say so. Later edits deliver their own final; earlier videos keep their fixed versions.

The final player and the editable project are separate deliverables: report both (MP4 path, project folder). A source save, a finished render or a sent file does not prove the user watched it.

## Execution

### Tool transport and workspace readiness

Before work, confirm the engine: in the cloud run `raea --version` and the cloud setup in `producer/references/engine-raea.md` if missing (check `/usr/share/vulkan/icd.d/lvp_icd.json`); render one still as a smoke test. On the Mac (device_bash is a Linux VM and can't run the Mac raea binary), give the user the exact `raea render` command when a Mac render is needed.

When raea is missing or a call fails:

1. Read the actual error output; don't infer the cause. `wgpu_hal::gles` / "Downlevel flags VIEW_FORMATS" = no Vulkan driver; flat grey frames = no Vulkan ICD; "bundle refused" = an unsupported import (e.g. `loadFont` in 0.1.8).
2. Fix the specific cause (install mesa-vulkan-drivers, fix the import, move media into `media/`), then retry once. If it still fails, report the error and the recovery action rather than looping.
3. If raea can't do what the video needs after one real fix, follow the Remotion approval rule (ask Atheeb; never switch silently).

1. Reuse complete guidance already read. Changes to existing content use the [edit workflow](edit.md). Missing instructions/source reads return to the model before dependent writes.
2. Reuse the target video folder or explicitly create a new one. Read its current state. No global "most recent video" fallback.
3. Use real media paths and raea TSX. Import and source save are separate operations. Follow the [generation boundary](materials.md#generation-boundary) before entering media generation and the [material policy](materials.md#tool-selection-and-discovery) for sources.
4. Follow the [native loop](native.md#project-loop), preserve locked content and hand edits. Inspect actual frames, motion and sound. A saved source file or a passing `raea check --quick` is not creative acceptance.
5. Render for a requested finished video or content-edit delivery; don't render explicit draft, editor-only or review-only work. Reuse an applicable render before starting another.
6. Poll the background render's log; only a finished render is a real MP4. Then inspect [final playback and evidence](verification.md) separately; record unavailable checks as not_run.

## Hand-off

Preserve `src/` (compositions, components, data, media), scripts and the style lock. A copied folder is a hand-off artefact, not proof it is the active one. Documents/evidence (`STATE.md`, DELIVERY_NOTES, reviews) live outside `src/`. Never publish or upload anything as an incidental step.
