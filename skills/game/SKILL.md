---
name: game
description: Builds, remixes and validates playable games and playable ads - browser HTML5 games and ad-network playables (AppLovin, Unity, Meta, Google, TikTok, Mintegral, Moloco) from OpenMotion's arcade-2d and coop-3d kits, or raea games played with `raea play` and exported as Mac apps - with a consistent art direction, a mandatory quality floor, deterministic win/idle simulation, headless playtests, a gameplay cover and an optional trailer cut in raea. Use for "make a playable ad", "make a game", "remix this game", or a game for a Berribot/Gridd campaign. Ported from OpenMotion's game skill.
metadata:
  source: "OpenMotion openmotion-game (Apache-2.0; parts MIT from Higgsfield, see PROVENANCE.md), rewired to local tools"
---

# Game

(Ported from OpenMotion `openmotion-game`. OpenMotion ran games on its own server tools (`openmotion_game_*`). Reel Studio builds them as files and tests them locally: `scripts/simulate.mjs` replaces `openmotion_game_simulate`, `scripts/playtest.mjs` replaces `openmotion_game_playtest` and `capture_cover`. Read every `openmotion_game_*` in the references through the table at the end.)

**Pick the engine by the deliverable:**

- **Playable ad or web game → browser HTML5** (ad networks only accept HTML/zip; see [playable-ad recipe](references/game-playable-ad.md) §9 for each network's size and CTA rules). Start from `assets/kits/arcade-2d/` (offline, single-player, deterministic `logic.js`).
- **Multiplayer web game →** `assets/kits/coop-3d/` (three.js + CC0 KayKit Mage/Knight in `assets/kits/characters/`, vendored three in `assets/kits/vendor/`). Its rooms need a WebSocket room server (OpenMotion's open-source server); Reel Studio doesn't host one — say so, and offer local same-device co-op instead.
- **A game to play on the Mac, or game footage for a video →** raea (`useGameState`, `useInput`, `raea play`, `raea export-game`; `raea skill` → games.md). Raea renders the same run to video (`raea render EDIT.tsx --input run.json`), which is how trailers are made.

Turn a one-line brief into a playable game. Resume an explicitly supplied game folder; otherwise create `Claude video work/YYYY-MM-DD <game name> (<brand>)/game/` (and a `design/` folder beside the code).

1. Interview only for missing decisions, with **at most two short questions** (AskUserQuestion): solo/co-op/versus, and where it will run (ad network, web, Mac). Reuse answers already given.
2. Read [game design](references/game-design-system.md), [style](references/game-stylization.md) and [genre recipes and quality floor](references/game-genres.md); for a **playable ad** also read the [playable-ad recipe](references/game-playable-ad.md), which overrides the title-screen, session and end-card rules. Choose the matching recipe (free-form briefs: pick the closest and say which) and copy its must-haves and acceptance checks into the plan. The quality floor is mandatory: a game-first full-screen playfield (never a landing page with a hero headline beside a small game box), a goal readable in three seconds, at least three kinds of feedback, a 30–120 s session with a ramp, restart in two seconds or less, and characters with real silhouettes instead of bare primitives. Propose the visual direction and one English **60–90 word style formula** covering rendering, shapes, palette roles, light and perspective; for brand work, take palette and type from the brand kit / locked Reel Studio style. Save the formula in `design/style.md` and write `design/plan.md`: experience formula, target metrics with numeric thresholds, reference route must win / idle must lose, and the wave/difficulty plan. Write `design/assets.csv` with at least asset, source, licence and cost. Starter drafts are inputs to revise for this brief, not completed acceptance records.
3. Optional in-game art/icon generation goes through [media](../media/SKILL.md): state the actual cost or that it's unknown and get spend approval **before** generating. Never invent a price, quota or capability. A queued job is not an asset. No automatic paid retry. Use [textures](references/game-textures.md), [2D](references/game-2d-animation.md), [3D](references/game-3d-animation.md), [procedural motion](references/game-procedural-animation.md) and [audio](references/game-audio.md) only as needed (Reel Studio's SFX library and `sound-design` for sound; playable ads must not autoplay audio). Place binary assets in the game's `assets/` as files; never write binaries as text/base64 into code (a single-file playable may inline small assets as data URIs at packaging time, within the network's size limit).
4. Write `index.html`, `client.js`, `style.css`, `logic.js`, `assets/**`. Read the [flow and logic contract](references/game-flow.md) before multiplayer work. Start from the kit; replace its sample rules, art and strings, keep its loop, input layer and hooks (`window.__omGame={getState,getStats,sendAction}`, `?debug`, `pilot` + `referenceRoute`, `summarize`), and keep relative paths and licences. Code controls, win/loss/restart and loading/error states, not just an attractive scene.
5. Before calling it done run the simulator **twice**: `node scripts/simulate.mjs game/logic.js --scripts reference --players N` must end with winners; `--scripts idle` must end with no winners and the intended loss. A tick-budget timeout is not a loss. Use the exported `referenceRoute(playerIndex)` (ordinary validated actions, never state edits). Record exact inputs, terminal ticks, summary and known limits in **`design/verification.md`**. Read [the rubric](references/review-rubric.md). **Never operate, attach to or capture the user's visible browser, Chrome profile or desktop.** Playtest headless with `node scripts/playtest.mjs game/ --keys "ArrowLeft:600,ArrowRight:600,Space:100" --seconds 8`: it checks console errors, failed requests, the test hook, scripted net displacement > 0.5 world units, ticks advancing, FPS and horizontal overflow at 390×844. Add deterministic rule tests (damage, revive, cooldowns, restart) for what the genre needs. Touch controls are required; distinguish implemented touch controls from real-device acceptance. Headless results don't establish human fun, real GPU/mobile performance or audible quality.
6. Title, description, controls in `design/plan.md`/`index.html`. **Cover from gameplay only:** `playtest.mjs … --cover` screenshots the game canvas at 1280×720 to `cover.png` (never a desktop or full-window capture). Imported/generated covers must be ≥960×540 and 16:9 ±5% and don't replace the gameplay capture. Inspect the image. For playable ads, package per network (§9 of the playable-ad recipe) and check the size limit and CTA call. Update `design/verification.md` with the tested files, inputs, thresholds, results and gaps.
7. **Final message** (plain language, no tool names, ids or JSON): one bold line saying what's playable now ("playable first version" when limits remain); where it is (folder; a hosted link only if you actually published one — an Artifact page can host a single-file web game when the user wants a link); two to four bullets on how to play and the controls; what was verified and what wasn't (human fun, real devices, sound); the cost note; the cover path.

## Optional gameplay trailer

Offer a trailer after the game works. Build it in raea: record real headless gameplay (Playwright video or frame capture of `playtest.mjs` runs, or `raea render` of a raea game with `--input`), then cut a ~15–20 s title → highlights → "Play now" composition in the brand's locked style, with sound from `sound-design`. Inspect the footage and the final video; automated inputs are samples, not proof of a winning run or human acceptance.

## Mandatory multiplayer entry acceptance

(Applies when a room server exists.)

Every multiplayer game joins on load from `new URL(location.href).searchParams.get('room')`, generating a short random room id when missing; never ask the player to type a room code or press Join. The lobby shows the room code, a Copy invite link button and one primary Start button; one player can start. Opening the game joins within five seconds with no click or typing.

## OpenMotion tool → Reel Studio equivalent

| In the references | Do this |
| --- | --- |
| `openmotion_game_create` / `get` / `write_files` / `read_file` | make the game folder from a kit; read/write its files directly |
| `openmotion_game_set_status`, `update_meta`, `publish` | state lines in `design/plan.md`; publishing = packaging per network or an Artifact page, only when asked |
| `openmotion_game_simulate` | `node scripts/simulate.mjs logic.js --scripts reference|idle --players N` |
| `openmotion_game_validate` | the quality-floor and rubric checks + `playtest.mjs` assertions + network packaging limits |
| `openmotion_game_playtest` | `node scripts/playtest.mjs GAME_DIR …` |
| `openmotion_game_capture_cover` | `playtest.mjs … --cover` |
| `openmotion_game_trailer` | the raea trailer above |
| `openmotion_generate_asset` | [media](../media/SKILL.md) with spend approval |

See [provenance and execution boundaries](PROVENANCE.md); the original MIT notice is kept in [LICENSE-HIGGSFIELD](LICENSE-HIGGSFIELD).
