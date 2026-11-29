# Shared edit flow

(Ported from OpenMotion `openmotion-production/references/edit.md`, translated from Chinese and rewired to raea.)

Use this page when an existing project's content must change: local text/style, sound, template content replacement, and major re-edits the user explicitly asks for. Keep the current specialist route and quality standard; this page adds no routing entry. Viewing a preview, reusing a download link, checking a file or exporting confirmed content don't start the edit flow.

## Decide this round's change and what is kept

From the current request, confirmed decisions and the actual project, decide: the object and time range to change, the expected result, what must be kept, and necessary knock-on effects. Reuse the existing STATE or conversation record; a simple text change needs one sentence, not a table each time or a new creative brief. Keep records outside the live project.

- "Only change the ending copy": locate the actual instance at the end; if the same sentence plays another narrative role earlier, don't replace globally. If the ending comes from a shared component, adjust its scope in the current implementation.
- "Swap the music, keep the SFX positions": change the music source and re-check sound–picture relations, keep the agreed SFX starts, material trims and motion anchors; with the picture locked, don't sneak in visual changes.
- "Borrow the reference's colours, keep the motion": move over only the requested styling; a video link doesn't turn it into a recreation. When the user later explicitly changes the structure, update the affected kept items and keep the still-valid project, brand, silence and other decisions.

Examples illustrate scope judgement; they don't fix object form, shot structure or implementation. Longer text may need relayout; a change of duration may affect neighbouring transitions and sound. Handle necessary dependencies within the authorised scope and state the actual impact; don't leave a broken result for the sake of "changing fewer lines". Ask only about ambiguities that affect the goal or would widen the authorised scope.

In Reel Studio, a change the user wants to hold for future videos is also logged into the locked style through `style-library` (approvals as well as rejections).

## Present the latest preview without switching chats

Before the first content write and after the saved batch, apply the [continuing-edit preview rules](native.md#continuing-edits). Confirm the latest version and live content before presenting. Only an explicit show-now request permits presenting mid-work. Explicit background requests take precedence.

## Edit on top of the current project

First fill in this round's required text per the [shared context](context.md) and respect its read-before-decide boundary, then inspect the target project, its latest state (git commit / file hashes) and the affected source files. STATE restores decisions; it doesn't replace the current source files. The first time an object is changed, keep enough before-evidence: a usable source snippet, a copy/hash of the relevant files, timeline events or the matching frame (`raea render --frame N`); choose by risk, without copying the whole project each round.

Locate the components, material, timeline and recurrences actually referenced, minding shared styles (`theme.ts`), variables and parent transforms. Form the necessary change set against the expected scope, then execute through the [runtime rules](production.md). Keep other confirmed content, source ids, trims and hand edits; don't re-apply a template or start a new project because the skill changed. On a conflict (the file changed since you read it, e.g. the user edited it on the Mac), read the real diff and re-form the change on the new version; never overwrite the whole file back.

### In-place edits to large files and structural check before saving

When editing large or minified-into-one-line TSX, CSS, JSON or JS sources, work from the original bytes of the same read version and make targeted substring replacements keyed on a unique id or exact original text (confirm each match count is exactly 1); don't retype the whole file and don't reformat first (extra whitespace changes inline layout and muddies the diff).

Before saving any in-place edit or template adaptation, compare against the baseline of the same read version and check structure **outside this round's authorised scope**: the list of compositions registered in `registerRoot` and imported component files is unchanged; scene/segment ids, animation targets and unreplaced element ids not authorised for deletion are intact; if, outside the authorised media slots, caption track and inline `data:`/base64 payloads, the count of named elements/components drops below 90% of the original, or the non-whitespace bytes (excluding inline payloads) drop below 70%, treat it as a suspected accidental rewrite. On that alarm, check the real diff first: if it is an unauthorised structural rewrite or deletion, discard that rewrite and redo it as targeted in-place replacements (at most one redo; if file size or tool limits still prevent it, stop looping and tell the user honestly where it's blocked).

## Verify the target change and the kept items

Compare actual source and output before and after, and answer two questions: did the target change; do the agreed kept items still hold? When a difference appears outside scope, find its source and fix this round's mistake, without redoing unrelated content.

Choose evidence by the change, rather than turning every edit into whole-film production:

| What the change affects | Check first |
| --- | --- |
| Text, colour, layout | the frame at that moment, legibility, other uses of the shared style, the start/end state of neighbouring shots |
| Motion, duration, shot structure | the motion in the changed range, the in and out joins, later time offsets, sound anchors and total length |
| Sound only | picture source/timeline kept; the actual track's material, trim, event positions and a listen; after a music change, that the original SFX still carry on |
| The same object recurring in later shots | whether the changed content and time state carry through later appearances, previews and delivery; identical thumbnails don't prove the motion continues |

When the start/end, phase or visible completion of a motion changes, or the source, trim or offset of a related track (music, SFX, VO) changes, the original sync conclusion for the affected range no longer holds — even if the total length is the same. Check the perceptual emphases, actual sound events and neighbouring transitions in the current output and update the matching version and evidence. If the relation still holds after review, the original track can stay; no forced music change or whole-film redo. When only colour, style or overall gain changed and these relations weren't affected, don't restart the choreography; still check this round's actual impact.

For fully locked source files, compare bytes or hashes; describe engine caches, history and auto-written ids separately from content changes rather than dismissing all differences. Adjusted files also need checking for unauthorised changes; a list of changed file names doesn't prove locality. A technical check (`raea check --quick`) doesn't replace picture, motion or sound checks; when checking ability is missing, name the specific gap.

Follow the [review standard](review.md); apply [decisions](decisions.md) and [sound execution](sound.md) by impact. Use text already read directly; don't re-read each round or load unrelated creative rules for an edit.

## Let the next round continue from the current result

Update the same short record: what actually changed, kept items still valid, the current project state, checks done and what wasn't verified. The next round restores only what it needs; don't copy stale source files or invalid old decisions.

When the user asks for delivery, render the currently confirmed version per [verification](verification.md). If a render exists, first check that it matches the current result; an edited request must never deliver an old film, and asking for an existing film's link must not trigger a new render. Check the actual file and spot-check the changed positions and necessary later recurrences, making sure the latest change reached the delivery.

## Playback for an edit round

For an actual content edit, render a new version beside the old one (`<name>-v2.mp4`, never over the earlier file) and present it once per [final video delivery](production.md#final-video-delivery). Explicit editor-only, review-only and existing-link requests keep their scope. Earlier versions stay watchable.
