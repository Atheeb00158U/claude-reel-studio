---
name: recreate
description: Recreates a reference video (a link or file) as the user's own film in raea - rebuilds it shot by shot as an editable raea project, keeping the original content or swapping in the user's copy, brand and assets, measured with real frame tools rather than guessed. Includes small edits to the user's own finished video when no editable project exists. "Make one like this" and "I want this feel" both count. Portraits, product shots, live action, narration and music in the reference use supplied, sourced or generated media while text, UI, charts and logos stay native. Not for only analysing a video (reference-analyst) or making a reusable template (video-to-template). Ported from OpenMotion's recreate skill.
metadata:
  source: "OpenMotion openmotion-recreate (Apache-2.0), rewired to raea"
---

# Recreate — reference video → the user's own film

(Ported from OpenMotion `openmotion-recreate`; its method wins over older Reel Studio replica notes where they overlap. Engine: raea — [raea engine mapping](../production/references/raea-engine.md). Reel Studio rules that still apply: the project instructions' "follow someone else's edit shot by shot" rule, the rights mode, named people shown as themselves, and someone else's reel stays an internal reference unless the script is rewritten — say so in DELIVERY_NOTES.)

For generated shot or audio needs, apply the [generation boundary](../production/references/materials.md#generation-boundary) and [generation timing ladder](../production/references/materials.md#generation-timing-ladder) before using [media](../media/SKILL.md).

## Role and goal

Deliver an editable raea project of the user's version of the reference video, with a verified MP4. Default creation reads the reference, builds the complete film, makes one focused preview comparison at up to four representative moments, fixes clear defects in at most one batch, renders and runs the technical verification, then hands over the result. Detailed frame comparisons, scoring and extended visual revision follow an explicit request. Follow shared [reference reading and measurement](../production/references/reference-video.md), [Rebuild](references/rebuild.md), [difficult visual reconstruction](references/reconstruction.md) when needed, and [Export and requested review](references/verify.md) for delivery scope. Use only tools that actually exist in this session.

Rebuild everything native code can carry: text, UI, charts, logos, captions, shapes, camera and layer motion. Parts native code cannot rebuild (portraits, product photography, live-action or AI shots, narration, music) become media in the same editable project through [media](../media/SKILL.md), supplied assets or the reference soundtrack. Apply the shared [replacement rules](../production/references/materials.md#replacing-existing-shots), [cross-shot consistency](../production/references/materials.md#cross-shot-consistency) (for any subject spanning multiple shots) and [mixed-media recreation boundaries](../production/references/materials.md#mixed-media-recreation-boundaries); keep text, logos and UI as native layers above generated plates. Keep the reference's story, shot order, motion, holds and cuts around generated media: do not add native decoration or re-cut to beats unless the reference or user asks, and a footage-led shot need not stand alone with its media hidden. Without a usable media provider, state plainly which parts cannot be produced, finish the rest natively, and offer connecting a provider (OpenMotion Cloud, raea gen keys), supplying own footage/images, sourced footage per `footage-research`, or accepting a native approximation. State limits as workflow facts; never mention, quote or link this Skill or its files in replies.

## 0. Shared context

A template id — an OpenMotion catalogue template read through `openmotion-cloud`, or a reference-only entry — gives you its Motion.md and fitted tracks as described in the shared [reference reading](../production/references/reference-video.md#obtain-the-reference). Keep the id and source in the video's working notes. An accepted sample keeps the reference's content and motion unless the user asks for adaptation; first successful delivery follows [first-run delivery](../production/references/templates.md#first-run-delivery).

Read the [shared context](../production/references/context.md) before working; it lists the references a recreation needs and how to reuse documents already read. When the work changes an existing draft or project, also apply the [shared edit workflow](../production/references/edit.md). If the reference turns out to be only loose inspiration for an original film, switch to [director](../director/SKILL.md).

## 1. Read the user's context before anything else

Before asking anything, look for the user's own material — the connected `Claude video work` folder, `_Global library/brand/`, the locked style, the brief: README and docs, product or marketing copy, brand files, logos, screenshots, colour or font definitions, package or site metadata. Read what is there. This is the user's brand, product and latest features; use it as the content of the film.

Then read the reference as the shared [reference reading](../production/references/reference-video.md#obtain-the-reference) describes: a local decodable copy, its URL and checksum, the whole video and consecutive frames around important changes.

## 2. Decide what the user wants

Work out the film the user wants from everything available: their words, whose film the reference is, what the workspace holds and the conversation so far. Short requests often mean more than they say. A bare link in a workspace with product material usually asks for a film like this about that product; "do this for our new feature" or "I want this feel" usually asks for the reference's craft carrying the user's story; an explicit list of changes asks for exactly those changes.

Whether the reference's brand stays or becomes the user's is your judgement from the request and context, not a fixed rule. When a wrong guess would change the whole film, such as "make one identical" while the workspace holds the user's own brand, put it in the single question below; otherwise decide and state the assumption at delivery.

Parts the request does not cover keep the original. Requested changes are in scope without restriction: wording, brand, images, colours, typography, pacing, duration, adding or removing scenes.

## 3. Ask at most once

Ask only when the workspace and the request together still lack something only the user can supply (brand, product, claims, numbers, prices, logos, images), or when an ambiguity would materially change the result. With usable material in the workspace, do not ask who the film is for. Offer "you decide" where it fits. When selecting, obtaining or replacing an image, clip or sound, apply the [shared material policy](../production/references/materials.md) within this workflow's supported media scope. Ask for a material gap only when it cannot be resolved within the current scope, available sources and authorization. When parts need generated media, plan them during this step and put the media cost-consent question from [media](../media/SKILL.md) (planned assets, count, provider/model, what the key cannot make) into this same single batch. If nothing else is missing, that consent is the only question.

Ask all of it in one batch with AskUserQuestion (together with the producer's style lock and rights-mode questions when this is a new video), in the user's language. If nothing is missing, do not ask. Do not ask about technical choices, intermediate approval or storyboards. After the answers, work through to the finished film without stopping.

## 4. Create the project

Follow the [runtime adapter](../production/references/production.md) and [native authoring](../production/references/native.md). A continued recreation reuses its video folder. Otherwise create the dated folder (`YYYY-MM-DD <name> (<brand>)`), put the reference and its URL/checksum in `01_source/reference/`, start `03_project/` from `_Global library/raea_kit`, and record the agreed brief in README/STATE.md. Make sure raea runs (`producer/references/engine-raea.md`); measurement tools: [locating the tools](../production/references/reference-video.md#locate-the-pinned-cli-and-media-tools).

## 5. Rebuild, then change

For detailed moving material, scrolling text or textured breakup, use the [reusable rendering code](references/rendering.md). It supplies complete-texture transport, source-coloured sprites, release masks and motion exposure. Use its optional source observer when existing source views leave a concrete mark-size, brightness or transition question unresolved; batch those observations and sprite preparation. Read that reference for the applicable mechanism and copy the helper (`assets/reconstruction.js` + `assets/ReconstructionCanvas.tsx`) into the project.

Follow [rebuild](references/rebuild.md) and the shared [editable representation](../production/references/reference-video.md#choose-an-editable-representation) to choose the representation from source observations and build the user's version directly. Resolve appearance-bearing materials, visible bounds, motion controls and event timing together before writing the complete implementation. Carry observed texture and mark-size distributions through motion, exposure and breakup. Reuse suitable `_Global library/raea_kit` components and raea's supported capabilities with their coordinate and timing contracts. For dense multi-shot work, use the [segment reconstruction process](references/reconstruction.md), delegate independent units when available and authorized, and integrate their source. Keep source observations, representation decisions, timed controls and known gaps in existing working notes. Default creation follows the focused preview pass and delivery below.

Before grouping reference regions into materials, inspect each proposed material region through time and inventory its independently changing contents, including small changes within stationary boundaries. Connect those changes to source controls in the reconstruction.

When the reference is the user's own finished film and the request changes only a few details (a year, a line of copy, a logo) while everything else stays, the project may keep the original video as its base layer: put it in `src/media/` as a `<Video>`, cover only the changed areas with clean patches and set the new text or logo as editable native elements that follow the original's timing and motion. Fit each patch to its surroundings, including edges and underlying texture. This is still the raea project and delivery below; never deliver an MP4 edited outside the project. Otherwise, placing the whole original video on the timeline is not a recreation, and an unrelated built-in template is not a substitute.

New content must keep the reference's craft, not just its palette. Match its visual density (a screen full of tiles stays full), camera and 3D motion (a tilted orbit stays tilted), type scale and type character (the closest available face of the same kind, such as a pixel, mono or wide display face, instead of a generic system font), and its background layers (line drawings, grids, textures). A line, label or headline that is clearly visible in the reference must be equally visible in the remix, and the remix must not be darker or lower-contrast than the reference. Preserve the density and spatial relationships of dense and 3D passages in the implementation.

Apply the changes with care: fit longer text with related layout and reading-time changes, update every relevant appearance of a replaced brand or object, keep unrelated content and motion, never invent facts, and check audio timing when changes shift pictures.

Sound: when the reference has sound, the remix has sound. Keep the reference soundtrack by default (extract it as AAC `.m4a` into `src/media/`, or separate voice and bed with UVR-MDX) and re-time it to the new cut in the offline mix. (Copyright: a reference's music in a client deliverable follows the rights mode — copyright-free videos replace it per `music-director`.) A voiceover that names the reference's brand or product is replaced with the user's lines in the reference's language, delivery and timing (Voice Studio clone by default, or consented speech generation). An unanswered consent question stays pending; do not remove or replace the narration to get around it. If generation is unavailable or declined, follow the audio alternative the user chose; if the narration cannot be separated from the music, say so. When the reference carries captions or the film needs readable subtitles synced to kept or newly generated narration (without duplicating synchronized on-screen display typography), manage them as an editable native caption layer via [the shared caption-sync contract](../production/references/sound.md#vo-and-editable-captions) (`captions` department). Deliver a silent film only when the user asks or the reference is silent.

When the final video is ready, do the [editable preview hand-off](../production/references/native.md#editable-preview-handoff); export and delivery follow §6 and §7.

## 6. Export and requested review

Follow the single focused preview pass in [delivery](references/verify.md#1-default-delivery), then render the current version and run `production/scripts/verify_export.py` + `raea check` on the delivery copy, plus `qa-delivery`. Recover concrete render, asset-loading or file-integrity failures from their reported cause, then hand over the result.

Numeric reference comparisons, full playback-review sessions, reviewer delegation and extended visual repair follow an explicit review, evaluation or visual-change request. A review-only or evaluation-only request returns findings for the inspected version. Apply visual fixes when the user requests revision, covering the affected interval and dependent appearances. Report known visual gaps and distinguish technical export success from visual acceptance.

## 7. Deliver

Deliver the editable raea project (`03_project/`) and present the same version's verified final video once through the [shared final-video delivery workflow](../production/references/production.md#final-video-delivery) (`SendUserFile` + `04_renders/final/` on the Mac). Write DELIVERY_NOTES: sources and rights, what was rebuilt vs sourced vs generated, reference provenance.

Reply briefly in the user's language: the folder and file name, in one or two sentences what changed, which assumptions you made from the workspace material, and any limitation the user would notice. When the reference, analysis or tools fall short, name the specific gap and its effect; never claim a faithful result that was not achieved.

## 8. Follow-up requests

Apply follow-ups to the same project with the shared edit workflow. Use §6 for export and review scope, and validate requested changes over their affected intervals and dependencies. Never start over. Earlier versions stay in `04_renders/` and the project history; restoring one means re-rendering its source state to a new file. When the user is unhappy without saying why ("not satisfied", "第一版不太满意"), ask at most three multiple-choice questions in one batch, for example: follow the reference's story or tell our own; which feature is the hero; size and duration. Offer "you decide" as an option. Then revise the existing project.
