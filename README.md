# claude-reel-studio

Reel Studio, a Claude Cowork / Claude Code plugin (v0.9.0). Install by zipping this folder as `reel-studio.plugin`, or add the repo as a plugin source.

# Reel Studio — a video production team

Start every video with the **producer**. Since v0.9.0 the team runs OpenMotion's production method on the raea engine (see `OPENMOTION-MERGE.md`). It asks which saved style to use, plans the video, hands each job to the right department, gates drafts through QA, and logs what you approve or reject back into the style so the next video comes out consistent.

## The team

| Skill | Role |
| --- | --- |
| producer | Routes the request (original / template / recreate / edit / media / design / game) → intake (style, rights, missing facts) → director → hand-offs → drafts → feedback → delivery |
| director | Creative plan as an action script, motion craft, motion phrases, sound narrative, creative review (OpenMotion) |
| production | Scoped edits, previews, raea renders, verification and delivery; the shared rules every department reads; `measure.py`, `verify_export.py`, `prepare_font.py`, `font_specimen.py` (OpenMotion) |
| recreate | Rebuild a reference video as our own editable raea film, measured not guessed; texture/particle reconstruction helpers proven in raea (OpenMotion) |
| template-to-video | Make a video from a raea template or an earlier video; browse templates (OpenMotion) |
| video-to-template | Turn a reference into a reusable, portable raea template in `_Global library/templates` (OpenMotion) |
| media | AI image/video/speech/music through OpenMotion Cloud, raea gen, Higgsfield or Voice Studio, with spend approval first (OpenMotion) |
| design | Prototypes, decks, documents, web clones, live artifacts, covers/thumbnails (OpenMotion) |
| game | Playable ads and games: arcade-2d / coop-3d kits, simulate + headless playtest, covers, raea trailers (OpenMotion) |
| openmotion-cloud | Optional OpenMotion Cloud connection for its template library, Motion.md and media; never the engine |
| style-library | Saved styles per client/format (motion, transitions, glitches, captions, UI, colour, SFX, music, mix), version history and the learning log |
| reference-analyst | Studies reference videos at 30 fps and turns them into a new draft style |
| script-and-voice | Hook, script, beats, Voice Studio VO, word timings |
| footage-research | B-roll and clips from YouTube (CC or any), public archives and stock, in the video's rights mode; highest-quality downloads; quality + rights gate (`check_assets.py`) |
| editor | Cut timing, pacing, shot lengths, transitions |
| captions | Spoken-word captions: words per chunk and line, line breaks, jigsaw stacks with optical spacing, timing, safe zones, measured contrast (tools: stack_layout.py, caption_check.py) |
| typography-titles | Titles, hook headlines, CTA text, lower thirds, kinetic type |
| ui-motion-graphics | UI screens and elements: ledgers, cards, comment/CTA UIs, mock apps, end cards; easing and tokens |
| animator | Animated shots with depth, texture and realism. Six modes from Maverick Maltin's MIT skills: breakdown (3D exploded objects), graph, minimal-graphics, map-route, stick-figure, zachdfilms (Higgsfield what-if CGI) |
| vox-animation | Vox-style explainers: Mixed Media collage, paper-diorama documentary, Vox still-motion. Engines: Higgsfield MCP pipeline (from Sanji Chien's vox-motion-graphics skill) or the raea Vox kit (paper fields, torn-edge cutouts, marker circles, charts, routes, serif captions, Vox camera) |
| video-effects | Matte-based compositing: cut-outs, text behind subject, paper cut, orbit, frame break, green screen… |
| vfx-glitch | Engagement punches: invert/shape glitches, RGB split, flashes, strobes |
| color-grading | Reference-matched looks baked to LUTs; never fake relighting |
| music-director | The music arc: moods per story beat, track analysis (tempo, downbeats, key, energy, drops), track + bar per section, DJ-style switches or one track shaped with strip-backs; music bus + energy chart |
| sound-design | SFX for transitions, UI, motion and glitches; music; mixing and mastering |
| qa-delivery | Style compliance and the QA checklist before every draft; delivery |

## Where the styles live
`Claude video work/_Global library/styles/` on the Mac: one folder per style (`style.json`, `STYLE.md`, `CHANGELOG.md`), plus `INDEX.md`, the learning log `LOG.md` and the `styles.py` tool. Each video gets a `style.lock.json`, so it stays consistent even as the style keeps learning. Mirror for other Claude surfaces: the project doc `claude/style-library.md`.

Seeded styles: `gridd-mmh-ad-story`, `berribot-mmh-explainer`, `claude-showcase-listicle` (draft). Default glitch everywhere: ShapeGlitch (from the cold brew v2 reel).

## v0.9.0
- **OpenMotion merged in** (github.com/nexu-io/openmotion, Apache-2.0; `NOTICE`, `LICENSES/`): all nine skills copied, translated from Chinese and rewired from OpenMotion's cloud/HyperFrames runtime to **raea** (always the engine). New skills: director, production, recreate, template-to-video, video-to-template, media, design, game, openmotion-cloud. Where OpenMotion and Reel Studio overlapped, OpenMotion's rules now win (routing, intake, action scripts, risk-first drafts, hand-offs, materials, captions timing, typography, sound anchors, creative review, verification, edit flow); Reel Studio's style library, rights modes, Voice Studio, kits and QA tools stay. Full decision table: `OPENMOTION-MERGE.md`.
- New tested tools replacing OpenMotion server tools: `production/scripts/measure.py` (probe, cuts, events, frames, curve, ink, look, extract), `verify_export.py`, `prepare_font.py` + 40-family curated catalogue, `font_specimen.py`; `recreate/scripts/vision_tools.py` (+ OpenMotion's OpenCV helpers) and `ReconstructionCanvas.tsx` (OpenMotion's texture/particle runtime working in raea via canvas ref callbacks); `game/scripts/simulate.mjs` and `playtest.mjs`.
- raea findings: canvas 2D works from a ref callback; `new Image` loads only sized data: URLs; create canvas layers lazily (`producer/references/engine-raea.md`).

## v0.8.0
- New `vox-animation` department: Vox-style explainers in three looks (Mixed Media collage, paper-diorama documentary, Vox still-motion). Engine A is the Higgsfield MCP pipeline from Sanji Chien's *vox-motion-graphics* skill (style key, block prompts, narrator, assembly; kept in `references/`). Engine B is a raea Vox kit (`assets/VoxKit.tsx`, `scripts/vox_assets.py`: paper fields, torn-edge and subject cutouts, marker circles, arrows, bars, self-drawing lines and routes, spotlight, serif word captions, the Vox camera), tested in the cloud. Hybrid for reels: AI scenes as plates, exact type and data in code.

## v0.7.0
- New `animator` department with six modes adapted from [claude-animate-skills](https://github.com/maverickmaltin/claude-animate-skills) (MIT, Maverick Maltin): breakdown, graph, minimal-graphics, map-route, stick-figure, zachdfilms. Each mode keeps its MODE.md, template, examples and `render.py`; output MP4s go into the raea composition.
- `render.py` patched to serve three.js and MapLibre locally (`ANIMATE_VENDOR`, set by `animator/scripts/vendor.sh`) because the cloud blocks the CDNs. Archivo Black for zachdfilms lives in `_Global library/fonts`.
- `animator/references/depth-texture-realism.md`: the bar after Atheeb's note on the Wealthometry Script 1 v2 test ("the animations are looking cheap and basic. We need more depth and more texture and bit more realism"). `ui-motion-graphics` gets the same depth pass and uses the animator engines for charts, money flows and 3D objects.

## v0.3
- `captions` split out as its own deep skill (research-backed rules for words per chunk/line, line breaks, reading speed, stacking with optical spacing, safe zones, measured contrast; tools `stack_layout.py` and `caption_check.py`); `typography-titles` holds titles, headlines and kinetic type.
- ShapeGlitch is the default glitch, with a tested raea component.

## Needs
The "Video Editing" Claude project and the connected folder **Claude video work**; raea for rendering (Remotion only with approval); Python with numpy, opencv-python, Pillow and mediapipe.

## Replaces (v0.1)
mmh-video-essay, listicle-showcase-reel and film-look-grading. MMH and the showcase format are now saved styles; grading is the color-grading department.

## v0.6 (Nov 2026): approved motion-graphics defaults
Learned on the Wealthometry Script 3 ad, after two rejected passes:
- **ui-motion-graphics:** real app screens rebuilt 1:1 (WhatsApp, iOS Calendar/notifications/Messages, Google Search/Sheets/Forms/Calendar/Pay, Chrome PDF). Each opens pre-zoomed and the camera pans to follow the action. Few words on screen. Kit: `assets/real-app-kit.tsx`, `assets/real-app-hooks.tsx`. Grammar: `references/real-app-motion-grammar.md`.
- **video-effects:** graphics behind the speaker for brand lines (`scripts/behind_speaker_gfx.py`). Text behind the head is used only on request; no gimbal parallax.
- **producer:** layout grammar (no split→split, full→full or face→face); hook variants render only the hook; partial fixes re-render only the changed frames.
- **sound-design:** no per-word caption ticks; one sound per meaningful event, mapped to the new SFX pack (about 28/min).
- **typography-titles / captions:** stacks get their own clean screen; restore caption words when a big word is removed.
- **style-library:** new styles start with these `ui_motion` rules.

## SFX library (private repo)
The sounds the skills use live in a separate **private** repo, https://github.com/Atheeb00158U/claude-reel-studio-sfx (Git LFS, about 540 MB, invite-only). Clone it into the global library so the paths match:

```sh
brew install git-lfs && git lfs install        # once per Mac
cd ~/Desktop/"Claude video work/_Global library"
git clone https://github.com/Atheeb00158U/claude-reel-studio-sfx.git sfx
```

Keep it private: several sources (Storyblocks, Mixkit, Pixabay, meme audio) allow use in your own videos but not sharing the files publicly. Rights per sound: the repo's README.

## v0.6.2 (Nov 2026): shared SFX library
- **sound-design:** the SFX library is the private `claude-reel-studio-sfx` repo cloned as `_Global library/sfx`; new sounds are pushed there.
- **producer:** the publishing steps say audio never goes in this repo.

## v0.6.1 (Nov 2026): every update is pushed to GitHub
- **producer:** new rule and `references/publishing-plugin-updates.md`. Every plugin change bumps the version, is committed with the noreply author, tagged, repackaged and pushed to this repo.
- **style-library:** a learned rule that becomes a plugin default is published the same way.

## Publishing updates
Repo: https://github.com/Atheeb00158U/claude-reel-studio. The working copy lives in `Claude video work/claude-reel-studio` on the Mac. For each update: bump `.claude-plugin/plugin.json`, add a `## vX.Y.Z` note here, commit as `Atheeb <Atheeb00158U@users.noreply.github.com>`, tag `vX.Y.Z`, then push:

```sh
cd ~/Desktop/"Claude video work"/claude-reel-studio && git push origin main --tags
```

Full steps: `skills/producer/references/publishing-plugin-updates.md`.
