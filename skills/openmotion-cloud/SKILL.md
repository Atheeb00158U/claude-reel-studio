---
name: openmotion-cloud
description: Connects OpenMotion Cloud (app.open-design.ai, Streamable HTTP MCP + OAuth) as an optional source for Reel Studio - its template library and Motion.md shot documents as references, and paid AI media generation through the media skill. Never the engine - every Reel Studio video is built and rendered in raea. Use when asked to "connect OpenMotion", browse OpenMotion templates, read a Motion.md, or when media generation should use the OpenDesign account. Ported from OpenMotion's entry skill.
metadata:
  source: "OpenMotion openmotion (Apache-2.0), scoped for Reel Studio"
---

# OpenMotion Cloud (optional source, never the engine)

OpenMotion is an open-source agentic video studio (github.com/nexu-io/openmotion, Apache-2.0). Reel Studio adopted its skills (director, production, recreate, template-to-video, video-to-template, design, media, game) on top of **raea**. This skill connects the hosted service for the three things Reel Studio still uses it for:

1. **Template library and Motion.md** — browse `https://app.open-design.ai/?templates=1` and the public gallery `https://open-design.ai/templates/`; read a template's Motion.md (shot order, timing, transitions) and its preview as a **reference** for `recreate` / `video-to-template`.
2. **AI media generation** — `openmotion_media_use` / `openmotion_assets_use` with the OpenDesign account or keys saved in OpenMotion, through [media](../media/SKILL.md), only after spend approval.
3. **Reading its workflow guides** through MCP `resources/read` when a ported reference points at one.

Never create, edit, preview or export a Reel Studio video in OpenMotion Studio (`openmotion_create_project`, `openmotion_edit_project`, `openmotion_open_preview`, `openmotion_export_request` are out of scope). Atheeb's decision (Nov 29 2026): raea is always the engine.

## Connect once

1. Check whether `openmotion_*` tools are already available (tool search for `openmotion`). If `openmotion_get_project` works, it's connected — don't reconnect or re-authenticate a working connection.
2. If not connected, the user adds it themselves (Claude can't add connectors from a Cowork session):
   - **Claude desktop / claude.ai:** Settings → Connectors → **Add custom connector** → URL `https://app.open-design.ai/mcp` → Connect → sign in to OpenDesign and click **Allow**.
   - **Claude Code on the Mac:** `claude mcp add --transport http --scope user openmotion 'https://app.open-design.ai/mcp'`, then `claude mcp login openmotion` (or `/mcp` → openmotion → Authenticate). If an old local `stdio` `openmotion` entry exists, remove it first (`claude mcp remove openmotion`).
   - Headless clients only: a Personal Access Token (`om_pat_*`, OpenDesign Settings → Account) as `Authorization: Bearer …` — never pasted into chat or committed.
   Then ask the user to tell you when it's authorised; tools appear in a new conversation if not in this one.
3. Don't install the npm package, clone the repository or start a local OpenMotion Studio/stdio server.
4. Verify with `openmotion_get_project({})` (workspace access) before saying it's connected. Connecting doesn't request a film, an edit, an export or paid generation.

Free and Go OpenDesign plans exclude image/video/speech/music generation; Plus and above include it (see `media/references/setup.md`).

## Using it from Reel Studio

| Intent | Reel Studio entry | What OpenMotion provides |
| --- | --- | --- |
| Original video, narrative, motion or sound design | `director` (+ `producer`) | nothing required |
| Adapt a template | `template-to-video` | an OpenMotion template's Motion.md and preview as reference, rebuilt in raea |
| Recreate a reference video | `recreate` | optional: a matching OpenMotion template's fitted tracks as starting values |
| Turn a reference into a reusable template | `video-to-template` | output is a raea template in `_Global library/templates/` |
| Edits, preview, export | `production` | nothing (raea) |
| Generate an image, video, speech or music asset | `media` | the OpenDesign account / saved provider keys |
| Playable ad or game | `game` | nothing required (raea play / export-game) |

Import into OpenMotion is never needed; a public HTTPS URL or a workspace library asset is how its media tools take inputs (local disk paths aren't supported in its cloud).
