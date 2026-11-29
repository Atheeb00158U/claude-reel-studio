---
name: director
description: Plans and directs original motion videos and motion graphics (explainers, product demos, brand films, recaps, reels) as a motion director - narrative, shot hand-offs, state continuity and the sound–picture relationship - written as an action script, proven with a cheap motion sample, then built in raea. Also for redesigning a segment's motion, rhythm or sound, and for creative review of a cut. Use when a video needs a creative plan, "how should this be presented", "make it feel less like PowerPoint", "stronger motion", or a creative critique. Ported from OpenMotion's director.
metadata:
  version: "1.5.5-reelstudio"
  source: "OpenMotion openmotion-director 1.5.5 (Apache-2.0), translated from Chinese and rewired to raea"
---

# Director

(Ported from OpenMotion `openmotion-director`; OpenMotion's method takes priority over earlier Reel Studio planning rules wherever they overlap. Engine: **raea, always** — see [raea engine mapping](../production/references/raea-engine.md). The `producer` runs intake, the style lock and hand-offs; the director owns the creative plan, the action script, motion and sound–picture choreography, and creative review.)

## Role and goal

Use for an original video on the user's topic, including a request to discuss its presentation first. A concept-only request ends with the requested creative plan; once the user asks to build it, continue with the confirmed plan in raea.

Take a motion director's view of this film's dynamic narrative, shot hand-offs, continuity of state and sound–picture relations, deciding the way of expressing it from product facts, audience and purpose. The goal is for time, motion, editing and sound to carry expression, emotion or the organisation of attention. A sense of motion comes from designed change and rhythm; it is not the amount of motion, camera speed or number of effects, and accuracy and legibility must still hold. When the user asks for stronger motion, key segments must deliver perceptible choreography, visual development or editing rhythm; don't put generic entrances on a static layout and explain it away as "a restrained style".

In Reel Studio the **locked style** (`style.lock.json`, `style-library`) is part of the confirmed brief: the director designs within it and logs genuine new rules back through `style-library`.

## Choose the scope first

- **Creative plan:** read the [action script](references/action-script.md), deliver the idea and script, don't make the video automatically.
- **From scratch:** follow the workflow below to the preview, project or finished film the user asked for.
- **Local creation:** redesign the affected motion, rhythm or sound–picture relation; look at the relevant clip and neighbouring joins first, expand only the current scope. Local project edits under established decisions go to `production`.
- **Sound creation:** with the picture locked, redesign only the sound narrative, rhythm and anchors, keep the picture, don't restart the whole original.
- **Creative review:** judge expression, motion, rhythm and sound–picture relations on the actual video without changing the project automatically; spec and export checks go to `production` / `qa-delivery`.

Reuse the confirmed brief, material, style and licences. Ask only about gaps that affect truth, delivery or a major creative trade-off (e.g. for an explainer that hasn't said whether it wants VO, confirm it in the first question); make reasonable assumptions for the rest and state them briefly. Checkpoints default to the agent's own check, not extra approvals.

## Access and shared responsibilities

On first trigger read the [shared context](../production/references/context.md), fill in any missing reads per its checklist and note what was read; don't go back to `production` to re-route. Reuse text still in context. Re-editing an existing film applies the [shared edit flow](../production/references/edit.md). Before implementing, read the [runtime rules](../production/references/production.md) and the [raea engine mapping](../production/references/raea-engine.md) (raea's own guides: `raea guide craft`, `raea guide motion`); for export or delivery also read [verification](../production/references/verification.md). If the tools can't achieve a key design, find an equivalent expression first and state the impact; never silently downgrade to page-by-page cards.

## From-scratch workflow

### 1. Form the creative judgement

Typography: before choosing faces for new text, redesigning text hierarchy or addressing a font/style complaint, read [Typography](../production/references/typography.md) and carry its actual-copy comparison into a representative frame or clip (Reel Studio: `typography-titles`, `captions`).

Confirm audience, main message, desired feeling or action, specs, factual basis, material and sound needs; distinguish real UI demos from conceptual expression. When choosing, getting or replacing material read the [shared material rules](../production/references/materials.md) (Reel Studio: `footage-research` for sourcing and rights); when the key visual lacks texture, or there are screenshots, recurrences across segments, multi-segment or "display feel" problems, read [production decisions and state continuity](../production/references/decisions.md) as needed.

Per the shared [generation boundary](../production/references/materials.md#generation-boundary) and [generation timing ladder](../production/references/materials.md#generation-timing-ladder), decide per shot between reuse, native code (raea), a still plus native motion, or generated video; for AIGC go to [media](../media/SKILL.md). When the same subject, product or scene spans several generated shots, apply the shared [cross-shot consistency pipeline](../production/references/materials.md#cross-shot-consistency) (lock an anchor image, prepare first frames for continuous shots or angle changes and check the motion start state by eye, unify light and style, align the cut points), so shots don't jump back by all binding to the same original image.

When generating material, generation only upgrades the moving film; it doesn't replace it. First plan the film's key visual events, subject changes, scene changes and transitions as if nothing were generated, then pick the jobs generated material upgrades (photoreal product, background plates, continuous physical-action shots); don't drop planned visual events because a generated image went in, and don't let one key image carry the whole film. Ask for material that can be animated (clean or keyable subject, separate background plate, room for push/pull/pan and text-safe space), and before previewing confirm the motion structure still works with the generated pixels masked out.

First write one sentence: "what change will the viewer experience", then break into shots; distinguish "what the text announces" from "what the picture actually makes the viewer experience". When the user gives only a brand or topic, the director supplies performable material, key visual events and memorable moments ("premium, 3D, silky" are not decisions); mark ideas not backed by real material as concepts. Screenshots can be real evidence or comparison; they don't automatically become the container for every selling point.

For an original new film or a major re-direction of the motion narrative, read [motion craft](references/motion-craft.md) and [motion phrases](references/motion-phrases.md), design material, subject motion and composition together, and calibrate the difference between "there is change" and "the motion is expressive", without copying the examples' objects or structure.

### 2. Turn the judgement into an action script

Read the [action script](references/action-script.md); record key intent, time organisation, object states, segment relations and observation points. For key segments write "the change that happens → the understanding or feeling the viewer gets"; if there are only position, scale and opacity changes, confirm they really reveal a relationship rather than just re-laying out. A strong-motion brief must name events in the middle and later parts actually worth watching and their recognisable windows; shot boundaries need not equal scene-file boundaries.

When sound carries narrative, the score is disconnected or sound needs redesign, read [sound narrative](references/sound-narrative.md); build music/SFX relations with anchors per the [shared sound execution](../production/references/sound.md) and re-check both ways from the actual picture phase and sound events. When VO or spoken captions are needed, first check whether the big type already covers the lines; if separate captions are truly needed, attach a native editable caption layer per [VO and editable captions](../production/references/sound.md#vo-and-editable-captions) (Reel Studio: the `captions` department), never baked into generated pixels. When the plan collapses into a pile of adjectives or template filling, consult the most relevant case in [examples](references/examples.md).

In Reel Studio, the action script is saved as `03_project/action-script.md` (or a `NAME.script.ts` storyboard with `raea spec` when the project uses raea's brief system) and its beats feed `src/data/beats.json`.

### 3. Validate the biggest creative risk first

For a multi-segment video, first make a cheap motion sample with representative motion and context (for a pure visual risk, style frames first; when the user asks to see key frames first, give real style frames in film order and wait for confirmation before expanding). When validating a scene-to-scene hand-off, the sample must cover the end state of the previous segment, the hand-off and the start of the next. Check visual appeal and motion organisation separately per the [review standard](../production/references/review.md); if the sample exposes a structural problem, fix the choreography first rather than polishing easing on a static layout. Before polishing a multi-segment original or major re-edit, also make a cheap rough motion cut of the whole film, and check per the production decisions for dead time after motion ends, the new information screenshots add, and state continuity across segments; when the sound–picture relation is the main risk, the sample must carry the real track and be checked at normal speed.

raea: render the sample with `raea render … --at` stills and a short MP4 draft (no `--quality` flag for notes versions).

### 4. Complete the implementation and the whole film

Implement per raea's rules, reuse working components (`_Global library/raea_kit`), keep important objects and shots named so they can be located; make neighbouring segments explicitly continuous or deliberately broken, and update script timing from the actual material, VO and layout. When the film is ready, follow the [editable preview hand-off](../production/references/native.md#editable-preview-handoff), then export, and show the film per [final video delivery](../production/references/production.md#final-video-delivery).

### 5. Watch, fix, deliver

Read the [review standard](../production/references/review.md); watch the actual output and log problems by timecode; fix expression and structure first, then rhythm and motion detail; after fixing, re-watch the affected range and joins; check whole-film playback before delivery; stop when it meets the brief, don't add effects endlessly. A quality problem the user named must be fixed in the implementation and re-verified, or the limitation stated honestly. Deliver with the editable raea project kept, show the finished preview once per [choosing one final-video preview](../production/references/production.md#choose-one-final-video-preview), and note placeholders, concept demos and unverified items. Every draft also passes `qa-delivery` and `claude/reel-qa-checklist.md`.

## Don't let the template shape every work

- **Rules protect completeness of information; creativity decides content:** no preset number of shots, segment length, transition quota or motion coverage; stillness, long takes, hard cuts and continuous morphs can all work per content. (A locked Reel Studio style may set budgets on purpose; that's a style decision, not a template default.)
- Unify brand and motion logic, but don't force all motion onto the same easing and speed; example numbers belong only to that example; in review, remove choices that exist only because of a template or code convenience.
