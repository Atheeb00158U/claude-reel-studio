---
name: video-to-template
description: Rebuilds a reference video (pure motion graphics, or mixed media with products, people or audio) into a reusable editable raea template - source, local assets, preview, cover, TEMPLATE.md editing guide, folder + ZIP in _Global library/templates - faithful to the reference's pictures, motion and pacing with every replaceable thing easy to swap. Use only when a reusable template is requested ("turn this reel into a template", "make this format reusable"); one-off recreation is recreate, adapting an existing template is template-to-video, original videos are director, and a saved look/rule set is style-library. Ported from OpenMotion's video-to-template skill.
metadata:
  source: "OpenMotion openmotion-video-to-template (Apache-2.0), rewired to raea"
---

# Video to template

(Ported from OpenMotion `openmotion-video-to-template`. Engine: raea — [raea engine mapping](../production/references/raea-engine.md). A template is structure + motion; a Reel Studio **style** is look + rules. When a reference should become both, make the template here and the style with `reference-analyst` → `style-library`.)

Read the [shared context](../production/references/context.md) for the current scope and reuse text already read. Revisions to an existing template draft use the [shared edit workflow](../production/references/edit.md). Recreating a finished video without a reusable-template deliverable stays with [recreate](../recreate/SKILL.md).

Deliver a reusable raea project with local assets and an actual preview. Keep controlled text, brand overlays, graphics and timing editable (`src/data/`). When reference footage, product imagery or sound carries part of the film, rebuild that role as a separate, replaceable asset in the same timeline.

Closely match the reference's pictures, composition, motion and pacing while keeping editability. Reproduce texture, depth and lighting present in the reference; don't add decorative effects just to look more polished.

When a reference comes with change requests, deliver the faithful template first and apply the changes separately through `template-to-video`; don't mix a remix into the faithful baseline.

Follow the [shared material policy](../production/references/materials.md). Use the [mixed-media workflow](references/rebuild.md#rebuild-mixed-media-shots) only when images, footage or audio need sourcing or recreating. Code-only motion never enters provider setup or generation. Rights: the template's bundled media must be redistributable for its intended use; someone else's reel is a reference — its footage never goes into the package.

## Understand the requested result

Obtain and read the whole reference with the shared [reference reading and measurement](../production/references/reference-video.md) method before choosing an implementation (`production/scripts/measure.py`; earshot for sound). Keep the link's URL and the local copy's checksum.

Keep the reference's content, wording, brand, composition and motion as they are; don't pre-substitute them. Content replacement happens later with `template-to-video`.

Work independently on ordinary creative decisions. Where the reference is ambiguous, choose the most faithful reasonable option and record the choice and trade-off in `TEMPLATE.md`. If generation needs spend consent not covered by the task, follow [media](../media/SKILL.md) for the planned batch. If an input can't be obtained or decoded, report the specific blocker.

## Choose an editable representation

Apply the shared [editable representation](../production/references/reference-video.md#choose-an-editable-representation) and [text and fonts](../production/references/reference-video.md#text-and-fonts) rules. A template's content stays editable for later replacement: keep wording, brand, images and named objects easy to locate, declare common edits in `src/data/`, and make distinctive lettering settable for new words. Record font substitutions and other approximations in `TEMPLATE.md`. For moving texture or particle breakup, use `recreate`'s [rendering helpers](../recreate/references/rendering.md) (tested in raea).

## Make and check the work

Read [native authoring](../production/references/native.md) and the [runtime adapter](../production/references/production.md). Build in a separate working folder (`_Global library/templates/<id>-work/` or the cloud workspace), starting from `_Global library/raea_kit` components copied in (not imported from the library, so the package stands alone). Put supplied local files in `src/media/`.

Use the shared [measurements](../production/references/reference-video.md#measure-specific-questions) for questions needing exact timing, dimensions or layout, and [record them](references/measure.md) in `TEMPLATE.md`. Use the [rebuild guidance](references/rebuild.md) for grouping, media and edit dependencies. For an unfamiliar or difficult visual system, a short representative segment can establish the approach before expanding the film; advice, not a mandatory stage.

Compare actual frames with the reference while developing (`recreate/scripts/measure_frame.mjs`) and apply the shared [fidelity checks](../production/references/reference-video.md#check-fidelity-and-edit-dependencies): bounded repair, hard cuts, edit dependencies. Record an issue bounded repair doesn't resolve in `TEMPLATE.md` and move on.

Finish with [technical checks and packaging](references/verify.md) and the [portable project contract](../production/references/portable-project.md). Deliver the complete folder/ZIP, preview and cover with one `TEMPLATE.md` inside, into `_Global library/templates/` (+ its README line). Keep the reply short: the folder, preview and original-versus-template comparison; what can be changed; where it still differs from the original. Technical results stay in `TEMPLATE.md`; mention one only when it affects the user (a silent tail, a substituted font). Humans decide visual acceptance; don't reject or rework repeatedly because of a similarity score or your own taste.

Keep two checks separate: reference-to-rebuild uses diagnostics and human judgement; the package check confirms the unpacked ZIP renders elsewhere (a fresh folder, `raea render`) without missing files or creator paths, with the frame rate, frame count and duration of `preview.mp4`. It isn't a pixel comparison; don't spend repair rounds on invisible differences.

[Guidance sources](references/rule-sources.md) separates reviewed material, observed evidence and advice. Don't treat one sample or another product's documentation as a universal guarantee.
