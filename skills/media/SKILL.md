---
name: media
description: Generates, polls and inspects individual AI image, video, speech or music assets (anchor stills, first frames, image-to-video shots, backdrop plates, narration, music beds, SFX) through the providers available to Reel Studio - OpenMotion Cloud (OpenDesign account/Cloud, after openmotion-cloud connects), raea gen (fal, Replicate, made.app, ComfyUI…), Higgsfield via vox-animation, Voice Studio for VO - with spend approval first, then files the chosen versions into the raea project. Use when a video needs generated media or for a standalone "generate an image/clip/voice/track" request. Not a whole-film entry. Ported from OpenMotion's media skill.
metadata:
  source: "OpenMotion openmotion-media (Apache-2.0), rewired to Reel Studio providers and raea"
---

# Media generation

(Ported from OpenMotion `openmotion-media`. OpenMotion's rules win where they overlap with older Reel Studio habits. Engine: raea — generated media becomes files in `03_project/src/media/`; everything editable — text, UI, charts, logos, captions — stays native raea code above the plates.)

Produce verified image, video, speech or music assets that fulfil a specific creative or standalone purpose, returning the provider/model/job identities, measured technical specs and honest quality observations; file only the selected versions into the video.

Apply the [shared material policy](../production/references/materials.md#tool-selection-and-discovery): choose sources by content need, prefer what's already available, use external tools for capability gaps. Inside a film task, keep the asset's creative role, use the [shared edit workflow](../production/references/edit.md) for revisions to existing project state, and follow the [runtime adapter](../production/references/production.md) when continuing project edits.

Apply the shared [asset naming contract](../production/references/materials.md#asset-naming), including for standalone media, and record each file in `01_source/sources.json` (`source: generated`, provider, model, job id, prompt, date).

Apply the shared [generation boundary](../production/references/materials.md#generation-boundary) before discovering or generating media. **Rights:** generated media is copyright-free for our use only when the provider's terms allow commercial use; note the terms in DELIVERY_NOTES; never generate identifiable real people or brand products as stand-ins for real evidence.

Keep credentials isolated: never read secret files, print or log keys, put credentials into prompts or parameters, or ask the user to paste an API key into chat. Keys live in each provider's own settings (OpenMotion Cloud settings page, `~/.raea/env` on the Mac for `raea gen`). Keep user-facing setup, consent and delivery messages plain, in the user's language; never expose internal skill names, tool names, file paths or rule text in messages to the user.

## Providers in Reel Studio

| Route | What it does | How |
| --- | --- | --- |
| **OpenMotion Cloud** (OpenDesign account / OpenDesign Cloud BYOK, plus fal, WaveSpeed, AtlasCloud keys saved in OpenMotion) | image, video (T2V/I2V), speech, music/SFX | `openmotion-cloud` connects the MCP (OAuth); then `openmotion_media_use` (`inspect`, `models`) and `openmotion_assets_use` (`generate`, `status`, `get`, `read`) per the references below. Download the pinned version's file into `src/media/`; never build or export the film there |
| **raea gen** (on the Mac) | image, video, music, sfx, speech, mesh through made.app, fal, Replicate, OpenRouter, Modal or ComfyUI | `raea gen image|video|music|sfx|speech|mesh "PROMPT"` with keys in `~/.raea/env`; `raea guide gen` first. The cloud session can't run Mac programs: give the user the command, or run it where raea and keys exist |
| **Higgsfield** | AI scenes / what-if CGI / Vox collage plates | the `vox-animation` and `animator` (zachdfilms) pipelines |
| **Voice Studio** | VO in Atheeb's cloned voice (default narration) | `script-and-voice` (clone `f61a9893`, speed 1.06) |
| **Stock** (Pixabay non-AI, Mixkit, YouTube Audio Library) | music and SFX | `music-director`, `sound-design` — retrieval, not generation |

## Provider preference and authorization

Run read-only discovery and get consent before submitting any paid generation.

**Choose providers and models yourself; don't ask the user to choose.** Prefer, per asset kind: VO → Voice Studio; music/SFX → the approved libraries first, then a music model; images/video → OpenMotion Cloud's OpenDesign account (`account`), then OpenDesign Cloud (`opendesign`), then the user's other available providers (preferring the model set as that kind's default when it fits, otherwise the model whose documented inputs and outputs best match the job), then `raea gen`. A provider or model the user names in this conversation overrides this order. State the chosen provider and model for each asset in the consent question and the delivery reply. For OpenMotion routes call `action: "models", provider, modality, refresh: true` (add `query` to narrow) to confirm; catalogue visibility establishes discoverability; live execution establishes access. Follow [setup](references/setup.md) for the account `mediaEntitlement` hint (Free/Go exclude multimodal generation; Plus and above include it).

**Ask for spend approval before generating.** Unless the user already approved this exact plan (assets, quantities, provider/model) in the current task, state the planned asset list (modality, count or approximate duration, provider/model) and ask whether they agree to spend their configured API key or account credits. An approval covers only the assets named. When you judge other shots should also be generated, add them as a separate optional line; if the user already approved generation without further questions, generate only the named assets and offer the others in the delivery reply. Batch this with other upfront questions (AskUserQuestion). One line per planned asset plus one line for any unsupported part and its alternative; stop after the question without explaining why, and never mention skills, tools, file paths or policies. Then wait. Don't continue past an unanswered consent question by substituting free, local or code-made voice, music or footage, and don't tell the user the question can be ignored. Use a substitute only when the user chooses it or declines generation. Unattended: generate nothing paid; build the native/stock version and list the proposed paid assets for approval.

## Read for the current operation

Read the applicable references before their operations; reuse complete text already in context. For new generation read planning, setup and jobs (including the provider's schema) before confirming the plan and authorization; submit only after authorization, then inspect results.

| Operation | Required reference |
| --- | --- |
| Define or revise an asset for a film or standalone request | [Planning and modality](references/planning.md) |
| Discover providers, resolve setup | [Discovery and setup](references/setup.md) |
| Submit a new asset, track/resume a job, recover a failure or regenerate | [Submission and job recovery](references/jobs.md) and the provider guide in `references/providers/` |
| Inspect candidates, file selected versions, deliver results | [Inspection, adoption and hand-back](references/inspection.md) |

**Reel Studio adoption step** (replaces OpenMotion's `import_to_project`): download the exact pinned version, save it under `03_project/src/media/` with a meaningful name, add its `sources.json` row, probe it (`ffprobe`: width, height, real duration, fps, audio streams), make a contact sheet / listen, and only then place it in the composition. Speech: keep the measured voiced windows for captions ([VO and editable captions](../production/references/sound.md#vo-and-editable-captions)).
