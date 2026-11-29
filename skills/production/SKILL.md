---
name: production
description: Executes scoped work on an existing video under established creative decisions - local text/colour/timing edits, asset or music replacement, volume changes, previews, technical troubleshooting, raea renders, export verification and delivery - and holds the shared production rules every Reel Studio department reads (context, edit flow, materials, decisions, review, sound, typography, fonts, verification, reference measurement). Use for "change this line", "swap the music", "re-render", "export it", "why won't it render", or when another skill points to production/references. Ported from OpenMotion's production skill, rewired to raea.
metadata:
  source: "OpenMotion openmotion-production (Apache-2.0), translated from Chinese and rewired to raea"
---

# Production

(Ported from OpenMotion `openmotion-production`; OpenMotion's method wins wherever it overlaps older Reel Studio rules. Engine: **raea, always** — [raea engine mapping](references/raea-engine.md); Remotion only with Atheeb's approval.)

## Role and goal

Carry out project operations and the agreed delivery under confirmed creative decisions: restore the existing project and what must be kept, check the affected content and the actual output. Detailed methods are in the shared references; this entry handles general project work.

The agent picks the entry by this round's intent; specialist tasks can go straight to their skill. Whether a project came from a template or a recreation doesn't decide the entry of every later round; the same agent reuses the project and decisions.

## 1. Restore this round's scope

Read the [shared context](references/context.md); reuse the existing brief, material, project, licences, locked style and text still in context. Restore the current stage, kept items and completed operations, and fill in dependencies for this task. Continuation state comes from the conversation, existing records (`STATE.md`, README, DELIVERY_NOTES) and the actual project; having read an entry isn't the same as having restored state.

This entry covers, in an existing editable raea project: changing text, colours or local timing to a set requirement; replacing chosen material/music; adjusting volume; previews; technical checks; project troubleshooting; and export-only. When there is only a finished file or link and no matching editable project, go to `recreate`; an MP4 can't be treated as an editable project. New narrative, motion or sound–picture choreography goes to the specialist scope below; local creative work expands only the affected content.

## 2. Project operations and delivery

1. When changing existing content read the [shared edit flow](references/edit.md) to settle the change, the kept items and the knock-on effects; query, preview, review or export follow this round's scope.
2. When changing existing project content, once the final video is ready present it per the [continuing-edit preview rules](references/native.md#continuing-edits). Before operating on the project read the [runtime rules](references/production.md); before writing native content also read [native authoring](references/native.md) and `producer/references/engine-raea.md`. Confirm the video folder and its current state; reuse completed operations.
3. When choosing, getting or replacing material read the [shared material rules](references/materials.md); generated or replacement material takes the original's place, keeping the confirmed motion, holds and edit — add motion or re-cut only when the user asks; fill in other affected quality rules per the shared context. Swapping stock music or changing volume also re-checks sound–picture anchors and existing SFX; with the picture locked, keep the visuals.
4. Check affected ranges, joins and kept items. Exports or deliveries needing a new render read [verification](references/verification.md) and render the reviewed project state; check for an applicable existing render first. Record technical pass, creative quality, normal playback and listening separately. Run `qa-delivery` and `claude/reel-qa-checklist.md` before any draft is shown.
5. Stop at the stage the user asked for — plan, preview, project or finished film. Deliver the actual result, the checks and necessary limits. Show the final once per [choosing one final-video preview](references/production.md#choose-one-final-video-preview); extra file copies and downloads only on request.

## Specialist navigation

For a round that hasn't picked an entry; clear specialist tasks go straight to their entry. General project work doesn't restart a specialist creative flow just to fill in quality rules.

| This round's task | Go to |
| --- | --- |
| Original new film, motion graphics, creative plan, major narrative re-edit | [director](../director/SKILL.md) (via `producer` for intake and the style lock) |
| Redesign local motion, rhythm or sound narrative, or judge creative quality | `director`'s local creation / review scope; even with a locked picture, sound alone can be designed |
| Use a chosen editable template or adapt its source | [template-to-video](../template-to-video/SKILL.md) |
| Explicitly rebuild a reference video into a reusable template folder/ZIP | [video-to-template](../video-to-template/SKILL.md) |
| Rebuild this film from an actual video; only a finished file/link and no editable project, even for a few word changes | [recreate](../recreate/SKILL.md), with its recreation and measurement methods |
| A reference video only for style inspiration | `director`; a new saved style from 10–20 references is `reference-analyst` |
| A still design, poster, thumbnail, social card or deck frame | [design](../design/SKILL.md) |
| Generated image/video/speech/music assets | [media](../media/SKILL.md) |
| A playable ad or game | [game](../game/SKILL.md) |

Judge ambiguous requests from the user's goal and existing material; fill only gaps that affect routing or truth. Links and files are input forms, not automatically a recreation. Check template sources and exact ids per [template capabilities](references/templates.md); fill in an original brief with [intake](references/intake.md).

## Shared references (index)

`context` · `edit` · `production` (runtime adapter) · `native` (raea authoring) · `raea-engine` · `materials` · `decisions` · `review` · `sound` · `typography` · `fonts` · `verification` · `reference-video` · `templates` · `portable-project` · `intake`. Scripts: `scripts/measure.py` (probe, cuts, events, frames, curve, ink, look, extract), `scripts/verify_export.py`, `scripts/prepare_font.py`, `scripts/font_specimen.py`.
