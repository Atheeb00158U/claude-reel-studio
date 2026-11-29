# Action script: decision record, expanded only as needed

(Ported from OpenMotion `openmotion-director`, translated from Chinese. Engine: raea — see [raea engine mapping](../../production/references/raea-engine.md).)

## How to read this

- Ordinary creative work: read "Minimum record" and "Time conventions".
- Complex motion or hand-offs: pick the matching "Expansion modules".
- Need a format to rewrite directly: use the "Copyable worksheet" and delete what's irrelevant.
- To understand the level of detail: see the two filled examples at the end; more ways to express things are in [examples](examples.md).

## Limits of the template

The script reduces ambiguity in execution; it doesn't replace the director's judgement. What's required is that it answers the relevant decisions, not that fixed fields are filled. A simple shot can be a few sentences; a complex segment can use a time table, an object-state table or YAML. Don't output a set of empty tables, and don't record every frame.

Decide the content and the way of expressing it first, then choose fields. Don't invent clicks, cursors, flying objects or seamless transitions just because there are "trigger" or "carry-over object" fields. Multi-shot, single-shot, locked-off camera and non-linear narratives are all compatible.

## Minimum record: each segment with its own job answers these

| Decision | What to make clear | Acceptable shorthand |
| --- | --- | --- |
| Intent and basis | What the viewer should understand, feel or notice; for facts, what they rest on | "Feel quiet and precise; make no performance claim" |
| Visible/audible expression | What actually happens; how the change develops understanding, expectation or feeling, not just elements entering | "A light sweeps across the shell, revealing the seam; camera holds" |
| Time organisation | Rough duration or event anchors; what comes before, overlaps, pauses; what must be read clearly | "Model name appears only after the seam is revealed, holds until read" |
| Context | How it carries on from or cuts away from neighbouring segments; omit for a single segment | "Shape echo, then a hard cut; don't fake one continuous space" |
| Verification | Which part to watch and what to observe to know the design works | "At normal speed the material change is visible; text isn't covered by the sweep" |

Check the logic of a key expression with "first the viewer sees/expects X → what actually happens → so they understand/feel Y"; this is not a required three-part time structure. For a product feature, say whether the motion shows actual behaviour or a concept. Don't turn this into a fixed chaos→order, click→result or before/after routine.

Add object identity, exact coordinates and easing only where there's a relevant ambiguity. Record whole-film rules once; shots record exceptions only.

For strong-motion key events, write enough to tell two different viewing results apart: what is visible at first, which relationship of the subject changes, the moment the change is clearest, and how it finally settles or exits. When "flips open", "unfolds one by one" or "camera pulls back" is still ambiguous, add the pivot axis and exit direction, the split between real occlusion and independent cropping, or the order of subject motion vs camera change. Expand only decisions that affect implementation and feel; don't force every motion into the same phase or parameter table.

## Whole-film record

When visual language is selected or changed, record the subject-specific materials and the consequential text roles, faces/weights and mixed-language treatment in the existing creative record. Reuse confirmed brand/template/style decisions (in Reel Studio: the locked style); scenes record exceptions only.

Record, as short prose or a table, whatever applies:

- Brief: audience, information priority, duration/aspect ratio, brand, sound, fact and material constraints.
- Creative through-line: why this kind of motion, and how it relates to the material.
- Time structure: each segment's purpose, expected range or event, information density and energy change. It may be constant, abrupt, cyclic or progressive; a climax curve is not required.
- Motion language: the character of the motion and why; how primary attention is allocated; what stays stable. Parameter ranges can be set after the prototype.
- Material and risk: real UI, conceptual illustration, placeholders, technical capabilities still to verify.

Segments in the overview need not be equal length; "open–pain–feature–result–CTA" is only one possible structure, not a default header.

## Time conventions

1. Say whether a record uses whole-film time or segment-local time. When mixing, write the offset. Event anchors are fine too, e.g. `when the VO says "found"`.
2. In planning use ranges, relative relations or anchors; bind to actual material, timeline and frame rate during implementation. Don't hide undecided choices behind fake millisecond precision.
3. Separate motion time, reading time and deliberate stillness; text finishing its entrance doesn't mean it has been read. Verify against language, word count, type size, screen size and viewing conditions rather than a fixed reading formula.
4. Use `with / after / before / overlap / at` or plain language for key relations. Sequence and overlap can both work; when the viewer must see cause and effect, don't over-overlap for "smoothness".
5. When several motions happen together, say how attention is allocated. A parallel comparison may need two equally important objects; don't mechanically force a single subject.
6. When using musical beats, map the original beat index to frames (no accumulated rounding error). Not every motion needs to hit a beat; content and understanding can come first.

## Expansion modules: pick only what you need

### A. Objects, states and space

For aggregation, disassembly, morphs, product operations, diagrams or cross-shot tracking.

| Object ID | Information role / source | Key states | Space or layer | What must be preserved |
| --- | --- | --- | --- | --- |
| custom | subject, comparison, background… | initial / middle / end as needed | local or frame coordinates, occlusion | identity, content, proportion… |

Before layout is fixed, use normalised coordinates or relative relations; add exact values after layout. For morphs, write corresponding points, the container/content split, masks and parts that must not deform. Say what may be exaggerated and what must stay accurate; brand-mark deformation follows this job's creative licence, and real product text and data must not be changed into a wrong meaning.

### B. Motion events

For multiple motions working together, repeated rhythm or precise product demos. The number of rows follows the motion.

| Range / trigger | Object and change | Path or manner of change | Relation to other motions | Eye / sound | Observation |
| --- | --- | --- | --- | --- | --- |
| custom | from what to what | only when necessary | before, overlap, sync… | attract, hold or move attention | visible success condition |

Add phases (start, acceleration, contact, rebound, settle) as needed; not every motion needs a full physical performance. Sound supports cause or emotion; it isn't required on every move.

### C. Camera and composition

For push/pull, pan, change of shot size, parallax, 3D or reframing.

- What the camera and the objects each do, and what the move reveals.
- Start and end shot size, focus, where the eye lands; add path and perspective when needed.
- What stays stable for reading, what deliberately leaves frame or is occluded.
- A locked-off camera needs no invented move; for a strong before/after, holding the composition may work better.

### D. Shot hand-offs

Reuse the "context" record; at important joins add only the one or two sentences not yet clear: where the previous segment's last focus is, what the next segment establishes first, whether they continue, contrast or deliberately cut, and how the viewer keeps up. Important joins include places where the viewing focus changes markedly, object identity is easy to confuse, or a problem has already appeared. Record repeated relations once for the whole film and expand exceptions; don't create a mandatory table. Keep real and conceptual material clearly identified; never use seamless effects to fake a continuous real operation.

For cuts that affect understanding or rhythm, write in the same record the last effective state of the outgoing shot, the first followable state of the incoming shot, and which sound layer crosses the cut or why it stops here. Example: the score stays in place, the background changes first, then the left number updates, the music continues the same phrase. A silent piece needs only the picture hand-off.

Write the content relationship first, then choose the mechanism. These are options, not an exhaustive list:

| Mechanism | What to record | What not to impose |
| --- | --- | --- |
| Same object continues / container expands | object identity, join bounds, content and mask, layering, whether it's the same instance | seamless whole film, always cutting in motion |
| Match on action | cut point, visible direction, speed/phase relation, where attention lands | all shots on the same axis and direction |
| Composition or shape match | which visual relations echo, which content is replaced | invented physical continuity |
| Hard cut / jump cut | reason for the turn, cut point, focus before and after, whether understanding is interrupted | carry-over objects, displacement or tweens |
| Fade / dissolve | the time or emotional relation expressed, overlap region, legibility of text and subject | a mechanical ban on fades |
| Sound bridge | audio source, crossing range, picture cut point, check for information conflict | a visual transition at the same time |
| Single shot developing | how internal state advances, where focus is re-established | splitting into shots for the template's sake |

If you choose same-object continuity, record geometry and appearance either side of the join; if you choose a match on action, also record speed. Don't apply continuity numbers to a deliberate jump cut.

If you choose a mask, wipe or expanding object that "covers the previous scene", check what the uncovered area actually shows: did the old scene end too early, or does the new scene's bottom layer cover the old one first? When the old content leaves is decided by the hand-off intent, not by a component's default end. Hard cuts, fade-out/fade-in and deliberate empty beats are exempt; a hard cut may land directly on a clear next composition.

### E. Text, data and sound

- Text: exact copy, semantic stress, split units, final reading state; text itself may be the main motion.
- Data: values and source, comparison baseline, axes/units, whether a morph misleads; a dynamic reveal must not change what the proportions mean.
- Sound: use a real usable track, a temporary rhythm, or silence; judge separately whether VO and captions are needed, and don't stack duplicate captions on big type already performed in sync. When captions are on, bind them to real timing and the preset style per [VO and editable captions](../../production/references/sound.md#vo-and-editable-captions) (Reel Studio: the `captions` department); re-verify timing after the final track changes.
- Don't impose VO, captions, music or SFX to fill the table when the user didn't ask for them.

When sound must take part in the narrative or be redesigned, first decide segment relations, motion feedback, hierarchy and space per [sound narrative](sound-narrative.md), then fill the time anchors below. An alignment table doesn't replace a sound plan.

#### Sound–picture anchors: when sound has a job

Apply the [shared sound execution and real time anchors](../../production/references/sound.md#sound-picture-anchors) and record the chosen relations in this script; don't copy a second set of anchor rules.

### F. Implementation hand-off

Record the engine (raea), project version, aspect/frame rate, material locations, locatable object names, local↔global time conversion. Describe only the APIs actually used.

When several motions and the audio must change duration together, reuse shared time data (in Reel Studio: `src/data/words.json`, `beats.json`, `word("…")` cues) to avoid repeating time constants; simple events need no extra file.

Complex joins may use a local object map or a shared container; don't prescribe code architecture first. When the technology doesn't support the plan, compare the least-damaging alternative expression; state any important difference.

## Copyable worksheet

A starting point for editing, not a strict schema. Delete irrelevant items; prose is fine.

```yaml
segment: custom name
intent: what the viewer understands or feels
evidence: basis for any fact; mark conceptual expression as such
time: whole-film range / local duration / event anchor, with the time base stated
expression: the actual change and the understanding/feeling it brings; not just how things enter
timing: key order, overlap, pauses and reading time
context: relation to what comes before and after; omit if there are no neighbours
observe: what to check in real playback

# add the modules below only when relevant; keep no empty fields
objects: object identity, key states, space and invariants
events: key motion events, not frame by frame
camera: change of camera/shot size and its purpose
handoff: states and timing the chosen join mechanism needs
text_audio: exact copy, sound events and timing, the matching visual event and phase; reason for any deliberate off-beat
implementation: material and tool constraints, parameters still to decide
```

## Example 1: product behaviour, with motion-event and hand-off modules

Intent: help the viewer understand a grouping relation; this is a concept animation, the real feature is proven later in the real product UI.
Time: local 0–6 s, a first draft to verify.
Objects: `files` keep their identity; `groups` are grouping containers; `selected_group` persists afterwards.

| Local time | Visible change | Relation and observation |
| --- | --- | --- |
| 0–0.7 s | the grouping basis appears; scattered files start to group | establish the basis first; must not look like random snapping |
| 0.5–2.6 s | groups of files move in batches to their containers | paths and start times may differ; not all at once nor all in sequence |
| 2.3–3.2 s | finished groups gather; the last group keeps settling | hierarchy follows completion; no extra unified bounce |
| 3.2–4.6 s | result settles; short copy explains the grouping basis | confirm readability in real playback; duration adjustable |
| 4.6–6 s | the selected folder expands, carrying into the next segment's real UI | continuous bounds, no ghosting of old and new containers |

Hand-off: continue the visual identity of `selected_group`. At the join, record its real bounds, colour, corner radius and mask; the inner UI appearing must not cover text that still needs reading. No whole-film motion direction is needed here.
Review: is the grouping understandable? Is there reading time for the result? Any jump at the join? These motions suit only this task; they're not a general event table.

## Example 2: contemplative brand film, without the object hand-off module

Intent: show the precision and quiet of a headphone shell; don't introduce unproven sound-quality claims.
Expression: locked-off close-up; a raking light moves slowly across real shell footage, revealing the seam; camera and model name stay stable. If there's only a flat photo, first check whether the light change can be done believably; don't fake 3D structure.
Time: set the model name's appearance from the moment the seam is clearly visible; hold long enough to read afterwards. Sound may be absent, per the brief.
Join: after the material detail, hard cut to the whole silhouette, the change of scale gives release; no flying objects or container expansions.
Observe: does stillness make the material detail the centre of attention? Is the light change natural? After the hard cut, is it recognisably the same product?

This is a complete action script; it isn't inadequate for lacking a time table, a causal click or a speed match.
