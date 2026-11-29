---
name: vox-animation
description: "Makes Vox-style motion-graphics explainers and inserts: editorial collage (archival photo cutouts with torn paper borders, flat paper colour fields, halftone, hand-drawn marker circles, growing charts, map routes, redaction bars), the cinematic paper-diorama documentary look, or Vox still-motion. It can be AI-generated through the Higgsfield MCP (style key, block prompts, narrator, assembled MP4) or built in code with Reel Studio's raea Vox kit. Use for a Vox-style video, motion-graphics explainer, animated explainer, data-driven or faceless narrated short, paper or newspaper collage documentary, \"make a video about X\" (with no topic: research what's trending), redo scene N, or the same video in another language."
---

# Vox animation

The Vox department: a story told as a motion-designed magazine spread, never a filmed scene. Built from Sanji Chien's *vox-motion-graphics* skill and his Higgsfield breakdown (Aug 2026; the original pipeline is kept in `references/higgsfield-pipeline.md`), merged with our Vox reference study (project doc `claude/bible-vox-still-motion.md`) and Reel Studio's own pipeline.

From OpenMotion (priority where it overlaps): the motion should happen on the content that carries meaning, not on an outer container; separate "what the picture proves" from "what experience the motion gives"; give key motions a time shape (wind-up, travel, contact, settle, readable hold) and judge it at normal speed; when camera and subject move together, make sure the subject's own change is legible ([motion craft](../director/references/motion-craft.md), [motion phrases](../director/references/motion-phrases.md)). AI scenes follow the [generation timing ladder](../production/references/materials.md#generation-timing-ladder) and [cross-shot consistency](../production/references/materials.md#cross-shot-consistency); generated pixels never carry editable text, data, logos or captions.

## Three looks (pick one per video; never mix)

| Look | What it is | Best for | Recipe |
| --- | --- | --- | --- |
| **Mixed Media collage** (default) | flat bright paper fields, archival B/W cutouts with torn white borders, halftone, marker circles, unlabelled charts, maps, redaction bars | data stories, "why X" explainers, shorts | `references/vox-prompts.md` (AI) · `references/native-build.md` (code) |
| **Paper-diorama documentary** | sepia newsprint miniature worlds, censor-bar cutout figures, one burnt-orange accent, letterpress words on props, tungsten light, a fake-oner FPV camera | geopolitics, money, power, anything "cinematic" | `references/diorama-doc.md` |
| **Vox still-motion** | real or AI period stills, drifting camera with asymmetric moves, serif word captions with a yellow key-word box, no paper cutouts | brand stories, Wealthometry-style ads, history beats | project doc `claude/bible-vox-still-motion.md` + `native-build.md` |

## 1. Intake (one AskUserQuestion, about 30 seconds)
- **Topic.** Use the one given. With none: WebSearch what's trending this week, then offer **3 topic options** (each a "why/how" question with a surprising number and strong visuals; no tragedies or unverifiable gossip) plus "you choose".
- **Taste questions,** asked together: which look; minimal or bold typography; what carries the story (maps, charts, character cutouts, documents); any visual reference to follow; length (1 min = 6 blocks of 10 s); aspect (9:16 default); voice and language.
- **When Atheeb delegates** ("you pick everything") or the run is unattended: take the defaults (Mixed Media, 9:16, 1 min, the house narrator) and state them at the top of the plan.
- **Producer integration.** Inside a Reel Studio video, the producer has already locked a style and a rights mode. Vox styles are `vox-mixed-media` and `vox-paper-diorama` in the style library (drafts); log every approval or rejection there.

## 2. Research and script (free)
- **Research,** never from memory: a hook stat, 3–5 facts, numbers and dates, the counterintuitive turn, and every number cross-checked against a second source. Keep a Sources list for the delivery message and DELIVERY_NOTES.
- **Story engine:**
  - one **through-line object** that travels through every block and escalates (a burning fuse, a balloon being pumped toward a needle);
  - a **question hook** answered only in the kicker;
  - an **impact every ~3 s** and a speed change in each block;
  - **one reveal shot** the video will be remembered by.
- **Script, Vox formula:** N blocks of **20–24 words** (~8–9 s spoken each).
  1. Cold open: the surprising fact, stated flat.
  2. Stakes.
  3. Evidence blocks: one idea each, anchored to a number.
  4. The turn.
  5. Resolution, plus a kicker that reframes the opening.
  
  Plain spoken text, numbers spelled out, curious and a little wry, never hype. In a Reel Studio video, `script-and-voice` owns the VO (Voice Studio clone) unless the Higgsfield engine voices it.

## 3. Pick the engine

| Engine | When | How |
| --- | --- | --- |
| **A. Higgsfield (AI clips)** | Mixed Media or diorama scenes generated end to end; speed over exactness | `references/higgsfield-pipeline.md` + the look's prompt file |
| **B. Native (raea Vox kit)** | numbers, names or charts must be exact; brand or client work; no generating connector; Vox still-motion | `references/native-build.md`, `assets/VoxKit.tsx`, `scripts/vox_assets.py` |
| **C. Hybrid** (best for reels) | AI collage scenes as plates; captions, figures, charts and maps added natively on top | clips from A placed as `<Video>` in raea; B's components above them |

**Higgsfield needs a connector that can generate.** Look for `generate_video`, `generate_audio`, `explainer_video`, `resolve_explainer_preset` and `list_voices` with ToolSearch ("higgsfield generate"). The Higgsfield connector in this workspace today is **read-only**: it lists models and balance, and can't generate. To enable it, Atheeb opens higgsfield.ai → MCP & CLI, copies the connector, and adds it under Claude Settings → Connectors → Add custom connector. Until then, use engine B, or write the block prompts for Atheeb to run on Higgsfield and finish the clips in C.

Where our rules override the original pipeline:
- **Credits:** post the plan (topic, look, blocks, voice, estimated credits from `get_cost: true`) and **wait for a yes** before the first paid generation of a video, unless Atheeb has already approved a budget for it.
- **Framing:** pass `aspect_ratio` on every clip; the style key alone doesn't set it.
- **Presets:** decline `preset_recommendation` interceptions (3D RENDER etc.) with `declined_preset_id`.
- **Moderation:** named politicians in video prompts fail on Seedance; route faces to `gemini_omni` or describe them unnamed, mid-shot, with censor bars. "Mushroom cloud" gets an nsfw flag.

## 4. Build
- **Lock the style key first** (the Mixed Media preset `80e4dd7b-…`, or the diorama key) and attach it to every clip, so scene 1 and scene 12 look like the same designer made them. Natively, the same holds: one paper palette, one cutout treatment and one camera grammar across all blocks.
- **Block prompts** follow the labelled template (STYLE REFERENCE / SCENE / MOTION / AUDIO / NEGATIVE).
  - Mixed Media: no readable text inside clips.
  - Diorama: exactly one letterpress label per scene, fenced in the negative.
  - Nobody speaks on screen.
- **Voice:** one narrator, the same voice id on every block. Check each take's real duration: aim for 9.0–10.5 s per 10 s block and re-voice outliers. Flowing single sentences time better than choppy name-heavy ones.
- **Redo scene N:** regenerate (or re-render) only that block with the same key, prompt skeleton and voice. Two identical failures mean the prompt is wrong, not the seed.
- **Assemble** (`explainer_video`, at the clips' real width and height) or composite in raea. For reels, prefer bringing the clips into raea: captions come from our `captions` skill, the music arc from `music-director`, and SFX and the master from `sound-design`.

## 5. Other languages
"Now make it in Spanish/Hindi": re-voice every block in the new language with the same visuals, re-time any block that overruns, and re-burn the captions. Indic scripts need Noto Sans <script> (`_Global library/fonts/`): Anton has no Devanagari. Each language is its own deliverable, with its own QA pass.

## 6. QA and delivery
- `qa-delivery` as for any reel. In particular, `zone_check.py` on the final render: burned Higgsfield subtitles and drifting tags land wherever the generator or camera put them, so check them against the Reels zones.
- Every on-screen number and name is checked against the sources. AI-garbled lettering means re-roll, or cover it natively.
- Rights:
  - Higgsfield output and kit-made graphics are copyright-free.
  - Archival photos cut into the collage follow the video's rights mode (`footage-research`).
  - Credit CC BY sources.
- Deliver the MP4, the topic and angle in one line, the full script, the Sources list, and which engine and look were used. Offer `youtube-seo` only when the video is headed to YouTube.

## Learn
Looks, palettes, cutout treatments, prompt fixes and moderation workarounds that worked or failed: `style-library add vox-mixed-media|vox-paper-diorama … --note` and `log --kind approved|rejected`. New reusable props or style keys go into the look's reference file.
