---
name: template-to-video
description: Makes a video from an existing editable template - a raea template in _Global library/templates, a supplied raea project folder or ZIP, or a previous Reel Studio video reused as a template - preserving its agreed structure, motion and style while swapping copy, brand, media or narration; also browses and recommends templates (including OpenMotion's catalogue as references). Use for "use this template", "make another one like video X", "which templates do we have", a 10-second preview of a template, or adapting a dense outline into a template. Reference-only videos go to recreate; making a reusable template goes to video-to-template. Ported from OpenMotion's template-to-video skill.
metadata:
  source: "OpenMotion openmotion-template-to-video (Apache-2.0), rewired to raea"
---

# Template to video

(Ported from OpenMotion `openmotion-template-to-video`; OpenMotion's method wins where it overlaps. Engine: raea — [raea engine mapping](../production/references/raea-engine.md). Templates are raea projects ([portable project contract](../production/references/portable-project.md)); OpenMotion catalogue templates are references, rebuilt through `recreate`/`video-to-template`.)

## Scope and shared execution

For an accepted first recommendation, read [first-run execution and recovery](references/first-use.md#first-run-experience-defaults) before choosing the delivery branch below. For unchanged MP4/project delivery from a selected template, follow [unchanged template file export](references/unchanged-export.md). For a supplied folder or ZIP, go directly to [the supplied project](#open-the-supplied-project).

Turn the selected editable template into the requested draft, editable project or finished video, preserving its agreed structure, motion and style; lock the Reel Studio style the producer chose (a template is structure, a style is look and rules — the locked style wins on look where they conflict, and the conflict is stated). Read [shared context](../production/references/context.md) once and apply only the dependencies this scope needs; reuse completed operations.

Changes to existing content use the [shared edit workflow](../production/references/edit.md), including required related changes, preserved content and [in-place edits and structure checks](../production/references/edit.md#in-place-edits-to-large-files-and-structural-check-before-saving). When adapting a dense multi-dimension outline, producing a partial-duration preview (such as a 10-second preview first), or combining them with replacement media or narration, read [template adaptation and partial previews](references/adaptation.md) before writing any source; rewriting, deleting or summarising the template's scenes into text cards while keeping the composition registered is a violation. Missing instructions and target sources must finish returning to the model before a later call applies the template, imports, writes or renders. Entering this skill again doesn't create another copy, apply the template again or repeat a completed render.

When selecting, obtaining or replacing assets, read the [shared material policy](../production/references/materials.md) (rights mode via `footage-research`), applying its [generation timing ladder](../production/references/materials.md#generation-timing-ladder), [replacement rules](../production/references/materials.md#replacing-existing-shots) and [cross-shot consistency](../production/references/materials.md#cross-shot-consistency) while keeping the template's agreed structure, motion and content constraints. A generated or replacement asset takes the planned asset's place; keep the accepted motion, holds and cuts; don't add movement or re-cut unless asked. An unchanged preview doesn't trigger asset acquisition.

## Browse or recommend templates

For discovery rather than creation, follow [browsing and recommendations](../production/references/templates.md#browsing-and-recommendations): a labelled cover sheet of `_Global library/templates/` (and OpenMotion's library link when the user wants it and `openmotion-cloud` is connected). Give grounded candidates without creating a video folder, acquiring assets or restarting creative intake. An already selected template plus an explicit creation request continues below.

When an adaptation needs a new editorial outline, read the optional [template recipes](references/recipes.md). Keep an accepted template's structure unless the request changes it; unchanged delivery and local edits don't load recipes.

## Open the supplied project

A template is a complete raea project. For a supplied folder or ZIP (or `_Global library/templates/<id>/`), copy/unpack it into the new video's `03_project/` and resume that copy on later turns. Read `src/Video.tsx`, `src/data/` and `TEMPLATE.md` (older Reel Studio projects: README / progress doc) before changes or a fresh render. Keep source and assets; don't require a template id or registration.

For an unchanged MP4 request, use the packaged `preview.mp4` when it decodes, belongs to that source and meets the requested spec; deliver its exact bytes. If it's missing, stale, unreadable or mismatched, or the user asks for a fresh render, render the source once with raea and verify it.

An external reference video is not an editable template: ordinary recreation uses [recreate](../recreate/SKILL.md); a reusable template uses [video-to-template](../video-to-template/SKILL.md). An OpenMotion catalogue template (HyperFrames HTML) is reference-only here: route it once, carrying the selected source and scope, rather than substituting an unrelated example.

Media go into `src/media/` with `sources.json` rows; fonts via `@font-face` (`production/scripts/prepare_font.py`). After an outside edit (the user changed files on the Mac), read the newer source and re-apply the intended edit.

## Unchanged: hand over the preview; changed: edit the working project

With no requested changes, the template's own `preview.mp4` already represents that source: don't render, export, copy or compare it — send it and say where the project is. On a continued project that has already been edited, the original preview is no longer the current result. Render only when the user asks for a file. Render a project copy with `raea render src/Video.tsx -o <out>.mp4` (background job in the cloud).

Before editing, ask when the request needs facts or assets only the user can supply (brand, product, claims, prices, images), or when an ambiguity would materially change the result. Ask everything at once (AskUserQuestion). Decide minor layout and timing yourself and mention them briefly. Ask nothing for an unchanged render.

With requested changes, apply the shared edit workflow to the working project. Use the data files when helpful; edit TSX, scene structure and media directly when the request needs it. Keep unrelated content and motion. For longer wording, make the related wrapping/layout/reading-time changes instead of forcing it into the original interval. Keep replaced wording in the template's type character (same pixel, stencil, wide or display style), not a generic fallback. Check text fit and media crops after edits. When replacement footage is shorter than its slot, first use other supplied shots or shorten the hold where the soundtrack and following cuts allow; slow motion, freeze frames or repeats are fallbacks. Name any slowed, frozen, repeated or generated shot in the reply; when fewer clips fill more slots, say how many slots each fills. When new narration plays over footage of a person speaking, their mouth won't match: say so, and use their own recorded sound when supplied. Update every relevant repeated appearance of a replaced brand, image or named object. Don't invent prices, claims or other facts.

When a reading hold shifts later pictures, check existing audio timing too; keeping the audio file doesn't prove sync or continuous sound. Report any retained mismatch or silent tail. When the request replaces narration, time scenes and captions to the delivered voice track (Voice Studio VO by default) instead of keeping the old duration with unplanned gaps, and report the resulting length. Keep the caption layer synced and legible via [VO and editable captions](../production/references/sound.md#vo-and-editable-captions).

### Keep the template's real composition intact

Don't wipe, rewrite, summarise or repoint the template's composition into a text-card or slideshow deck; follow [in-place edits](../production/references/edit.md#in-place-edits-to-large-files-and-structural-check-before-saving), read [template adaptation and partial previews](references/adaptation.md) for a dense outline or partial-duration preview, and for non-Latin copy on a Latin template follow [font preparation](../production/references/fonts.md#use-the-normal-project-write-boundary).

## Hand over the editable result

When the final requested video is ready, do the [editable preview hand-off](../production/references/native.md#editable-preview-handoff).

## Verify and deliver

For an edited request, check the changed content and its related motion and sound on real renders (stills for layout; a short MP4 for motion), then the [shared final-video delivery](../production/references/production.md#final-video-delivery) with [verification](../production/references/verification.md) (`verify_export.py`, `raea check`, `qa-delivery`). Explicit draft, editor-only and review-only requests don't render.

Before rendering an edited project, run `raea check --quick src/Video.tsx` and render one still; fix structural errors while keeping the picture unchanged; apply the same repair when the supplied template itself fails and record it in `TEMPLATE.md`.

Compare the requested content, related layout/timing and unchanged sections against the template's `preview.mp4`. Verify supplied replacement assets are actually used and old brand content doesn't remain anywhere relevant. Record passed, failed and unrun checks separately in the copy's `TEMPLATE.md` / DELIVERY_NOTES. Keep the reply short and in the user's words: folder and file name, one or two sentences on what changed and only the limitations they'd notice (slots per clip, mouth mismatch). For an unchanged request, one completion sentence. Humans decide visual acceptance; don't give a subjective pass/fail verdict.

For edited or freshly rendered requests, apply the [review standards](../production/references/review.md); changed multi-scene relationships use [decisions](../production/references/decisions.md); sound changes load the shared sound references. These don't restart original creative intake or impose a new style on the template. Stop at the requested stage.

If edits change the template's data fields, keep them connected or remove stale ones and explain the source entry; a declared field alone doesn't prove the control still works.
