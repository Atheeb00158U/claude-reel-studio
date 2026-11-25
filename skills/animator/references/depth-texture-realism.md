# Depth, texture and realism

Atheeb, on the Wealthometry Script 1 v2 animation test (Nov 25 2026): "Love it but the animations are looking cheap and basic. We need more depth and more texture and bit more realism." The test had thin line drawings on flat cream/beige/sage fields, flat phone mock-ups and flat playing cards. This file is the bar every animated shot has to clear from now on.

## Why the flat version read as cheap
- One stroke weight, no fill, no light: icons, not objects.
- Flat colour fields: no paper, no surface, nothing to catch light.
- Everything on one plane: no foreground, no background, no parallax.
- Even, shadowless light: objects float instead of sitting on something.
- Linear 2D moves: nothing turns, nothing has weight.

## The five layers of a rich shot
Build every animated shot from these, back to front. Skip one only on purpose.

1. **A surface, not a colour.** Paper with fibre and tooth, a desk, linen, card stock, brushed metal, a soft studio sweep. Make textures procedurally (numpy noise → PNG in `src/media/`; no rights issues) or use CC0 photo textures (record them in `sources.json`). A flat fill is a placeholder only.
2. **Objects with volume and material.** Real 3D where the object matters: coins, gold bars, a shop front, a phone, cards, a house, rupee notes. Render them with the `breakdown` engine (three.js, `MeshStandardMaterial`/`MeshPhysicalMaterial`, environment light): gold is metallic with roughness ~0.25, paper is matte with a little sheen, glass has a specular edge. When an object stays 2D, give it:
   - a fill with a soft gradient (light side → shade side);
   - an edge highlight;
   - a printed texture (halftone, paper grain, ink edges);
   - ink that varies in weight, not a 5 px uniform stroke.
3. **Light.** One key direction for the whole scene (top-left by default), a soft falloff across the surface, highlights on the light side. Never fake relighting of filmed footage (colour-grading rule); light belongs to the animated world only.
4. **Contact and depth.** Soft contact shadows where objects meet the surface, and blur on far layers (CSS `filter: blur()` works in raea). Note the UI rule "no drop shadows on invented elements" covers flat UI cards; physical objects resting on a surface get a contact shadow.
5. **Atmosphere.** Film grain over the whole frame (a 2–4 % opacity noise layer re-seeded every 2 frames), light dust or bokeh on far layers where it fits. **No vignette and no letterbox** (Atheeb, Nov 2026).

## Motion that has weight
- 2.5D: separate the shot into 3–5 layers and move them at different speeds under the camera (`perspective()` + `rotateY()`/`rotateX()` work in raea; check the first use on a still).
- Objects turn as they arrive (a coin flips, a card rotates in 3D, a bar tilts), ease out with a small overshoot (spring or back 1.2–1.6), and settle with secondary motion (a bounce, a wobble that dies out).
- The camera still travels inside the scene (Vox-style), one move per beat, bezier (0.65, 0, 0.35, 1).
- Fast moves get motion blur: accumulate 3–5 sub-frames, or a directional `blur()` on the moving layer for those frames.

## Which tool for which object
| Object or idea | Do it with |
| --- | --- |
| a physical thing that turns, opens or comes apart (phone, gold, coins, a shop, a house, a safe) | `breakdown` engine (three.js) rendered to MP4, composited in raea |
| a number that grows or falls | `graph` mode, restyled to the palette and given a surface + grain in raea |
| money flowing, spreading or converging | `minimal-graphics` patterns, with coins or notes instead of dots |
| a place or a journey | `map-route` |
| a small relatable story | `stick-figure` (people in it follow the ethnicity rule) |
| a dramatic what-if | `zachdfilms` (Higgsfield credits; ask first) |
| an app or a document | `ui-motion-graphics` real-app kit, with the depth pass: a phone with glass and light, paper with texture |

## Before showing a draft
- Freeze any animated frame: does it look like a photograph of objects, or like a slide? If a slide, add the missing layer.
- No two consecutive animated shots on the same flat colour.
- Grain present in every animated shot; none on the face plate beyond the style's grade.
- Contact shadows are soft and point away from the key light, the same way in every shot.
