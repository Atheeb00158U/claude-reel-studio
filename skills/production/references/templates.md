# Template catalog capabilities

(Ported from OpenMotion's "Native template catalog capabilities", rewired to Reel Studio. Anchors kept.)

Shared catalog reference; read when the selected route needs templates. It doesn't restart intake or require original productions to choose a template. Reuse an already selected id and scope.

Reel Studio has three template sources:

1. **raea templates** — portable raea projects in `Claude video work/_Global library/templates/<id>/` (made by `video-to-template`; `TEMPLATE.md`, `preview.mp4`, cover). Directly editable: adapt with `template-to-video`.
2. **Reel Studio styles** — `_Global library/styles/` (`style-library`). A style is a look and rule set, not a shot structure; it's locked into every video regardless of template.
3. **OpenMotion Cloud catalog** — via `openmotion-cloud` (optional; needs the user's OpenMotion login). Its templates are HyperFrames projects with a Motion.md; in Reel Studio they're **references**: read the Motion.md and watch the preview, then rebuild in raea with `recreate` (for this film) or `video-to-template` (to keep a reusable raea template). Never render or export through OpenMotion.

Creating a reusable template from a video is a separate `video-to-template` task, chosen only for that deliverable.

## Browsing and recommendations

A request to browse, compare or recommend templates is a discovery task, not permission to create.

1. List `_Global library/templates/` (each `TEMPLATE.md` head + cover) and, if the user wants OpenMotion's catalog and it's connected, its template library link and the curated cards.
2. Show the user a labelled contact sheet of covers (or the `preview.mp4`s) with `SendUserFile`; give the real OpenMotion library URL when browsing there.
3. Usually suggest two or three relevant choices with accurate names, verified duration/shape and brief reasons; offer one if only one fits; never invent or pad. Say which are editable raea templates and which are reference-only (OpenMotion).
4. Browsing changes nothing: don't create a video folder, copy template source, acquire production assets or render until the user picks one.

## Continue an authored guide example

When the user chooses an exact template id or pastes a guide/prompt naming one, keep that exact scope: read its `TEMPLATE.md` (or the OpenMotion Motion.md), create the video folder from it and continue; an unsupported or missing id fails rather than substituting a different example.

## Selected template creation

For a raea template: copy `_Global library/templates/<id>/` into the new video's `03_project/`, keep its `TEMPLATE.md` notes, lock the chosen style, then adapt per `template-to-video`. For an OpenMotion reference: obtain its preview video and Motion.md, then rebuild per `recreate`. Don't place the unchanged reference video on a track and call it a recreation.

Only when a template choice remains unresolved, offer two or three relevant options, preferably with the user's actual material: id/name, opening, shot sequence, duration, asset needs, visual difference and trade-off. The recommendation is advisory until the user selects it or delegates the choice.

## Accepted template selection

A "yes / that one" after one named recommendation accepts that exact id; a number, name or card selects that card; only a generic agreement to several equal choices needs clarification. Browsing, playing or copying a card doesn't authorise creation. Carry the accepted id, source and requirements until the user changes the selection. A reference-only source requires recreation, not a different template.

## First-run delivery

On the first successful delivery from a template, the reply is one concise completion sentence (folder + file name) and, if the user hasn't already said what's next, one natural sentence offering the three ways to start the next video: pick a template or saved style, send a reference to recreate, or describe an original. If the project failed to render or a requested export failed, keep the editable project and report the concrete failure without a success sentence.
