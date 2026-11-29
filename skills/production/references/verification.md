# Review and delivery verification

(Ported from OpenMotion `openmotion-production/references/verification.md`; the technical check is rewired to raea: `production/scripts/verify_export.py` + `raea check`. Reel Studio's house checks — `qa-delivery`, `claude/reel-qa-checklist.md`, earshot loudness — run alongside.)

## Verification scope

Apply checks to the requested delivery stage and actual changes. Opening already accepted content checks the loaded source and editor playback, without a fabricated export job. Requested HTML/project files need package/source identity and editor checks; no MP4 render/playback is required unless requested. An explicit MP4 request needs the completed job/revision checks in §3 and actual full-play/seek/replay in §4, including opening, main content and closing, even when the source was unchanged.

An unchanged source does not require creative redesign, a new storyboard, full reference comparison or multiple prose reports. A defect returns to the affected repair flow. Modified content uses the relevant visual/sound review below. Keep unavailable evidence explicit and separate editor presentation from file verification.

Use separate evidence for creative quality, technical media integrity and playback. Each check is `passed`, `failed` or `not_run`; a missing tool or an unseen render cannot become `passed`. Scores are optional diagnostics, never the acceptance criterion.

For dynamic creative work, also read the shared [Motion review](review.md); use it within the current route, without restarting director's full creation workflow. Local changes review the affected interval and adjacent joins; full-film delivery reviews the whole film. Export-only checks the requested file without authorizing creative rewrites. Apply the checks relevant to the requested stage: draft/review tasks do not trigger export.

Keep audiovisual evidence tied to the actual picture/audio pair and export revision. After timing or audio-source changes, apply the affected-scope invalidation rules in [edit](edit.md); an earlier listen or an unchanged duration does not verify the new pair. Record technical integrity, player operation, event/phase timing and normal-speed audiovisual perception separately. A running player, RMS peaks, matching timestamps or a shared event table cannot establish audible continuity or perceived synchronization. If reliable listening is unavailable, prepare the actual auditionable result, mark that check `not_run` and state the limitation; do not claim audiovisual acceptance or add a default user-approval gate.

## 1. Visual self-check: make the film specific

Inspect actual representative frames from every shot, the first/last frames, neighboring cut frames and a moving preview. For a cut at frame N, inspect N−1 and N; when an important action can start and finish between overview samples, use its actual timeline/source interval or output-frame changes to inspect the intervening frames. Two endpoint frames cannot establish that action’s perceptual phase. Review at roughly 360 px wide as well as the full canvas. Label evidence with revision, shot and time/frame.

| Check | Failure to look for | Smallest useful correction |
| --- | --- | --- |
| Message | Opening could advertise any product; unclear subject/action | Show the concrete problem/object and use one specific line |
| Truth | Invented numbers/features, wrong screenshot, copied reference content | Replace with approved evidence or remove the unsupported claim |
| Demo residue | Unrelated sample brands, fictitious chart data, unapproved template slogans or temporary labels | Replace inappropriate assets/copy; approved native graphics and intentionally requested starter defaults may remain |
| Copy | Repeated superlatives, empty “revolutionary/unleash/empower” language, AI production narration, unresolved placeholders | Express a visible action/result in the user's voice; preserve intentional approved wording |
| Hierarchy | Too many simultaneous messages; caption covers the product detail | Shorten/split copy, adjust placement or use a better source crop |
| Readability | Wrapping outside the frame, tiny baked-in UI, insufficient contrast/reading time | Change fit/asset/copy/duration within actual controls; maximum character count does not guarantee fit |
| Visual variety | Every shot repeats the same centered title/background, irrelevant stock inserts | Choose purposeful alternate shots/scales; preserve intentional visual consistency |
| Rhythm | Unmotivated cuts, excessive movement, dead time or abrupt ending | Adjust source range/shot length; hold long enough to understand the result |
| Continuity | Unexpected crop jump, duplicated moment, wrong before/after order | Repair the specific shot and recheck adjacent cuts |
| Closing | Unreadable CTA, unintended black tail, reference watermark or wrong logo | Use an approved end card and verify the last visible frame |

These are evidence-based checks, not a ban on gradients, symmetry or stillness. raea (TSX/CSS/SVG/3D) supports varied typography and layout; judge actual readability and relevance. Use raea's guides and concrete stills for effects instead of assuming every possible animation works.

When the deliverable includes spoken narration and captions, also confirm that cue copy matches the final script, cue intervals match actual speech windows (from provider timing metadata, `ffprobe` / `silencedetect`, or audible preview playback), captions stay clear of focal UI, display titles and end cards in preview or rendered frames, and the captions come from the editable caption layer (words.json-driven), not baked pixels (`captions/scripts/caption_check.py`).

## 2. Defect and repair record

Record each actionable defect in the video folder's `reviews/findings.md` (outside `src/`):

```text
Defect ID / severity (delivery-blocking or minor)
Revision / shot ID / exact frame or timestamp
Observed problem and actual evidence path
Why it harms the brief
Smallest proposed change
Preserve: approved copy, assets, timing or adjacent shots
Attempt count / patch applied
Recheck: changed frames, neighboring cuts and new result
Status: open or resolved with evidence
```

Prioritize a small set of consequential defects per pass and reinspect after each repair. When repeated local changes fail, record what each attempt changed and reassess the cause, source control, material or representation before trying again. Continue repairs within the user's authorization. Request user direction when progress depends on missing user information, a changed requirement or additional authorization; report a concrete capability gap when available methods cannot resolve it. Stop iterating when the requested result passes. Document minor intentional tradeoffs and resolve blocking defects before claiming final completion.

Local source edits are supported; each raea render renders the whole composition afresh. Reuse unaffected design decisions, not stale exported-file verification.

## 3. Technical checks on the completed MP4

Run the verifier on the **delivery copy** (raea's Linux render is H.264 Constrained Baseline + Opus; the delivery copy is re-encoded libx264 + AAC and has the mastered mix muxed on). Take the expected values from the composition and brief — width, height, fps, duration, audio policy (`required` for a VO/music brief, `silent` for a silent brief) — never from the output being tested:

```sh
python3 production/scripts/verify_export.py 04_renders/final/<name>.mp4 \
  --width 1080 --height 1920 --fps 30 --duration 47.2 --audio required
```

It checks, printing JSON and exiting non-zero on failed/blocked:

- File exists, is non-empty, and has a recorded SHA-256.
- ffprobe reads the container; exactly one H.264 video stream in yuv420p.
- Dimensions and nominal/average fps match the expected spec. Audio presence follows the policy; any audio stream must be AAC.
- Duration matches within the greater of 0.1 s or one frame; decoded frame count is consistent with it.
- FFmpeg decodes the whole video and all audio streams with errors treated as failures.
- First, middle and final planned frames can be sought and decoded.
- Loudness (integrated LUFS, true peak) is reported for the audio policy `required`, for comparison with the −14 LUFS / −1.5 dBTP master target.

Also run `raea check <file> --shape 9:16 --platform reels` (clipped text, contrast, safe areas, freezes, flashing, loudness) and record its findings.

Missing ffprobe/FFmpeg is `blocked`, not a media pass. A passing check doesn't detect every duplicated frame, brand error, visual freeze, silent soundtrack or wrong audio content. Inspect motion, continuity, intended sound and synchronization separately.

## 4. Playback checks on the final file

Open the actual delivery MP4, not just the composition. In the cloud you can decode and inspect frames but not watch real-time playback: do the frame checks, and mark normal-speed playback as user-pending (the user watches the file sent with `SendUserFile` or in `04_renders/final/`).

Verify:

1. Metadata loads and a frame becomes visible; no media/decode error.
2. Play from start to end, observing transitions, motion, reading holds, intended sound and synchronization. Playback time advances, ends near the intended duration, and no unexplained frozen/blank section appears.
3. Seek to beginning, middle and near the end; picture updates and playback resumes.
4. Replay from the beginning after reaching the end.
5. Inspect the final export's opening, each shot, boundaries and closing against the storyboard. Pay special attention to the last frame and source cuts.

Follow [choosing one final-video preview](production.md#choose-one-final-video-preview); uncertainty must not produce a duplicate delivery. Presentation does not complete missing checks.

Record the player/browser, time, file identity and observations. When accessible, also inspect media error/readiness state and surfaced console/runtime errors. Do not fabricate console access or report “zero errors” from an unobserved log.

If no host can view the actual file, ask the user to perform these concrete checks and record their reported result as user-confirmed evidence. Deliver the file as “exported; playback review pending” until then. A technical pass alone is never a full production pass.

## 5. Final record and handoff

`VERIFY.md` (in the video folder; DELIVERY_NOTES may hold the same) contains:

```text
Project / template / brief and storyboard paths
Project state (git commit or file hashes) / render command / expected dimensions, fps, duration / brief audio policy
Actual MP4 path / SHA-256 / check time
Technical report: verify_export.py JSON + raea check findings
Visual review: evidence, defect resolutions and status
Playback: player, observed full play/seek/replay, status and evidence source
Editable project: the raea project path in `03_project/` (src/, media, data, scripts)
Outstanding limitations: specific missing check or intentional tradeoff
Overall: passed only when all required checks passed and no blocking defect remains
```

Distinguish “preview prepared,” “export pending,” “MP4 exported” and “verified final.” Link only to files that exist. Do not claim guaranteed playback on every device; report which player and checks were actually exercised.

Creation/edit delivery also completes the [editable preview hand-off](native.md#editable-preview-handoff). Report any delivery failure separately from render success.

Workflow sources: [rari](https://x.com/0xwhrrari/status/2105643919119696297), [Movez](https://x.com/0xMovez/status/2104216919033192746), [jmori](https://x.com/0xjmori/status/2111793914206171234). Their production principles are adapted to this repository's capabilities; their example tools, code and performance claims are not assumed to be installed or verified here. (Adapted from OpenMotion.)
