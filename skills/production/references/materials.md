# Shared material selection and source priority

(Ported from OpenMotion `openmotion-production/references/materials.md`; Chinese sections translated; tools rewired to Reel Studio. Sourcing, rights modes and quality bars are executed by `footage-research`; generation by `media` / `animator` / `vox-animation`; everything is composed and rendered in raea.)

Read when visual or sound material must be selected, obtained or replaced; viewing, previewing or exporting existing content doesn't trigger this page. Every production entry shares these rules, keeping the current project and creative decisions without re-routing.

## Generation boundary

Reel Studio can generate images, video, speech and music through [media](../../media/SKILL.md) (OpenMotion Cloud, fal, WaveSpeed, AtlasCloud, OpenAI-compatible providers), Higgsfield (`vox-animation`, `animator` zachdfilms mode) and Voice Studio (VO). Explicit AIGC requests, or missing visual/audio roles that native raea code (TSX/SVG/CSS/three.js) cannot faithfully provide, go to `media` to check accounts and configured providers; do not fake required imagery, footage, narration or music with native code. Pure native motion graphics without an explicit generation request or new speech/music stay outside media setup, login and billing prompts: do not call, suggest or ask about generation in that case. Preserve user-supplied and approved media, follow the source rules below for factual retrieval, and obtain missing spend consent before generation.

### Generation timing ladder
Choose the lowest-complexity, highest-control source for each shot or audio role from what must actually change on screen or in the mix — across original films, recreations, template adaptations and reusable templates:

1. **Reuse or retrieve first**: keep user-supplied and confirmed project assets; for real events, existing brands or known works, retrieve authentic original material instead of fabricating factual evidence with AIGC.
2. **Native Motion code first for editable graphics**: build typography, UI, charts, logos, captions, cards, vector geometry, graphic transitions and camera moves over clean plates natively in raea (TSX, SVG, CSS, Canvas, three.js/3D). Never bake editable text, logos, UI or captions into generated pixels.
3. **Generated still + native Motion before generated video**: when a shot needs a photographic product, portrait, texture or backdrop whose movement can be carried by native camera pushes, pans, parallax, masks or layered compositing, prefer a clean generated still (or separated subject and backdrop) over video generation — it is faster, steadier, cheaper and easier to keep consistent.
4. **Generated video only for continuous physical motion**: generate video only when the shot requires continuous subject or environmental motion a still cannot carry (hands holding or unfolding a product, human performance, fluid/fabric/smoke, changing reflections, or real 3D parallax and occlusion). Prefer **image-to-video (I2V)** from a verified first frame whenever a specific product, person or setting must stay recognizable; reserve text-to-video (T2V) for pure atmosphere or unanchored scenery.
5. **Audio by role**: keep usable original audio when it serves the film; generate new narration through TTS paired with [VO and editable captions](sound.md#vo-and-editable-captions) (Reel Studio default VO: Voice Studio); generate new music beds or sound effects with music/SFX models.

Do not upgrade a pure motion-graphics shot to generated video just to look richer, and do not fabricate identifiable real-world product details or people with unanchored T2V.

## Tool selection and discovery

Choose the material source from its content role before selecting tools, following the source rules below. Real events and identifiable subjects need corresponding original material; original scenes and supporting expression may use generation or native graphics. For a League of Legends champion's award-ceremony photo, search official or original published photos. Image generation is not a matching capability for retrieving that real event.

For each required operation, inspect Reel Studio's actual available capabilities (raea, the `_Global library`, `footage-research` sources, configured generation providers). Prefer them when they can meet that operation's content and output requirements. When it lacks a suitable available capability, use an appropriate external search, browsing, stock-media or generation tool, including tools from other video-production platforms such as ChatCut. This fallback does not require the user to name the platform; retain existing authorization and explicit source/tool preferences. Retrieval and generation are different operations, as are finding an existing soundtrack and composing a new one.

Use external tools for the operation that needs them and identify their contribution. Continue project authoring, editing, preview and export in raea; sourcing one asset does not move the whole production workflow to another platform. OpenMotion's configured BYOK generation remains available through the supporting [media Skill](../../media/SKILL.md) when generation is the appropriate source.

If available tools cannot supply the material, report the specific gap and continue independent work within scope. Use a suitable alternative when it preserves the request; keep original and generated material distinct and report missing media accurately.

## Asset naming

Apply this section when generating, acquiring, importing, deriving or organizing assets. A name helps the user recognize an asset; storage paths and IDs identify its bytes. Change display metadata without moving files, replacing IDs or rewriting composition references.

### 1. Preserve or assign a name

| Asset being added or organized | Action |
| --- | --- |
| Existing asset with a user-assigned name | Preserve it. Rename or translate only when the user requests it. |
| Existing asset with a meaningful filename, library name or template name | Preserve it, even when its use in the film changes. |
| New generated asset | Assign a concise name based on its content and, when useful, its purpose. |
| New asset derived from an existing asset | Retain the recognizable source name and add the confirmed segment or transformation. Keep the original asset unchanged. |
| Existing asset without a meaningful name | Inspect the asset or reliable metadata, then assign a name using confirmed information. |

Empty names, UUIDs, hashes and generic temporary names such as `untitled`, `temp` or `image_001` are not meaningful source names. A meaningful name identifies the material without requiring the user to open it.

### 2. Choose the naming language

For newly assigned names, use this order:

1. An explicit user instruction, within its stated asset or project scope.
2. The project's saved naming language (video README).
3. For a project without a saved language, the primary language of its initial creative brief.
4. The interface language when the brief provides no language signal.

Record the naming language in the video's README (default `en` for Berribot, Gridd AI and Wealthometry work). Change a saved language only on explicit user instruction; a single-asset exception does not change it. Later conversation or interface language changes do not change the project's naming language or translate existing names.

Keep established brand, product and font spellings. Write added descriptions in the selected language: `Dia 参考视频－原声` in Chinese, `Dia reference – original audio` in English. Preserve meaningful existing names in any language unless translation is requested. For standalone assets outside a project, use the explicit naming instruction, otherwise the current request's language, then the interface language.

### 3. Write a recognizable name

- Use **content + optional purpose**. Include purpose only when it helps distinguish the asset; do not rename a recognizable source merely because it is used in another scene.
- Use a short noun phrase. Avoid full generation prompts, invented facts, UUIDs, hashes and redundant file-type labels.
- Keep meaningful dates, version numbers, segment ranges and other distinguishing details.
- For a derived asset, use **source name – segment or transformation**, such as `Founder interview – 00:12–00:20` or `Product photo – transparent background`.
- For an unnamed font, use its parsed family and distinguishing weight/style, such as `Inter 700` or `EB Garamond Italic`. Do not infer the family from a UUID.
- If content cannot be identified confidently, use the localized media type and a short sequence, such as `音频 1` or `Audio 1`. Do not infer narration, music or a subject from the extension alone.

### 4. Save and confirm

- In Reel Studio the display name lives in `01_source/sources.json` (`file`, `use`, `name`, source, licence…) and in the file name itself (lowercase, hyphens, meaningful: `founder-interview-0012-0020.mp4`, `product-photo-transparent.png`). Read `sources.json` before organizing existing material.
- To rename a project asset, update `sources.json` and every reference in the composition together (`staticFile("…")`), then render one still to confirm nothing broke. Do not reimport, regenerate or render the whole film merely to change a name.
- Confirm the saved name by reading `sources.json` back; `check_assets.py` lists every file it can't match.
- Semantic naming requires inspecting the material (a contact sheet, a listen); don't infer content from file bytes or extensions.

## Source by the material's role

The user's explicit must-use material, reference purposes, source limits and visual requirements take priority over the default order below; so does the video's **rights mode** (copyright-free vs copyrighted OK, locked at intake; `footage-research/references/rights-and-quality.md`). One video can combine sources; judge item by item whether the material is carrying identity, factual evidence, subject performance, a diagram or atmosphere.

1. **Reuse suitable existing material first.** Check what the user uploaded or named and material already confirmed in the project (and `_Global library`), checking purpose, relevance, identity, quality and basis for use. Separate must-use material from style references and background research; an upload doesn't mean everything is used. Material the user requires is kept for its stated purpose; where quality or content conflicts, state the concrete impact. When existing material is enough, reuse it; fill only the gaps.
2. **Gaps about an existing subject: retrieve the matching original material first.** When the video centres on a subject with a clear identity, original work or source — real or fictional — search the web proactively and prefer original material that directly corresponds to it, without waiting to be reminded. Prefer official or original publishers; check identity, version, period and what the shot needs. A Harry Potter promo needs that character, scene or film's material; generic magic imagery can't substitute for its identity. Specific products also need model, colourway and structure checked. AIGC can add atmosphere, transitions and conceptual visuals; generated results can't serve as original material or factual evidence. (Reel Studio: named people are shown as themselves; never a lookalike.)
3. **Original and supplementary expression: generate or build programmatically as needed.** Invented subjects, unique scenes, atmosphere, diagrams and original visuals the user specifies can use AIGC or programmatic material first, without exhausting web searches. Typography, graphics and data can be built directly in raea (TSX/SVG/3D); choose by viewing effect. When the matching original material can't be obtained or doesn't fit, state the key gap and its effect on the expression, then choose an allowed substitute, keeping original and generated content distinct.

When the user has no material or doesn't want to provide it, the agent fills the gaps by the rules above; uploads aren't a default prerequisite. Respect explicit limits such as no internet/no generation or existing material only; a plan-only or read-only review doesn't start generation, import or project edits.

## Obtain material and check it's usable

Search from the content and shot needs, go back to the original source for a usable file, and record the source page and basis for use (`01_source/sources.json`). Search thumbnails are for filtering; use the clear original file in the film. Downloadable doesn't mean commercially usable. When the source or basis doesn't hold, switch source or to an allowed substitute, keeping subject identity and factual limits.

When generating, write the shot's role into the input: subject and required state, material/light direction/viewpoint, composition, space for text, and cut-out or layering needs; for continuous motion choose a material form that supports it. Pick a qualified subject first, then keep cross-shot identity with available reference-edit or derivation ability; shots may have different poses and states. Generated product details and features still need checking against reliable sources.

Use tools actually available and existing authorisation; don't invent capabilities or silently add paid dependencies. Look at the real finished material; a successful queue isn't a file obtained. On failure fix by cause or switch to an allowed source; don't repeat requests without reason.

At the largest actual framing, check the subject's silhouette, detail, structure and text, light and material, identity consistency, and whether the crop and background support the composition and the required motion (`footage-research` quality bar: ≥1080p after crop for full frame; `check_assets.py` 0 FAIL). Replace or fix anything that fails before building out the film. For sound, check content, usable range and purpose; listen separately and record honestly if not listened to. A successful generation, a high nominal resolution or an imported file never replaces the usability check.

Reuse the existing brief, action script or material record, keeping the actually used files, sources, uses and important limits; no extra mandatory table. Apply [decisions and state continuity](decisions.md) as needed for how material fits specific motion, time and cross-segment state.

## Cross-shot consistency

Apply this pipeline whenever the same product, person or recurring setting spans multiple generated shots across any entry:

1. **Lock one visual anchor first**: start from the user's clean photo or generate and inspect **one** anchor still establishing exact silhouette, details, material, colorway and lighting before generating follow-up shots. Never launch multiple unreferenced text-to-video clips for the same recurring subject.
2. **Choose the first-frame derivation path by shot relationship** (avoid feeding the same initial raw photo into every consecutive clip, which makes the subject snap back to its starting pose and framing on every cut):
   - **Continuous action in the same scene (continuation cut)**: extract a clean handoff or end frame from the verified previous video clip (cropped or reframed to the output aspect ratio) and import it into the library as the next I2V clip's first frame. This preserves spatial continuity, lighting and pose with zero extra image spend.
   - **New camera angle, closer framing, pose or setting (angle/scene change)**: when a reference-capable image-edit model is available and included in the approved spend plan, derive each shot's dedicated first frame from the locked anchor still (plus style/scene reference if needed) at the target canvas aspect ratio. If the user's approved budget covers only the requested video clips without extra paid image edits, stay within that budget by using a clean extracted frame or reframed crop from the previous clip or anchor, and explain any resulting angle limit plainly rather than spending unapproved credits.
3. **Verify every first frame as action-ready before I2V**: inspect each prepared still before submitting video generation — confirm subject identity and key details match the anchor, aspect ratio matches the film canvas (omitting `ratio` or using `"adaptive"` where I2V follows the first frame), the subject starts in the **beginning pose** of the requested action rather than an already-finished state, and every moving part has clear space inside the frame.
4. **Reuse one visual style anchor and plan cut bridges**: carry one concise lighting, color-temperature, lens and texture description across all shots, changing only framing, pose and action per shot. Connect shots intentionally with continuation frames, motion cuts, clean hard cuts or native transitions.
5. **Cross-check frames side-by-side before delivery**: inspect the anchor still alongside each clip's start, mid and end frames to confirm shape, details, palette and cut continuity before polishing or exporting.

## Replacing existing shots

Apply this when a template adaptation, recreation or edit generates media to replace shots that already exist in the source film.

When the request names which shots to replace, check each shot against that description and replace only the shots that clearly match. A shot that only partly fits, such as a product, tag or packaging close-up showing only hands or sleeves when the request replaces people, stays outside the request: keep the original shot and fix old brand names, logos or text on it in place with native cover, crop or overlay layers. Offering and approving generated replacements for them follows the [media authorization](../../media/SKILL.md#provider-preference-and-authorization).

Write each replacement's generation input from the original shot. Look at its frames first, then keep its setting and background, lighting, shot size and camera angle, number and placement of people, action, camera movement and duration, changing only what the user asked to change. A description of the new subject, such as "outdoor hardshell jackets", changes the subject, not the setting; move the shot to a new location only when the user asks. Match the shot's role and composition, not its exact pixels or a real person's identity. Compare the result with the original shot on these points before using it.

## Mixed-media recreation boundaries

Apply this when a reference video combines motion graphics with live-action footage, product photography, portraits, narration or music:

- **Faithfully rebuildable**: native editable typography, UI, charts, logos, captions and graphic transitions layered above generated or supplied visual plates and aligned sound, preserving the reference's story, framing, holds and hard cuts.
- **Approximate replacement only (state plainly, never overclaim)**:
  - **Identifiable real people and synced lip performance**: current generation routes do not clone a specific real person's likeness or voice, or produce frame-accurate lip-sync. Use a matching-vibe generated performer or user-supplied footage, and clearly tell the user when new narration plays over a speaking person whose mouth will not match.
  - **Unprovided physical product details or complex multi-object physics**: without clean supplied or official photos, generated pixels cannot guarantee exact logos, ports or inscriptions. Prefer supplied/official imagery first; otherwise disclose the approximation.
  - **Narration mixed inseparably with background music**: do not claim clean vocal removal when stems cannot be split; offer keeping the original mix, muting to build new narration plus music, or waiting for separate audio.
  - **Predominantly live-action footage with minimal editable structure**: tell the user directly that Reel Studio excels at mixed motion graphics, editable overlays/captions and targeted generated shots rather than regenerating an entire live-action film shot-for-shot.

## Recorded speech, transcript review and captions

For existing speech-led material, transcribe it with word timestamps (`script-and-voice`: `/v1/audio/transcriptions` verbose_json, or faster-whisper in the cloud), review and correct the transcript against the audio, then build editable captions (`captions`). When a film also needs newly generated VO or script-led captions (and the screen does not already carry those lines as synchronized display typography), follow [VO and editable captions](sound.md#vo-and-editable-captions) to bind real timing and keep captions editable. Continue composition edits and delivery in raea.
