---
name: design
description: Creates, revises and exports HTML design deliverables that sit around Reel Studio videos - interactive web/app prototypes, 16:9 slide decks with speaker notes, print-ready documents, website clones from real references, data-driven live artifacts, WebGL scenes, plus reel covers, thumbnails and storyboard boards - previewed at desktop/tablet/mobile sizes and exported to HTML, PDF, PNG or (via the pptx skill) PPTX; HTML pages can also be rendered into stills or motion with raea. Use for a prototype, a pitch deck for a video, a cover/thumbnail, a website clone or a live artifact. Ported from OpenMotion's Design Studio skill.
metadata:
  source: "OpenMotion openmotion-design (Apache-2.0), rewired to Reel Studio"
---

# Design

(Ported from OpenMotion `openmotion-design`. OpenMotion ran these in its cloud Design Studio; in Reel Studio they're authored as files and previewed and exported locally. If the user explicitly wants OpenMotion's Design Studio and `openmotion-cloud` is connected, its `openmotion_design_catalog / _project / _edit / _comments` tools can be used as written in the references — but it's never required.)

Before building, check the session's artifact types: when the Artifact tool lists a fitting type (Design, Slides, Docs, Dashboard), the system's routing rules for typed artifacts come first; this skill covers what those don't, and the HTML craft in its references applies either way.

## Scenarios

| Scenario | Deliver | Guide |
| --- | --- | --- |
| `prototype` | Responsive interactive HTML (`index.html`) | [scenarios](references/scenarios.md#prototype) |
| `deck` | Single-file 1920×1080 HTML slide deck with the deck host protocol and speaker notes | [scenarios](references/scenarios.md#slide-deck) |
| `document` | Print-ready semantic HTML (`@media print`) exportable to PDF | [scenarios](references/scenarios.md#document) |
| `web-clone` | Functional responsive HTML rebuild from observed references | [scenarios](references/scenarios.md#website-clone) |
| `live-artifact` | `data.json`-driven dashboard with escaped rendering | [scenarios](references/scenarios.md#live-artifact) |
| `webgl` | Real-time WebGL2 canvas with DPR cap and resize/visibility lifecycle | [scenarios](references/scenarios.md#webgl) |
| `cover` (Reel Studio) | Reel cover / YouTube thumbnail / LinkedIn card in the video's locked style, from a real frame of the render | follow the locked style's type and grade; export PNG at the platform size |

Editable motion films go to the video skills (`producer` → `director`); standalone generated media to [media](../media/SKILL.md).

## Core workflow

1. **Resources:** start from the brand kit (`_Global library/brand/<brand>/`, `raea brand DOMAIN` on the Mac), the locked style's `STYLE.md`, and the [design-system guidance](references/systems.md) (`DESIGN.md` + `tokens.css`).
2. **Create or inspect the project:** a folder in the cloud workspace (or beside the video in `Claude video work/<video>/design/`), `index.html` + `assets/`.
3. **Read before editing:** read existing files before changing them; edit in place.
4. **Version every write:** keep `v1/`, `v2/` snapshots or git commits so versions can be compared.
5. **Present:** screenshot with Playwright at Desktop (1440 wide), Tablet (820×1180) and Mobile (390×844) and send the sheet; publish as an artifact when it will be revisited or shared (system rules); deliver files with `SendUserFile` and into the connected folder.
6. **Iterate from annotations:** treat the user's notes as [annotations](references/iterate.md): one change per note, re-screenshot the affected view.
7. **Export** per [export](references/export.md): standalone HTML, ZIP, PDF (Playwright `page.pdf`), PNG (screenshot), PPTX (the `pptx` skill), or motion/stills from the HTML with raea (`raea render PAGE.html -o out.mp4|out.png`).

## Reference guides

- [Scenarios and deck protocol](references/scenarios.md)
- [Iterating from user annotations](references/iterate.md)
- [Export and Open Design round-trip import](references/export.md)
- [Using design systems and craft guides](references/systems.md)
- [Shared material policy](../production/references/materials.md) (when generating or sourcing images)
- [Shared edit workflow](../production/references/edit.md)
