# Sound execution and sound–picture checks

(Ported from OpenMotion `openmotion-production/references/sound.md`, translated from Chinese and rewired to Reel Studio. The work itself is done by `music-director` (music arc, track analysis, DJ transitions), `sound-design` (SFX, ducking, offline numpy mix, master to −14 LUFS / −1.5 dBTP) and `script-and-voice` (Voice Studio VO, word timings). This page holds the shared execution rules they all follow.)

Use for carrying out established sound decisions, project audio changes and real sound–picture timing checks. Keep the chosen flow, the locked picture and the existing intent; this page doesn't restart sound narrative design.

## Production and constrained edits

- Choose, compose, arrange, record, synthesise or edit music with tools actually available; "a generator exists" doesn't mean the sound is designed. When a generative model can't guarantee exact timing, get the audio first, then edit and arrange it.
- When giving an important result sound feedback, don't imply an operation success, processing speed or real product notification sound the picture hasn't proven. Designed SFX in a concept demo must not be described as the product's native sound.
- When the picture must stay unchanged, lock the picture version, duration and timestamps; work through sound editing, arrangement, timbre, layering and mix. Never secretly move shots or motion to make a beat land. You can copy the video stream losslessly (`ffmpeg -c:v copy`) and verify video packets / decoded frames and timing.
- When editing continues, keep the actually used music, SFX and other necessary stems and their time relations (Reel Studio: the `sound.json` / mix scripts and the stems the offline mixer reads); don't artificially split useless parts for delivery. Mark gain, offset and tail handling so the project preview and export don't differ.
- Solve sound roles and arrangement first, then EQ, dynamics, space and overall loudness. Technical processing can't rescue material unrelated to the narrative; more layers and louder sound aren't automatically better.

## Music across shots

When one piece of music must drive several shots, by default take one continuous range of the same source on the whole-film timeline, trimming only head and tail with fades as needed. Keep the source time, beat and tails continuous across picture cuts. SFX can be placed independently on motions with an expressive job.

At a narrative chapter change, a deliberate hard stop, or when the track must be shortened, you can edit in the middle. Choose the join by the real phrase, keep tails that need to carry, or leave space as the expression requires. Listen to the cut in the final mix at normal speed. Re-picking the same song per shot, repeated fades, or a bed that resets on every shot all go back to a check of the film's sound roles. (Reel Studio styles may set `one_track` mode — e.g. Gridd ad stories — or a section-based music arc with DJ transitions; `music-director` owns that choice within these rules.)

## Listening and comparison

Watching with and without sound helps identify what the sound adds; temporarily solo the music or SFX to locate a problem. Choose the mode useful for the current question; don't mechanically do every mode each time.

When comparing versions, start from roughly matched perceived loudness, keep the same picture and playback position, so the louder version doesn't win by default. Keep the original; if you make loudness-matched copies, label the adjustment clearly and don't overwrite the original evidence. Don't play two versions' sound at once to judge.

Listen first to segment development, semantic feedback and attention, then to anchors, timbre, mix, head and tail. Check whether the sound masks reading or speech, makes small motions feel too heavy, creates unreal space, keeps cueing without emphasis, or has hard-cut tails. Clipping, channels, loudness and waveform checks are technical evidence, not listening judgement.

Record exactly what was done: actual watching/listening, technical measurement (`earshot measure`, ffmpeg `ebur128`), code/timing checks, or unverified. Without reliable audio perception (earshot's listening models, or a human), deliver comparable listening copies and state the limits; never claim "more emotional", "more natural" or "sounds better" from RMS peaks, layer counts or design intent.

## Sound-picture anchors

When sound has a job. In planning, arrange by expected motion phases and music structure. Once a rough cut exists, first identify from the actual motion the main changes that need sound support, then pair them with the real track's onsets, accents/transients, phrase turns and gaps; don't just search the old sound–picture table for cuts that line up and miss the in-shot action that leads this segment's viewing. Waveforms help locate things; don't decide accents from file names, BPM or an even grid alone; audio start offsets, fade-ins and export offsets all affect the result (`music-director/scripts/analyze_track.py` gives real downbeats). Also check prominent accents already present before and after the target phase: does one hint at a different landing first, or drown the current motion's feedback? Adjust the strength, position or reason for keeping the original emphasis by intent; adding one more synced SFX doesn't remove the misdirection of an old accent.

| Sound event and source | Audio / film time | Actual visible event, phase and evidence location | Intent and re-check |
| --- | --- | --- | --- |
| real accent, phrase change, SFX or deliberate gap | state the offset, land on project frames | name the chosen perceptual phase; once built, give output frames/range or motion-clip location | why it's emphasised; re-watch/listen to the range and record whether it matches |

- Choose a few content-related anchors; don't snap every element or transition to the beat; deliberate lead, lag and cross-beat placement are allowed with an explanation of their job.
- Be explicit whether feedback marks the start, the clearest moment of change, contact or completion; for one motion these can be far apart. The code's start or end point doesn't replace this choice.
- Bind the actual audio version, trim/offset and picture version used. A shared time constant only proves the same arrangement, not that perceptual emphases correspond; hand the chosen relations, evidence locations and versions to the edit flow.
- You can cut picture to sound, or lock important picture and adjust tracks you're allowed to edit; protect content, reading and natural rhythm first; don't stretch material to force alignment.
- When the existing music lacks a fitting accent, pick or arrange music within the licence, or add restrained SFX. Score and SFX are different roles; SFX isn't required, and not every motion gets a whoosh. (Locked Reel Studio styles set their own SFX density, e.g. MMH word ticks; follow the style.)
- Delivery records "timing correspondence checked" and "normal-speed sound–picture experience watched/listened" separately. If the latter wasn't done, mark it unverified; a present track or aligned waveform doesn't substitute.

## VO and editable captions

Make a caption track only when the user explicitly asks for captions, provides audio or copy to align, the reference has captions, or a spoken explainer lacks on-screen text carrying the lines; for pure motion graphics, pure music, a user asking for no captions, or when big on-screen type already shows the same lines in sync, don't add a bottom caption bar on top — two sets of text would block each other. (Reel Studio: the locked style decides the caption mode; the `captions` department builds it.)

Never estimate split times for a whole unsplit audio file by feel. Caption timing comes from one of four real bases:

1. **TTS with returned timing metadata:** use word/character timestamps the voice tool returns, if any; filter empty items, check text and order against the script, and re-check the first/last voiced edges with `ffprobe` and `ffmpeg -af silencedetect` (mixed-language models may collapse word start times; calibrate with the real waveform/silence detection).
2. **TTS without timestamps, or newly generated per-line VO** (Reel Studio default: Voice Studio clone `f61a9893`, one line per request): don't synthesise the whole narration as one long file; generate per sentence or beat, run `ffprobe` and `silencedetect` on each actual file, and place captions from the container durations and real voiced edges — then transcribe the assembled VO for word timings (`/v1/audio/transcriptions` verbose_json with word timestamps, or faster-whisper in the cloud) and align the display tokens (`script-and-voice`).
3. **Silent video + user copy only (no VO):** no fake VO or transcription; plan each line's in/out from short-line breaks and reading time.
4. **Existing recorded speech + copy without timing, or a recording without copy:** don't regenerate TTS; transcribe it (word timestamps), or import an existing SRT/VTT. When no transcription is available and there's only audio with voice and no copy/SRT: never base64 the audio into a text/vision model and never silently download a heavy local ASR; tell the user transcription isn't available and ask for the copy or a caption file, then align with `silencedetect`.

Write captions as an editable native layer in the raea composition driven by `src/data/words.json` / the captions data, never baked into generated pixels and never as scattered one-off text nodes that can't be managed as a track:

- Sentence-level captions and word-by-word reveals both read the same word timing data, so retiming the VO updates captions without retyping.
- Re-timing or rewording an existing caption track updates that track in place; never append a second track that overlaps the old one.
- Word-by-word highlight needs ordered word timestamps strictly matching the final copy; use it only with one continuous audio source or a correctly offset assembly.

Chunk captions at natural pauses and short-phrase breaks, limit lines per screen; choose the caption treatment from background contrast and the film's character (Reel Studio: the locked style's caption mode, `caption-lockups.md`, `caption-rules.md`) and set position and scale around the subject, product UI detail, existing big type and the closing CTA. Before delivery confirm the captions are a real editable layer, check sync against audio timing evidence or a preview with sound, and check margins and that key picture isn't covered via preview/export frames (`captions/scripts/caption_check.py`).
