# Building the Vox look in raea (Reel Studio native engine)

Use this when there is no Higgsfield connector that can generate, when numbers, names and charts must be exact (AI clips garble text), for client/brand work, or to finish Higgsfield clips (captions, figures and charts on top). Tested Nov 26 2026: `assets/VoxDemo.tsx` renders in raea 0.1.8 in the cloud at ~0.2 s a frame (`vox_kit_demo.mp4`).

## Files
- `scripts/vox_assets.py`
  - `paper out.png --color "#F2C14E"`: a flat colour field with paper grain and a faint halftone screen.
  - `cutout in.jpg out.png --mode print|subject --treat bw|duotone|color --halftone 0.35`: an archival cutout. `print` makes a torn-edge photo print with a white paper border. `subject` cuts the person out with the MediaPipe matte (`--model …/selfie_multiclass_256x256.tflite`, in `_Global library/models/`) and adds a rough white sticker border. The matte is eroded 2 px so no colour rim shows.
- `assets/VoxKit.tsx`: the components. `assets/VoxDemo.tsx`: three beats using most of them; copy it as a starting point.
- Fonts in `src/media/`: TeX Gyre Termes (`/usr/share/texmf/fonts/opentype/public/tex-gyre/`, the Times stand-in for Vox serif) and Inter Bold (tags). Indic subtitles: Noto Sans <script> Bold from `_Global library/fonts/`.

## Look tokens (Mixed Media collage)
- **Paper fields:** warm yellow `#F2C14E`, off-white `#F1ECE2`, deep navy `#1D2B4A`, coral `#E8604C` (accent). One dominant field per block; the accent palette stays fixed across the video.
- **Cutouts:** B/W or navy-duotone halftone for archival people and places; full colour only for the hero object. White torn border, drop shadow `0 14px 18px rgba(0,0,0,.35)`, slight rotation of ±1–4°, and a slow float.
- **Marks:** red marker `#E23B2E` circles (one confident wobbly stroke, 12–14 f, overshooting the start by ~10%), underlines that sweep in (8–10 f), arrows whose head appears as the line lands.
- **Data:** unlabelled bars that grow with overshoot, staggered 3 f (the tallest one can collapse to make a point), lines that draw themselves with a dot on the tip (20–26 f), dashed coral routes, and pulsing location dots. For real maps use the `animator` `map-route` mode as a plate and draw the route with `DrawLine` on top.
- **Blocks:** redaction bars slide across in 7 f; a spotlight dims the rest (≈45%) to isolate one cutout; one object multiplies into rows for scale.
- **Type** (from the Vox reference study, project doc `claude/bible-vox-still-motion.md`):
  - running captions are a small serif (≈60–64 px at 1080), white with a soft shadow, one word at a time, centred mid-frame;
  - the key word sits on a tight yellow box `#F6E23B` in black, or a dark grey box in white;
  - years and figures are big italic serif, typed on;
  - places and labels go on small Inter tags (dark or yellow chip).
  
  In the Higgsfield engine the captions are burned Anton instead; never mix the two in one video.

## Motion
- **Camera** (`VoxCamera`): never static. It drifts 3–10 px a frame. Each move has a short acceleration and a long soft settle (`bezier(0.3, 0, 0, 1)`), pushes in ×1.1–1.3 or pulls back to ×0.75–0.9, and travels to a new complete subject, not a tighter crop of the same one. One move per beat, landing ~4 f before its word.
- **Cuts ride on motion:** enter a shot already moving and decelerating, and leave accelerating. Hard cuts between blocks read as one move (the "fake-oner" idea, done in code).
- **Entrances:** cutouts pop with overshoot `bezier(0.34, 1.56, 0.64, 1)` over 9 f, or slide in from off-frame over 11 f, or drop from above. Only one loud thing moves at a time.
- **Rhythm:** a beat or impact every ~3 s (a slam, stamp, pop or snap) and at least one speed change per block.
- **Optional hand-made feel:** `step={2}` on `VoxCamera`/`Cutout` animates on twos (~12 fps), as the reference does.
- Motion blur only on the fast part of a move.

## Sound (with sound-design)
Paper slide for prints, shutter for photos landing, `marker_draw` for circles, `highlight_click` for underlines and boxes, `logo_click`/pop for tags, `whoosh_fast` on cuts that ride a move, caption ticks on serif words, `tape_stop` on a collapse, plus one impact per video. All of these are in the earshot pack `_Global library/sfx/earshot/`. The music arc comes from music-director: curious → tense build → payoff → reflective, usually with a stop before the kicker.

## Checks
- Stills at every block's key frame (`raea render … --at`) before the full render; `raea check --quick` after each save.
- `zone_check.py` on the render: Vox captions sit mid-frame, but tags and figures near the edges drift into the Reels UI zones as the camera moves.
- Every number, name and date on screen is checked against the script's sources.
