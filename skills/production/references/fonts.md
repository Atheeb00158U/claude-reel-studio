# Curated font resources

(Ported from OpenMotion. Tools: `production/scripts/prepare_font.py` (catalog, download + verify) and `production/scripts/font_specimen.py` (real-copy comparison). Reel Studio's standing faces live in `_Global library/fonts` and the locked style; the catalog is for open choices.)

Use this catalog when selecting a face and existing brand/template/reference resources leave the choice open. Preserve accepted identity and actual reference lettering. The catalog covers 40 families spanning Simplified/Traditional Chinese, Japanese, Korean, Arabic/Persian, Devanagari and Latin roles; suitability tags are editorial suggestions, not a claim of improved design quality.

## Read candidates, not the whole library

1. List candidates filtered by language and role: `python3 production/scripts/prepare_font.py list --lang en --role title`; inspect only plausible ones with `prepare_font.py show <id>`.
2. A family detail includes `brandFit` (construction traits, suitable conditions and mismatch risks), `readability` (reading role, phone-size risks and adjustments), conditional `pairings`, spacing/locale guidance and pinned file metadata: actual family, weight/style, variable axes, sample glyph coverage, source revision, sizes, SHA-256 and license. Compare candidates with the actual identity and words; suitability is editorial guidance, not a measured legibility score or a substitute for the [phone-size review](typography.md#compose-with-the-real-words).
   A pairing names a possible partner and its role, `when` and `avoidWhen`. One family may be sufficient. Pairing entries are neither required combinations, automatic fallback chains nor permission to replace a brand face. The glyph sample does not establish coverage of every character or regional form.
3. The authoritative JSON is `../fonts/catalog.json` relative to this reference. Filter it with the script rather than loading every detail into the conversation.

For script-sensitive comparisons, set the specimen role’s optional `lang` (for example `ja`, `zh-Hant`, `ar` or `hi`) and `direction` (`ltr`, `rtl` or `auto`). Use `rtl` for Arabic/Persian and inspect joining, punctuation and mixed-script order. Japanese/Traditional Han coverage does not establish Simplified Chinese regional fidelity.

## Prepare only the selected resource

`python3 production/scripts/prepare_font.py <id> [--weight 700] [--dest 03_project/src/media/fonts]` downloads the chosen face and its licence at the pinned upstream commit, checks byte size and SHA-256, caches them under `~/.cache/reel-studio/fonts/<commit>/<id>/` and verifies cached bytes before reuse. With `--dest` it copies font and licence side by side into the project and prints a ready `@font-face` block for raea. It never edits a composition or downloads other families.

The default is 400 when available, otherwise the first upright weight; a variable file may cover several weights; a missing weight fails explicitly. Italics aren't prepared by the catalog. First use needs raw.githubusercontent.com (reachable from the cloud); cached fonts work offline. A failed preparation is not a completed import; choose another resource or report the dependency. Reusable faces also get a copy in `_Global library/fonts` with a README line.

## Compare prepared faces with actual copy

For a consequential open choice or a complaint about font character, use a representative actual phrase from the affected role and compare candidates at equal size, colour and width:

```sh
python3 production/scripts/font_specimen.py --text "<real copy>" --font A.ttf --font B.otf --size 96 --width 1080 --out specimen.png
```

It reports characters each face lacks. Coverage doesn't establish shaping, readability or fit: then validate the chosen treatment on a real raea still at phone size and in its playback window, as described in [Typography](typography.md). For script-sensitive comparisons (Arabic/Persian `rtl`, Devanagari, CJK regional forms) inspect joining, punctuation and mixed-script order on the raea still; Japanese/Traditional Han coverage doesn't establish Simplified Chinese regional fidelity.

## Use the normal project write boundary

Every family named in a composition needs an `@font-face` loaded with `staticFile` (raea 0.1.8 has no `loadFont` export and ignores system font names in SVG `<text>`): put the font in `src/media/fonts/` with its licence beside it, add the block printed by `prepare_font.py`, and render one still to confirm the real face rendered (compare with the specimen). Follow [Typography](typography.md) for real-copy, mixed-language and rendered-face checks.

Full CJK resources preserve later copy editing; they aren't subsets restricted to the current sentence. Distributable packages (templates, the plugin) keep the licence. Font import and technical readiness don't establish aesthetic acceptance.
