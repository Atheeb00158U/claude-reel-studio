# Turning the director's judgement into material, time and state

(Ported from OpenMotion `openmotion-production/references/decisions.md`, translated from Chinese.)

Use for tasks where material and motion must work together, with screenshots, recurrences across segments, multi-segment strong motion, or an existing "display feel"/state regression problem. Reuse the action script and review record; no new mandatory table. This page keeps judgement and implementation consistent; it doesn't prescribe a style, number of shots, speed or particular transition.

## Let material support the actual motion

Material source priority, acquisition and usability checks use the [shared material rules](materials.md) (Reel Studio: `footage-research`, with the video's rights mode); this page covers how material fits motion, time and state.

Choose material and implementation together around the key motion clips: first confirm which objects, states, viewpoints and occlusions the material can control, make the key change with real material, then extend the rest. Subject consistency means consistent design identity, not the same pose in every shot; derived states still need their identity and structure checked. Real structural motion needs matching layers/models, states or continuous video; when the material can't support it, change the expression and adjust the related choreography and duration.

Validate the representation at the chosen extreme viewpoint and largest scale first: for letterforms/parts that flip or unfold sideways, the front silhouette, cut-outs and thick edges must be continuous; stacked flat slices that look good from the front may not hold from the side. When spikes, interior faces or wrong cut-outs appear, check the silhouette fill, side boundaries and projection rather than only changing the easing. Prefer fixing the representation in the current medium; when necessary change to controllable material or expression; don't make real 3D a requirement for every task.

## A material's role decides how it occupies time

Before using material, be clear what it is doing now: factual evidence, a relationship diagram, the main performance, reading content or atmosphere. Material can change role, but the new role must work in the picture.

A screenshot proves a UI exists; a crop can reveal a point that wasn't visible; switching between two screenshots can show two states. To claim "being edited" or "the result changes with the operation", the picture also needs followable evidence of change. With only static screenshots, choose an accurate local rebuild (Reel Studio: `ui-motion-graphics` real-app kit), a clearly labelled conceptual diagram, real operation footage, or a narrower claim, according to actual tools and licence. Real evidence needn't occupy a whole feature chapter.

In the rough cut, look at what happens between a screenshot's focus being recognised and the next effective change. If it adds no readable information and doesn't build deliberate expectation, emotion or rhythm, shorten it, re-edit the context or change the material. Don't push in on a static image for seven seconds just because seven seconds were budgeted for that selling point. Seven seconds here is only a failure example, not a duration threshold; complex reading tasks may need longer.

"Don't show screenshots" isn't a goal in itself. If, without the screenshot, only a title, arbitrary dots or drifting decoration remain, the expression still isn't solved.

## Resolve conflicts between content, motion and duration before implementing

A detailed prompt can still cram in more reading, operations and transitions than the length allows. Separate claims the viewer must read clearly, content that appears briefly as evidence, and atmospheric detail that needn't be identified item by item; give claims and key visual events enough time first. Pushing in the next segment before the previous one has been read doesn't become readable just because each item is animated; showing several text blocks at once doesn't automatically save understanding time.

Check the actual competition in the current script: when text settles, whether the eye is still following the subject, when the result is legible. If the user gave a reading formula, check against it; for general work judge by language, type size and viewing conditions, and don't generalise an English reading formula into a threshold for every film. When hard requirements are incompatible, state the specific conflict and the minimal trade-off first; where you can decide, prefer cutting repeated explanation, compressing secondary lists or simplifying motion over speeding everything up. A BPM grid organises motion accents; it can't squeeze out necessary reading or replace real musical phrases.

## A recurrence shows the object's current version, not just the same name

When the same object reappears in an edit, comparison, summary or delivery, be explicit about which state it references. Record only attributes that affect understanding — content, relative layout, key values, selection, form, or this round's changed motion duration, order and sound–picture link; don't copy all the styling into a table.

In programmatic work, prefer that these semantic attributes come from one data/component/state definition, then place it in different shot sizes or layouts. Sketch:

```text
object.initial = initial content and layout
object.revised = initial with the shown edit applied
resultView.render(object.revised, framing)
```

In raea this can be a shared data object, a render function, component props, a nested `<Composition>`/`<Sequence>` or the same component instance; no single architecture is required. Different shots can change framing, overall scale and environment, but rewriting a thumbnail must not accidentally revert the edit. If an undo, version change or flashback is needed, give a reason the viewer understands.

Check the actual "edit has landed" frame and the "reappears later" frame; if needed align the object's local region, remove overall scaling and check the semantic state is kept. A seamless neighbouring join doesn't prove the state is still correct ten seconds later; identical source parameters don't replace the final frame.

Choose the check by the attribute changed. Layout and colour can use paired frames (`raea render --at`); time states like duration, rhythm and motion order need real motion clips or locatable event regression. Static thumbnails can be used for delivery display but don't on their own prove dynamic edits carried through. Several playback views of the same work should reference the same current content and time state, not share only type size/colour while writing a separate old animation. There's no need to repeat every motion in the film; pick the recurrence that fits the viewing purpose and keep enough output evidence to verify the key edit.

## The whole-film rough cut checks time allocation, not just the best segment

The rough cut can reuse raea with cheap materials and little detail for the whole film; key motions and joins use real time rather than static storyboards with only end states. The goal is to change structure cheaply, not to add a delivery ritual.

Focus on longer, repetitive or already-called-flat ranges: when has the main information been established; which later change keeps the viewing going; between the two, is there real reading, expectation, emotion or other work? If the main motion ended long ago and it's just waiting for the chapter's time to run out, adjust the relation of this segment and its neighbours. That doesn't mean speeding up the whole film or keeping every object moving forever.

Keep different organisations available for the same film: continuous object performance, montage editing, text rhythm, developing relations in a fixed composition, real operation, etc. Judge whether spatial, scale and time changes come from the content, rather than forcing an effect onto each segment.

## A failed review goes back to the specific implementation

Record only the few problems that most affect the goal now, and advance with the existing "observation → candidate causes → change → verification" record. If you wrote "state continuity" but it actually reverts, check the code that creates the recurring object and where its state comes from; if you wrote "avoid PowerPoint" but it's still a long screenshot, check the expressive role it was given and the rough cut's time allocation. Change the representation or choreography the cause points to, then look at the actual output.

Spend the repair budget on this job's core quality problems first. Fixing type size, overlaps, encoding and tool warnings is necessary technical work, but doesn't prove subject development, whole-film rhythm or sound–picture narrative passed. Don't rename an old problem "restraint", "reading" or "deliberate off-beat" to dodge evidence; those choices can be valid but need an actual viewing benefit consistent with the brief.

When comparing versions, keep effective changes; don't redo everything to look new. Keep what has real benefit; when the same error recurs with no new evidence, check logs, representation or tool capability first, rather than cycling blindly between easing values. The iteration limit follows the user's request or the task budget, not a fixed number of rounds for all work.

## Expanding a passed prototype into the whole film

Keep the passed version's actual files, its local/whole-film time mapping and key motion states; expand by reusing the working implementation, adding neighbouring context and needed kept items, not by regenerating a similar animation from the plan's description. When a passed motion is adjusted for a new overall need, a clear problem or the user changing their mind, state the change and re-check the affected range. Source/timing consistency prevents regressions but doesn't replace whole-film playback; music bridges, tails and the new mix are checked separately — a prototype that sounded right doesn't automatically cover added audio.

## Sound and picture share key events

When exact sync is needed, have the related motion and SFX reference the same event time or be generated from the same event table (Reel Studio: `src/data/words.json`, `beats.json`, `glitch.json`, read by both the composition and the offline mixer), so two independent time numbers don't drift through revisions. Events should point at the visual perceptual emphasis; the audio file's own attack offset is checked separately (`sfx/normalized` files have their transient at t=0). Music, anticipation sounds and tails across segments needn't lock to motion starts; not every change must hit the beat.

A deliberate offset needs real watching and listening to judge; don't explain any delay in the composition code as design. When listening isn't possible, do the timing and technical verification you can and leave the listening experience as unknown.

## Basis and limits

The whole-film rough cut checks time, rhythm and composition early, after [School of Motion's production process](https://schoolofmotion.com/blog/guide-completing-motion-design-project). Organising related motions on a timeline uses the current engine's existing capabilities (raea: `Sequence`, `Series`, `interpolate`, `word()` cues). The state-continuity and failure-diagnosis advice above is general implementation advice drawn from real errors, not something these sources have proven effective for this skill; verify with actual output.
