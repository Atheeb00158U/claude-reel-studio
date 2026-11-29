# OpenMotion → Reel Studio merge (v0.9.0, Nov 29 2026)

Source: [nexu-io/openmotion](https://github.com/nexu-io/openmotion) `skills/` at main, Nov 29 2026 (Apache-2.0; the game skill also carries MIT material from higgsfield-ai/skills). Atheeb's brief: copy everything from OpenMotion, compare it with Reel Studio, and wherever both cover the same thing, OpenMotion wins. Decisions he made: **raea is always the engine** (OpenMotion Cloud never builds, edits or exports a video); OpenMotion Cloud may be connected for its template library, Motion.md and paid media generation; include the game skill.

## What was copied

All nine OpenMotion skills, every reference, script, asset and the font catalogue, renamed without the `openmotion-` prefix. Chinese text (≈45k characters across director, production, context, edit, decisions, review, sound, materials, intake) was translated to English. Codex-only files (`agents/openai.yaml`) were dropped. The game starter kits (`arcade-2d`, `coop-3d`, vendored three.js, CC0 KayKit characters) came from `templates/game-kits/`.

| OpenMotion skill | Reel Studio skill | Rewiring |
| --- | --- | --- |
| openmotion | `openmotion-cloud` | connection only; scoped to templates/Motion.md/media; never the engine |
| openmotion-director | `director` | translated; raea; locked style is part of the brief |
| openmotion-production | `production` (+ shared `references/`) | translated; runtime adapter, native authoring and template/portable-project docs rewritten for raea; new `raea-engine.md` concept map |
| openmotion-recreate | `recreate` | raea project instead of a cloud project; reconstruction helpers proven in raea |
| openmotion-template-to-video | `template-to-video` | raea templates in `_Global library/templates/`; OpenMotion catalogue = reference |
| openmotion-video-to-template | `video-to-template` | output is a portable raea template |
| openmotion-design | `design` | local files + Playwright previews/exports; Design Studio optional |
| openmotion-media | `media` | provider table: OpenMotion Cloud, raea gen, Higgsfield, Voice Studio, stock; Reel Studio adoption step |
| openmotion-game | `game` | local `simulate.mjs` / `playtest.mjs` replace the server tools; raea for Mac games and trailers |

## Tools OpenMotion ran on its servers, rebuilt here (all tested Nov 29 2026)

| OpenMotion | Reel Studio | Test |
| --- | --- | --- |
| HyperFrames `measure probe/cuts/events/frames/curve/ink/look/extract` | `production/scripts/measure.py` | synthetic clip: cut found at 2.0 s; eased move measured 400 px / 1.5 s, closest ease power2.out (true curve: cubic out) |
| export technical verifier | `production/scripts/verify_export.py` | passes a correct H.264/AAC file, fails wrong dims/audio policy |
| `prepare-font.ts` + specimen | `production/scripts/prepare_font.py`, `font_specimen.py` | Archivo Black fetched at the pinned commit, SHA-256 verified, specimen rendered |
| `vision-tools.mjs` | `recreate/scripts/vision_tools.py` | measure / register / observe all run (NumPy, OpenCV) |
| reconstruction runtime in HTML | `recreate/assets/reconstruction.js` + `ReconstructionCanvas.tsx`, `embed_image.py` | texture scroll with edge fades and particle breakup render correctly in raea 0.1.8 |
| `openmotion_game_simulate` | `game/scripts/simulate.mjs` | arcade-2d: reference wins at tick 808, idle loses at tick 819 |
| `openmotion_game_playtest`, `capture_cover` | `game/scripts/playtest.mjs` | arcade-2d: hook, movement 4.0 units, 61 fps, no overflow at 390×844, no console errors, 1280×720 cover |

## Where both covered the same thing (OpenMotion wins)

| Area | Reel Studio before | OpenMotion (now the rule) | Kept from Reel Studio |
| --- | --- | --- | --- |
| Entry & routing | producer → fixed department order | entry table by intent (original / template / recreate / reusable template / scoped edit / media / design / game); links are input forms, not automatically recreations | department order inside a build |
| Intake | ask style, rights, script/format | ask only missing essentials, one batch, "you decide" options, no technical/storyboard questions; never invent facts | style + rights questions in the same batch |
| Planning | one-screen plan | director's action script: viewer-change sentence, intent/expression/time/context/observe per segment, hand-off module, sound anchors | style's `format.structure` |
| Drafts | short test of first 20–30 s, then full | cheap sample of the biggest creative risk, then whole-film rough cut, then polish | 20–30 s test remains the sample for proven styles |
| Editing/transitions | style vocabulary + budget | content relationship first, then mechanism; outgoing/incoming state + crossing sound; budgets are ceilings; time = motion/reading/stillness | style vocabulary, cut rules, layout grammar |
| Motion quality | depth/texture bar, real-app grammar | motion craft: motion on the meaning-carrying content, time shapes, legibility under camera moves, "proves" vs "experience" | real-app motion grammar, animator modes |
| Materials | rights modes, YouTube/archives, quality bar | source by role, generation timing ladder, cross-shot consistency, replacing shots, mixed-media limits, asset naming | rights modes, CC-remix trap, quality bar, `check_assets.py` |
| Captions | modes, jigsaw lockups, optical spacing | captions only when needed (no duplicate of synced type), timing only from real bases, editable layer updated in place | all MMH/Wealthometry caption craft |
| Typography | style faces, title grammar | choose from content and real copy at phone size, complaint diagnosis, curated catalogue + specimens | style faces, `elements.json` zones |
| Sound | event maps, mix targets, music arc | sound narrative first; anchors on perceptual emphasis; continuous music across shots; loudness-matched A/B; timing vs listening kept separate | MMH/Gridd mix numbers, earshot, music arc tools |
| Review/QA | style compliance + checklist + zones | creative review by dimension with evidence (works / needs change / unverified), no fake scores, PPT-feel diagnosis, issue record, stop when met | reel QA checklist, zone_check, caption_check, check_assets |
| Verification | raea check, earshot | technical verifier on the delivery copy, separate evidence types, deliver final once | 30 MB delivery, earshot |
| Edits | fix the class | edit flow: change + kept items, in-place targeted edits with structure guard, verify target *and* kept items, render new versions beside old | fix the class, log to style |
| Reference analysis | 30 fps dumps, OCR, earshot | read the whole reference first, overviews ≠ evidence, four reads per change, measurement CLI | style-bible extraction, UVR separation |

## Reel Studio only (unchanged)

style-library and every saved style; rights modes; Voice Studio VO; the MMH/Gridd/Wealthometry/showcase kits; animator's six modes; vox-animation; color-grading's reference-matched LUTs and the no-fake-relighting rule; music-director's DJ transitions; the QA checklist and zone tools; publishing to GitHub.

## Not ported (and why)

OpenMotion Studio editor, cloud projects/versions/exports and their preview-panel choreography (raea is the engine; equivalents are in `production/references/raea-engine.md`); Codex-host calls; multiplayer room hosting (needs OpenMotion's server — the coop kit is included, hosting is not).
