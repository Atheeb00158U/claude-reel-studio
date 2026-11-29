---
name: animator
description: "Makes the animated shots of a reel in the locked style, with depth, texture and realism instead of flat clip-art: 3D objects with real materials and light, exploded product views, maps with a route, charts that build themselves, minimal dot-and-shape explainers, stick-figure cartoons and photoreal what-if CGI. Six modes: zachdfilms, minimal-graphics, stick-figure, breakdown, map-route, graph. Use for any animation, animated B-roll, \"use animations instead of B-roll\", \"make it look less cheap\", 3D, an exploded view, a map route, an animated chart, a stick-figure or minimal explainer, a what-if shot, or /zachdfilms, /minimal-graphics, /stick-figure, /breakdown, /map-route, /graph."
---

# Animator

The animation department. It makes the shots that are drawn instead of filmed: whole full-screen inserts, the top half of a split, or a plate composited behind the speaker. Read `style.lock.json` first (`animation`, `ui_motion`, palette, fonts, grain). Then read **`references/depth-texture-realism.md`**: Atheeb's bar after "the animations are looking cheap and basic" (Nov 2026).

From OpenMotion (priority where it overlaps): the motion should happen on the content that carries meaning, not on an outer container; separate "what the picture proves" from "what experience the motion gives"; give key motions a time shape (wind-up, travel, contact, settle, readable hold) and judge it at normal speed; when camera and subject move together, make sure the subject's own change is legible ([motion craft](../director/references/motion-craft.md), [motion phrases](../director/references/motion-phrases.md)). Generated plates (zachdfilms mode) follow the [generation timing ladder](../production/references/materials.md#generation-timing-ladder) and [cross-shot consistency](../production/references/materials.md#cross-shot-consistency); spend approval through `media`.

## The six modes

Each mode is a complete recipe from Maverick Maltin's *6 Claude Skills to Animate Anything* (MIT; `modes/LICENSE-maverickmaltin-animate-skills.txt`). Read the mode's `modes/<mode>/MODE.md` and follow it. Wherever a MODE.md says `${CLAUDE_SKILL_DIR}`, use `${CLAUDE_SKILL_DIR}/modes/<mode>`.

| Mode | Makes | Use it in a reel for | Engine |
| --- | --- | --- | --- |
| `breakdown` | an object turning in 3D, pulling apart, every part labelled | anything with parts: a phone, a portfolio split into assets, a shop, a gold bar stack, a policy document's layers | three.js (real PBR materials, environment light) |
| `graph` | your numbers as a chart that builds itself (bar, line, counter) | every money figure: ₹ growth, inflation eating savings, SIP vs FD | HTML/SVG |
| `minimal-graphics` | an idea as moving dots and shapes: `spread`, `flow`, `cycle`, `converge`, `compare` | where money goes (`converge`), compounding (`spread`), a process (`flow`), habit loops (`cycle`), X vs Y (`compare`) | HTML/canvas |
| `map-route` | a real 3D map with a route drawing between two pins | "from Indore to Mumbai", a shop's location, a commute | MapLibre + OpenFreeMap |
| `stick-figure` | a cartoon acted out by stick figures, props and speech bubbles | relatable little stories ("my uncle said put it all in gold") | HTML/SVG |
| `zachdfilms` | a 5 s photoreal what-if CGI shot with the question in big type | "what if your business shut tomorrow?" style hooks | Seedance on Higgsfield (credits) |

Every mode writes a small JSON spec, checks stills, then `scripts/render.py` records the page in headless Chromium and encodes a silent 1080x1920 MP4. Use that MP4 as a `<Video>` in the raea composition (`src/media/`) so captions, camera, badge and mix stay in our pipeline.

## Using a mode in a reel (not as a standalone video)
1. **Match the style.** Set each spec's theme, colours and fonts to the locked palette. Hide the mode's own title or takeaway when our captions already say the line (empty `title`/`takeaway`, or crop). Never let a mode's text duplicate the caption.
2. **Time it to the voice.** Set `duration` to the shot length plus 0.5 s handles and `speed` so the key moment (the bar topping out, the part separating, the dot arriving) lands on its spoken word. Check with `--still <seconds>` at that word.
3. **Leave room.** Keep the caption band and the logo badge clear (the locked style's caption positions; the badge at 48 px top-left).
4. **Add our depth pass** (`references/depth-texture-realism.md`): grain, light, shadow, parallax and the camera move happen in raea on top of the plate, not inside the mode.
5. **Check, then hand over** to `editor` (cut points) and `sound-design` (a whoosh, tick or impact per motion beat).

## Rendering in the cloud workspace
- The cloud blocks `cdn.jsdelivr.net` and `unpkg.com`, which `breakdown` (three.js) and `map-route` (MapLibre) load from. Run `eval "$(sh ${CLAUDE_SKILL_DIR}/scripts/vendor.sh)"` once per session: it installs both from npm and sets `ANIMATE_VENDOR`, which the patched `render.py` serves locally. Tested Nov 25 2026: breakdown renders in the cloud with software WebGL (slow; use `--still` to check before the full render).
- Chromium, Playwright and ffmpeg are already in the cloud (`render.py --check`).
- `map-route` also needs OpenStreetMap servers (Nominatim, OSRM, OpenFreeMap tiles). If they're blocked in the cloud, run it on the Mac (`device_bash`, or give Atheeb the one-line command) and stage the MP4.
- `zachdfilms` needs a Higgsfield connector that can `generate_video`. The connector in this workspace is read-only (it can't generate), so write the prompt (MODE.md step 1), have Atheeb run it on Higgsfield (Seedance, 9:16, 1080p, 5 s; about 80 credits a shot; ask before spending), then run `finish.py` on his clip. Its font, Archivo Black, lives in `_Global library/fonts/` (fonts stay out of the plugin repo); `finish.py` looks there, or set `ANIMATE_FONT`.

## Don'ts
- Flat clip-art: thin single-weight outlines on a flat colour field, no light, no texture, no shadow (rejected Nov 2026 as "cheap and basic").
- Stock B-roll where the client asked for animation (Wealthometry, Nov 2026: "they can go with animations").
- People of another ethnicity than the voice-over's context (stick figures and illustrated people included).
- Brand logos inside a `breakdown` or `zachdfilms` shot.
- Invented numbers: every figure on screen comes from the script or a source.
