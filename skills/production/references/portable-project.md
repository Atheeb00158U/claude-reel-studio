# Portable raea template project

(Ported from OpenMotion's "Portable HyperFrames template project", rewritten for raea.)

The deliverable is a self-contained raea project: editable TSX and the assets needed to render it. It must render after unpacking in a different directory, without the creator's local paths, the `_Global library` or a provider connection.

A useful layout:

```text
<template-id>/
  src/
    Video.tsx            registerRoot + compositions
    components/          only what this template uses (copied from raea_kit, not imported from it)
    data/                copy, timings, palette, slots (the editable surface)
    media/               fonts (+ licences), images, footage, music the template needs
  TEMPLATE.md
  preview.mp4
  cover.jpg
```

`src/Video.tsx` is the content authority; `src/data/` holds the declared editable surface (copy, colours, durations, media slots). Bundle fonts and media the project actually needs with project-relative `staticFile` paths. Don't package caches, `node_modules`, frame dumps, measurement files or agent notes (`AGENTS.md`/`CLAUDE.md` from `raea init`). Keep the folder to what renders the video plus `TEMPLATE.md`, `preview.mp4` and the cover. Don't re-encode `preview.mp4` to shrink it: it's the finished video for unchanged reuse. Store an extracted soundtrack as AAC (`.m4a`) by default; if a decoded timing check shows the encoding shifts at a trim point, use FLAC and record the trade-off.

For a distributable package, use fonts and assets with documented redistribution permission and include their licence files. A locally installed system font isn't evidence of permission. Prefer open-licensed fonts (the [curated catalog](fonts.md), SIL OFL) bundled with their licence. If permission is unconfirmed, replace it and regenerate affected previews, or mark the template local-only with the unresolved dependency. Footage and music follow the rights mode: a template meant for ads carries only copyright-free media (`footage-research/references/rights-and-quality.md`).

Include a preview MP4 rendered from the delivered source and a representative cover. `TEMPLATE.md` is the single hand-off note for the next agent: the entry file and composition id, the raea version it was tested with, the exact tested render command, what to change (data field or source/asset and its layout/timing dependencies), differences from the reference, the rebuild record (observations, named objects, choices) and check results. Organise it by meaningful objects or systems, not every decorative fragment. It isn't a content schema or an editing whitelist; update or remove stale data fields after source edits.

Save the template folder and a same-named ZIP in `Claude video work/_Global library/templates/` (and list it in that folder's README); the ZIP is the single delivery unit. Save the original-versus-template comparison video next to the ZIP as `<template-id>-comparison.mp4`, outside the package: it shows the reference footage, which must not be redistributed. Keep comparison videos, screenshots, check data, frame dumps and intermediate renders out of the package.

## Import a native ZIP into Studio

(No Studio in Reel Studio.) To use a template: unzip it into a new video's `03_project/`, render one still to confirm it loads (`raea render src/Video.tsx --frame 0 -o check.png`), then adapt per `template-to-video`. On the Mac, a raea workspace can adopt the folder (`raea workspace adopt DIR` / `raea project new`) so it shows in the raea app.
