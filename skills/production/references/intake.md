# Intake, decisions and handoff

(Ported from OpenMotion. In Reel Studio the `producer` runs intake: it also asks which saved style to lock and the rights mode, and the folders follow the project instructions §0.)

## Collect only missing essentials

Start from the conversation and current project. If an existing production folder is supplied, read `STATE.md`, `BRIEF.md` and `STORYBOARD.md` before asking anything.

| Input | Ask or inspect | Decision rule |
| --- | --- | --- |
| Goal | Product/topic, audience, one thing to remember, CTA | Do not invent a feature, claim, metric, testimonial or offer. |
| Material | Supplied images/video, logo, approved copy, local paths or accessible URLs | When selecting, obtaining or replacing material, apply the [shared material policy](materials.md), including the intended role of supplied references. |
| Delivery | Destination, dimensions/aspect ratio, fps, duration, sound requirement, language | Record the native composition specification. A silent result cannot fulfill an unresolved voiceover request; identify the actual sound source. |
| Direction | Reference, brand rules, examples to avoid, template preference | Follow the chosen route. Recommend a creative direction when needed; template choice applies only to a template task and may already be resolved or delegated. |
| Constraints | Must-show details, protected copy, deadline or generation budget when relevant | Preserve explicit choices. Do not ask about paid APIs when this local workflow needs none. |

Example first message in the user's language:

> I'll reuse what you've already given me, fill in only what's missing, then settle the creative direction. Still missing: who should remember which one line; the exact copy; material (I'll choose and fill gaps per the confirmed use and the sourcing rules); length, where it's posted, whether it needs VO or music; any reference style you like. With no style preference I'll propose a few options that suit the material.

Shorten this to the actual gaps. Offer sensible choices for preferences; ask factual questions without inventing answers. Use the shared material policy for material gaps; only an unresolved identity, permission or unavailable capability blocks the affected shot. An explicitly requested template starter can use its default text and graphics without optional asset questions; record that starter scope and distinguish it from a finished product film.

## Production folder

Use the video's dated folder in `Claude video work/` (`YYYY-MM-DD <name> (<brand>)/`, project instructions §0). Never put client media or production decisions into the plugin folder. Keep planning and review artefacts outside `03_project/src/`: files there are part of the composition.

Reuse existing records and create artifacts only as their stages become meaningful. This is not a requirement to create every file for a local edit, review or export:

| Artifact | Required contents |
| --- | --- |
| `BRIEF.md` | Goal, audience, message, factual sources, approved copy/assets, output spec, constraints, acceptance criteria, unresolved inputs |
| `style.lock.json` + the style's `STYLE.md` | The locked Reel Studio style (`style-library`); per-video exceptions go in `STYLE.md` beside it: reference traits, exact accent, crop/position rules, text hierarchy, reading holds, choices to avoid |
| `STORYBOARD.md` | Action/shot record plus template ID if applicable and relationship to the message |
| `STATE.md` | Current stage, user decisions, workspace identity, revision, artifacts, blockers and next action |
| `reviews/` | Actual frames/contact sheets and `findings.md`; distinguish draft and exported-file evidence |
| `VERIFY.md` | Per-check status, evidence, exact export identity and unresolved limitations |
| `04_renders/final/<name>.mp4`, `03_project/` | Final video and the editable raea project (src/, media, data, scripts); use actual produced paths. Also README.md and DELIVERY_NOTES.md (sources, licences, rights mode) |

If the Mac isn't reachable, keep them in the cloud workspace, send them with `SendUserFile` and say they still need filing into the video folder. Don't claim files were saved where they weren't.

## Brief fields

```text
Project / owner-supplied context
Audience and viewing destination
One sentence the viewer should remember
CTA and exact approved copy
Product claims → source/approval for each
Assets → local/project-relative path, role, source, usable range and audio use
Reference → traits to take, content not to reuse
Delivery → duration, dimensions, fps, sound, language, rights mode (copyright-free / copyrighted OK), locked style + version
Style → approved creative direction; selected template ID only when applicable
Acceptance → narrative, legibility, truthful assets, technical and playback checks
Unresolved inputs → question, affected stage, who can resolve it
```

Use explicit `unresolved` entries only in production documents. Never copy them into titles, subtitles or the delivered film.

## Storyboard contract

Reuse the selected workflow's existing action script or storyboard; this integration checklist does not require original creative intake or a second storyboard. The following fields are an integration checklist, not a fixed shot structure or mandatory table:

`scene/element ID | frames [in,out) / seconds | viewer takeaway | asset path + source start/end | exact copy and audio | typography/layout/crop | entry → exit/next cut | acceptance check`

- One purpose and a concrete visual per shot. No rows that merely say “add cinematic effects.”
- Use the chosen fps; total frames agree with the composition duration. Distinguish intentional layered overlaps from accidental gaps/overlaps.
- Align intended cuts to frames, allow readable holds and keep source trims within actual media length.
- Specify raea animation and transitions only when raea supports them and a still/short render proves it (`producer/references/engine-raea.md` lists tested features). Scene-local time and root time must be mapped explicitly.
- Mark unresolved assets in the document and resolve them before final production. Do not fill a product shot with the startup demo.
- Record approved copy verbatim. Reduce text density with the user when editing would change its factual meaning.

## Resume contract

`STATE.md` records:

```text
Route and requested scope:
Stage: intake | direction | storyboard | production | review | export | verification | delivered | blocked
Video folder and raea project path (Mac + cloud working copy)
Project identity: current native directory, title and purpose
Revision inspected:
Style lock (style id + version), template (raea_kit/templates id, OpenMotion reference id, or custom), adaptations, the user's selection/delegation, rights mode
Decisions: exact relevant user instructions; unresolved choices
Artifacts: actual paths or chat artifact references
Latest render: command, project state, dimensions/fps/duration, audio policy, path, SHA-256 when available
Checks: visual / technical / playback → passed, failed or not_run + evidence
Defects: ID, repair count, current evidence
Next action / blocker:
```

On resume, compare the recorded folder and project state with the actual files (the user may have edited on the Mac). Read changed sources and reconcile them. Never keep writing to a cached previous path. Do not silently replace a revision or claim old verification covers a new file. Small requested edits reuse the selected direction and only reopen affected creative decisions.
