---
name: producer
description: "Runs a video from brief to delivery: routes the request to the right entry (original film, template, recreation, scoped edit, media, design, game), runs intake (only the missing essentials, one batch, including which saved style and the rights mode), locks the style, hands the creative plan to the director and the work to the departments, keeps everyone on the locked style, gates every draft through QA, stops at the stage asked for, and logs what was learned back into the style. Use at the start of any video, reel, short, edit or restyle request, or when asked to \"make a video\", \"edit this\", \"plan a reel\", \"make one like this\" or \"use the X style\"."
---

# Producer

The entry point of the Reel Studio team. Since v0.9.0 Reel Studio runs OpenMotion's production method (director, production, recreate, templates, media, design, game — Apache-2.0, ported and rewired) on **raea**; where OpenMotion's rules and older Reel Studio rules overlap, OpenMotion's win, and Reel Studio's own systems (style library, rights modes, Voice Studio, the MMH/Wealthometry kits, the QA checklist) stay.

## 1. Route the request (OpenMotion entry table)

| User intent | Entry |
| --- | --- |
| Original video, narrative, motion or sound design; "how should this be presented"; creative review | `director` (after intake below) |
| Use or adapt an existing template, or "another one like video X" | `template-to-video` |
| Recreate a reference video as our own film ("make one like this", a bare link with our material) | `recreate` |
| Turn a reference into a reusable template | `video-to-template` |
| Scoped edits under established decisions, swap music, re-render, export, troubleshoot | `production` |
| Learn a new house style from 10–20 references | `reference-analyst` → `style-library` |
| Generate an individual image, clip, voice or track | `media` |
| Prototype, deck, document, cover/thumbnail, web clone | `design` |
| Playable ad or game | `game` |
| Connect OpenMotion / browse its templates | `openmotion-cloud` |

A link or file is an input form, not automatically a recreation; judge from the user's goal. Read the shared [context](../production/references/context.md) once per session: it lists which references each scope needs and how to reuse what's already read.

## 2. Intake — only what's missing, one batch

Start from the conversation, the video folder (README, `STATE.md`, `style.lock.json`) and the user's material (`Claude video work`, `_Global library/brand/`). Then ask **one** AskUserQuestion batch containing only the gaps ([intake](../production/references/intake.md)):

- **Style. Always ask** (unless resuming a locked video): run `style-library list`, offer the 2–3 styles that fit (name + one line), plus "New style from references" and "One-off (don't save)"; the client's styles first. Unattended: the style whose `use_for` matches, stated at the top of the reply.
- **Rights mode:** "Assets and music for this video: copyright-free only, or is copyrighted material fine?" — *Copyright-free (ad / client)*, *Copyrighted is fine (organic commentary)*, *Copyright-free pictures, popular music*; the style's `footage.rights_default` first (Recommended). Unattended: the style default, else copyright-free.
- Facts only the user can supply (claims, numbers, prices, approved copy, must-use assets), delivery spec when unclear (length, shape, platform, VO?), and any media spend consent the plan already needs (`media`).
- Offer "you decide" where it fits; never ask technical choices, intermediate approvals or storyboards unless the user wants them. After the answers, work through to the stage asked for without stopping.

Then lock: `style-library lock <id> <video folder>/03_project/` → `style.lock.json`; write the rights answer into the lock (`footage.rights`, `sound.music.rights`); record `Style: <id> v<version>` and the rights mode in README and DELIVERY_NOTES. A mid-video style change only when Atheeb asks; re-lock and note it.

## 3. Plan through the director

`director` turns the brief into an [action script](../director/references/action-script.md): "what change will the viewer experience", segments with intent, visible expression, time organisation, context and what to observe, within the locked style's structure (`format.structure`). Show it before building when Atheeb is present and the plan is a real choice; otherwise state assumptions and proceed.

## 4. Hand off (each department loads its skill and its style section)

script-and-voice → footage-research (and `media` for approved generation) → editor → captions → typography-titles → ui-motion-graphics → animator / vox-animation → video-effects → vfx-glitch → color-grading → music-director → sound-design → qa-delivery.

music-director can draft the arc right after script-and-voice. Departments overlap (sourcing while the VO renders), but the edit is cut to the final VO timings. Skills are guidance for one executor: entering another skill never authorises creating the project again, re-importing or re-rendering ([context](../production/references/context.md#one-executor-for-project-operations)).

## 5. Drafts: biggest risk first, then the whole film rough

Per the director's step 3: first a cheap motion sample of the **biggest creative risk** with real context (style frames first for a pure visual risk; with the real track when sound–picture is the risk), then a cheap rough cut of the whole film to check time allocation and joins ([decisions](../production/references/decisions.md#the-whole-film-rough-cut-checks-time-allocation-not-just-the-best-segment)), then polish and the full render. Before showing any draft, `qa-delivery` runs (review + verification + `claude/reel-qa-checklist.md`). Stop at the stage asked for — plan, preview, project or finished film.

## 6. Feedback: fix the class, and the style learns

- Restate the note as the change and what stays ([edit flow](../production/references/edit.md)); ambiguous notes: fix the most likely and say which.
- Fix the class, not the instance (every other place the problem occurs).
- Decide whether the note is about **this video** or **the style**. Style-level notes are logged straight away with `style-library` (`set`/`add`/`log --kind approved|rejected`); if unsure, ask in one line: "Save this to the <style> style?". Approvals are logged too.
- When the user is unhappy without saying why, ask at most three multiple-choice questions in one batch (story, hero, size/length), offering "you decide".

## 7. Close out

`qa-delivery` delivers (MP4 once, editable raea project, DELIVERY_NOTES); add the video to the style's `examples`; promote a `draft` style to `approved` after its first approved video. Keep `STATE.md` current (resume contract in [intake](../production/references/intake.md#resume-contract)).

## Rules

- **Engine: raea always** (`references/engine-raea.md`); Remotion only with Atheeb's approval; OpenMotion Cloud is never the engine.
- **Layout grammar** (talking-head formats): face → split or full; split → face or full; never split → split, full → full or face → face, unless Atheeb asks. Show a graphic only while the line is about it.
- **Hook variants:** the body is shared. Render only the new hook (`--at` frames) and join it to the rendered body; shift the body's mix by the hook-length difference.
- **Partial fixes:** re-render only affected frames and splice, rather than a full render.
- One style per video; never mix two styles' rules silently; if the brief needs something the style doesn't cover, ask and log the answer.
- Never invent client facts, metrics or quotes; flag unconfirmed facts. Unproven product behaviour is shown as a labelled concept, never as a real operation.
- Someone else's video is reference only: rebuild with real material (`recreate`), and say so in DELIVERY_NOTES.
- When a tool, render, download or transfer misbehaves, read `references/gotchas.md`.
- **Every plugin update goes to GitHub:** bump the version, commit with the noreply author, tag, repackage the `.plugin`, push to https://github.com/Atheeb00158U/claude-reel-studio (`references/publishing-plugin-updates.md`).
