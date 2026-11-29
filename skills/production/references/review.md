# Motion review: verify against intent, not by counting effects

(Ported from OpenMotion `openmotion-production/references/review.md`, translated from Chinese. In Reel Studio this is the creative half of review; `qa-delivery` and `claude/reel-qa-checklist.md` hold the house checks and both run before any draft is shown.)

## Evidence and scope

First confirm the current version, viewing spec, the actual video/preview and known placeholder material. Watch the affected clips at normal speed; slow down and sample frames when needed to locate things. Frame sequences can check state, composition and joins but can't on their own prove natural rhythm, sound sync or smooth playback.

Whole-film delivery needs a full playback of the current version; local edits first check the edited range and neighbouring joins, without repeatedly re-checking unrelated parts. When you lack the ability to watch (in the cloud: you see frames, not real-time playback), state clearly that only technical or frame checks were done; don't claim a motion review.

## Core judgements

| Dimension | What to observe | Typical problem | Not a failure on its own |
| --- | --- | --- | --- |
| Expression and fact | whether motion/editing/stillness supports the information or feeling; product behaviour accurate | gorgeous animation but the selling point doesn't land; invented operations | no feature demo, no causal motion |
| Visual appeal | whether material texture, colour areas/light-dark, letter weight and composition create the impact and memorability the brief needs | concept product looks like placeholder art; bright colour but confused hierarchy; complex wireframes stealing from the subject | 2D, few colours, dark or minimal in itself |
| Motion organisation | whether there's designed development, contrast, performance or accent over time | only uniform entrances, then waiting for the next page | long shots, a quiet frame, text-led |
| Attention and composition | whether the key change can be found and followed; whether comparisons are clear | several things competing, subject lost, reading interrupted by motion | two equally important objects, a locked camera |
| Rhythm and legibility | whether information density, motion, sound and pauses fit each other | meaningless waiting, the whole film on one beat, results unreadable | slow, sequential, not on the music's beat |
| Segment relations | whether the chosen continuity or break works; any unintended jumps at joins | the same object suddenly repositioned, conflicting directions, hard-to-follow turns | hard cuts, fades, not seamless |
| Motion performance | whether path, acceleration, contact and deformation fit this film's motion logic | unintended mechanical constant speed, floating, cheap bounce, jitter | constant speed, elasticity or exaggeration in themselves |
| Sound–picture | with sound, whether it helps rhythm, understanding or emotion | SFX out of place, music masking speech, picture misleading the VO | silence, not every motion having an SFX |
| Technical and delivery | material, crops, fonts, frame edges, audio and export correct | black frames, missing images, font substitution, preview/export mismatch | a technical pass doesn't mean the creative dimensions pass |

Judge visual appeal and motion organisation separately: a beautiful frame doesn't prove dynamism; a moving subject doesn't prove it looks good. If the main motion comes only from auxiliary marks, check whether the main content, space or performance still provides enough viewing value; worthwhile character performance and fixed compositions can stay. Record user viewing feedback separately from frame-sequence critique; the latter can't override feedback about the real time experience.

Use "works / needs change / unverified", with evidence. Without a real scoring baseline, give no fake overall score or automatic pass threshold.

Compare against the motion intensity and reference the user asked for first: when the user wants strong motion, don't pass a film that lacks choreography with "stillness can be intentional"; when they want quiet, don't impose effects for "not enough motion". In both cases name the viewing benefit the actual time organisation brings.

When the brief stresses cool, vivid memorability, name the most watchable visual event in the actual footage and how it differs from ordinary content display. Then check whether the other segments set up, develop or create effective contrast, or whether only this one is good and the rest wait for page turns. If the middle and later parts rely on subject performance as the draw, the prototype should cover that performance and its landing; if they carry reading or the close, check their contrasting role in the film. Don't assume the rest works because the opening passed, and don't force a new climax into every segment. If the memorable thing can only be summed up as "smooth, lots of particles, has 3D", go back to material and idea; not every segment needs equal intensity, and don't score by number of visual events.

## Typography complaints

For a font or typesetting complaint, follow [Typography](typography.md#diagnose-a-typography-complaint): resource → hierarchy/reading → content fit. Check the affected frame and its actual reading window. Name the observed impact and compare the relevant correction in the existing issue record.

## Diagnosing a "PowerPoint feel"

When you see a page-by-page display feel, locate it at the most likely level; you needn't walk all of them each time:

1. **Expression:** is it just a static list of selling points? Can actual operation, relationship change, text rhythm, editing or visual performance carry the important information? Change the expressive unit first.
2. **Structure:** does it repeat a cycle of full layout, uniform entrance, hold, clear? Check whether the repetition comes from content or from the convenience of scene components.
3. **Attention and connection:** does every cut make the viewer search for the subject again? Is continuity missing where it should continue, or should it actually break clearly?
4. **Time:** is motion too long, reading too short, or do shot lengths and energy lack contrast? Don't speed everything up uniformly.
5. **Detail:** once the structure works, change paths, easing, delays, blur, sound or secondary motion.

Distinguish **performing motion** from **developing expression**: a push into a screenshot can reveal a key area, but if it adds no readable new detail or relationship change and builds no rhythm or emotion, the camera move alone doesn't make the motion narrative work. Fewer cards, continuing objects or fewer cuts aren't independent quality metrics either.

For product selling points, check whether the evidence the motion actually shows supports the copy; "changed a parameter" and "the result changed because of it" are different information. Without real operation footage, an accurate, labelled concept demo can be used; never disguise it as a screen recording. For brand or type films, check how perception, expectation and stress develop, without forcing a feature demo.

"Would keeping only the key still frames lose expression?" is a helper question. Even when no information is lost, rhythm, emotion and visual musicality may be the work's main value; don't use it to reject type or brand films.

## Symptom to fix

| Visible symptom | Distinguishing check | Fixes to try |
| --- | --- | --- |
| Every shot looks like the same page with new copy | check whether layout, main motion and time structure all repeat | re-choose shot size, expressive unit or edit by content; keep deliberate series repetition |
| Lots of animation but hard to understand | at normal speed, name the object and information the viewer should watch | reduce competing motions, keep stable anchors, or make parallel comparison clearer |
| "It's slow" | time separately: movement, reading, waiting with no information | cut ineffective waiting or movement, keep understanding time; don't speed up the whole film |
| The subject unfolds but you only feel the group scaling/rotating | check screen size, occlusion and camera speed during the key local change | leave a recognisable window, then adjust the camera or local relay; don't just increase stagger delay |
| Text already read gets cut off by unrelated parts | check whether the text path and foreground exit compete for the same area | clear the path before the next line, or reorder the text motion; keep the established reveal, don't simply raise the text layer |
| Transitions jump | check the actual state either side of the join and the chosen hand-off | for continuous objects align geometry; for match on action check speed; for a deliberate jump cut check the expression is clear |
| Looks like a cheap template | check for unjustified bounces, floats, uniform slide-ins | rewrite the motion logic per object and brand; not just swapping presets |
| Busy but no product evidence | separate concept animation from real features | add a real demo or narrow the copy's claim; don't hide a factual gap with effects |

## Sound–picture re-check

Keep the confirmed sound roles and check per [sound execution](sound.md): does sound build segment relations, support important changes and leave room for understanding — or lay one music layer from start to end and give every motion the same cue? Repetition and continuity aren't problems in themselves; judge whether they fit this film. When comparing, watch for loudness differences; choose sound on, muted or stems by the question.

With music/SFX, check the anchors with roles in the script: do the track's real events, final film time and the visual event's perceptual emphasis correspond; judge deliberate off-beats by intent. Watch and listen to the whole phrase around a key point, not one frame that happens to coincide.

If there are no anchors and key turns ignore the music, first decide whether the music is deliberately continuous atmosphere or rhythm design was missed. When the user explicitly asks for cuts on the beat, show concrete evidence of correspondence (Reel Studio: `earshot timeline` cut sync); the same track, a known BPM or normal playback don't substitute. Don't sacrifice reading the copy or fake musical accents to improve beat-matching, and don't quantise every motion start to the same beat.

### Check that picture and sound cross a cut together

Play the effective states either side of key cuts in the current film at normal speed. Can viewers keep following the original subject, or immediately understand the new focus? In a film with sound, also listen to whether beat, phrase, voice or ambience continue or deliberately break as scripted. If the old focus vanishes, the new focus is slow to establish and the sound leaves at the same time, locate that gap. When the problem is hard to separate, watch the picture muted first, or listen to the score alone for restarts, truncated tails and gaps, then return to the film with sound. Record neighbouring frames, audio timing and real watch/listen evidence separately. If listening isn't possible, mark the listening experience unverified.

## Checks against scripts converging on sameness

Compare within this film, and against the user's existing series or references if available:

- Without the product name, is the motion the same flow that could be applied to any product? If so, does that match the user's need for a series template (a locked Reel Studio style is one)?
- Are shot count, order, durations and the motion's arc decided by content? Which were just copied from an example?
- Was a click invented to fill `trigger`, a carry-over object forced in to fill `handoff`, a climax made up to fill an energy curve? Delete meaningless fields and motions.
- Have different kinds of task all been forced into "chaos — gather — open the UI"? That structure isn't this skill's default narrative.
- If brand language is deliberately unified, are different motion roles still arranged by content? Consistency itself isn't failure.
- If an originally effective motion was changed just to be "different from the last one", revert changes with no benefit.

There's no required number of changes, motion coverage, number of transition types or shot-length distribution.

## Issue record and repair loop

Record only actionable problems; each with this information, free format:

```text
Position / version:
Observation: what actually happens in picture or sound.
Impact: why it harms this expression, viewing or delivery.
Candidate causes: separate from the observation; the minimal distinguishing check if needed.
Change: which object, event, shot or time relation exactly.
Verification: which range to re-watch, what to observe; status pass / still a problem / unverified.
```

Priority: facts and key understanding problems, delivery blockers like unplayable files; then major choreography and rhythm problems; finally non-essential polish. A fix may involve both code and script; don't assume adding to the prompt solves it.

Each round, handle the few highest-impact problems first, verify, then decide whether to continue. When the same problem recurs with no new evidence, don't keep changing parameters; go back to assumptions or tool limits and state the specific gap. Stop when the requirement is met and the necessary checks pass.

## Reference comparison for strong-motion goals

Check against the [motion craft](../../director/references/motion-craft.md) reference: development of the content itself, the time shape of key motions, attention hand-offs, segment contrast and visual finish. A reference having cards/hard cuts isn't automatically inferior; this film having no cards/using seamless joins isn't automatically acceptable. Judge by task and spec, record improvements and regressions, and don't infer a reproducible process from an author's "generated in one go" claim.

Check cross-shot problems with a window containing the effective states before and after. Clearing early against a covering intent is a locatable deviation; a deliberate empty beat is judged by expression. Quality claims must separate actual frame observation, normal-speed motion viewing, audio timing checks and listening; leave unavailable perception explicitly blank.
