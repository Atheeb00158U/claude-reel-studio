# raea engine mapping: reading OpenMotion methods in Reel Studio

Reel Studio adopted OpenMotion's skills (Nov 2026, Apache-2.0) but **raea is always the engine**. OpenMotion was written for its own cloud service (HTML/HyperFrames projects, a Studio editor, cloud MP4 export, `openmotion_*` MCP tools). Wherever a ported document names one of those, do the raea equivalent below. Remotion is used only with Atheeb's per-video approval (`producer/references/engine-raea.md`). OpenMotion Cloud may still be connected (`openmotion-cloud`) for its template library, Motion.md files and paid media generation — never for building, editing or exporting a Reel Studio video.

Setup, render commands, tested features and differences from Chromium: `producer/references/engine-raea.md` (single source of truth; keep it current).

## Concepts

| OpenMotion | raea / Reel Studio |
| --- | --- |
| Project (projectId, workspace) | The video's dated folder in `Claude video work/` and its raea project in `03_project/` (src/, src/media/, scripts/) |
| Revision / currentVersionId / content version | The project's state: git commit (when the folder is a repo) or SHA-256 of the changed files, plus the last render's file hash. Render every version to a new file (`<name>-v2.mp4`), never over an old one |
| HyperFrames composition (`index.html`, `compositions/*.html`, `data-*` timing, GSAP timeline) | A raea TSX file: `registerRoot(() => <Composition id width height fps durationInFrames component />)`, scenes as `<Sequence from durationInFrames>` / `<Series>`, motion from `useCurrentFrame()` + clamped `interpolate`/`spring`, cues from `word("…")` and `src/data/*.json` |
| `data-hf-id` stable element ids | Stable component and prop names, named scene constants (`SHOTS`, `C`), ids in data files; keep them across edits |
| `data-media-start` / clip trims | `<Video startFrom>` / `<Audio startFrom>` inside a `<Sequence>`, or a pre-trimmed clip in `src/media/` |
| `assets/` + `openmotion_import_assets` | Put files into `03_project/src/media/` (what `staticFile()` reads in raea 0.1.8), recorded in `01_source/sources.json`; fonts via `@font-face` + `staticFile` |
| Native lint (`lint-project.mjs`) | `raea check --quick src/Video.tsx` after each save; a still render (`--frame N`) that loads |
| Studio editable preview / `openmotion_open_preview` | Stills and a short draft MP4 sent with `SendUserFile` (cloud), or `raea show FILE --project WORKSPACE/ID` / the raea app's feed when working on the Mac; the editable source is the raea project itself |
| `openmotion_export_request` (frozen snapshot → MP4 + verifier) | `raea render src/Video.tsx -o 04_renders/drafts/<name>-vN.mp4` (nohup in the cloud), offline numpy mix muxed on, delivery copy re-encoded libx264 + AAC, then `production/scripts/verify_export.py` and `raea check out.mp4` |
| `openmotion_export_cancel` | Kill the background render by PID (bracket trick: `pkill -f "render_v[3]"`) |
| `openmotion_list_versions` / `restore_version` | git log/checkout in the project, or the kept earlier renders + project snapshot in `04_renders/earlier versions/` |
| `openmotion_get_project` (identity, files) | Read the folder: README, `STATE.md`, `style.lock.json`, `sources.json`, `src/` |
| `openmotion_create_project` | Make the dated folder (project instructions §0) and copy `_Global library/raea_kit`; or `raea project new NAME` inside a raea workspace on the Mac |
| `openmotion_generate_asset`, `openmotion_media_use`, `openmotion_assets_use` | [media](../../media/SKILL.md) (providers: OpenMotion Cloud account, fal, WaveSpeed, AtlasCloud, OpenAI-compatible), Higgsfield MCP, Voice Studio for VO, `raea gen` when a provider key is configured |
| Caption track (`caption_add`, `caption_update`, `caption_tracks`) | The `captions` department: caption data from `words.json`, rendered by the caption engine component; `caption_check.py` |
| Transcript workflow | Word-timestamp transcription (`script-and-voice`) |
| `openmotion_design_*` (design workspace) | [design](../../design/SKILL.md) on raea stills / the Artifact Design type when listed |
| `openmotion_game_*` | [game](../../game/SKILL.md): `raea play`, `raea export-game`, raea's 3D/physics SDK |
| Template library (`openmotion_list_templates`, `get_template`) | Reel Studio styles + `_Global library/raea_kit` + `_Global library/templates/` (raea templates made by `video-to-template`); OpenMotion Cloud's template gallery and Motion.md files as references through `openmotion-cloud` |
| Inline storyboard HTML (`inline-storyboard.mjs`) | A labelled contact sheet of real raea stills, sent with `SendUserFile` |
| `record_display` / `record_review` evidence | Lines in `STATE.md` / DELIVERY_NOTES: what was seen, at which version, with which player |

## Authoring rules OpenMotion states for HTML that still apply in raea

- Seekable, frame-pure animation: everything that moves reads `useCurrentFrame()`; no wall-clock timers, `useState`/`useEffect` animation or `Math.random()` without a seed (raea's core rule).
- Clamp every interpolate unless it should run past its ends.
- Keep replaceable copy (titles, UI labels, typed prompts, card items, brand marks) as addressable text in data files or clearly marked constants, not generated strings, so later adaptations swap copy without rebuilding choreography.
- Readable multi-line source with per-scene comments; never minify compositions onto single long lines.
- Silent footage: `<Video muted>`; footage with sound keeps its audio only when the mix wants it. The delivered mix comes from the offline mixer, so composition audio is usually muted.
- Duration long enough for every scene, animation and media; dimensions/fps from the deliverable (Reel Studio default 1080x1920 at 30 fps for reels).

## What has no raea equivalent (state it, don't fake it)

- A web Studio editor where the user drags clips. The editable deliverable is the raea project (+ CapCut export via `raea export capcut` when the user wants a timeline editor).
- OpenMotion's automatic cloud verifier: replaced by `verify_export.py` + `raea check` + `qa-delivery`; run them, don't claim them.
- Real-time playback in the cloud: the cloud sees frames, not live playback; mark normal-speed watching as user-pending when only frames were inspected.
