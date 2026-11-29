// Vox kit demo: three 2.5 s beats in the Mixed Media collage look (yellow / navy / off-white paper).
import React from "react";
import { AbsoluteFill, Composition, registerRoot, Sequence } from "raea";
import { Arrow, Bars, Cutout, DrawLine, MarkerCircle, Multiply, Paper, PulseDot, Redaction, Spotlight, Tag, TypeOn, Underline, VoxCamera, voxFonts, WordCaption, VOX } from "./VoxKit";

const B = 75; // frames per beat

const Beat1 = () => <VoxCamera keys={[[0, 540, 900, 1.0], [40, 540, 820, 1.14]]} drift={[0.4, -0.2]}>
  <Paper src="paper_yellow.png" w={1300} h={2200} x={-110} y={-140} />
  <Cutout src="cut_subject.png" x={220} y={420} w={640} at={3} from="pop" rot={-2} />
  <MarkerCircle cx={395} cy={520} rx={150} ry={135} at={22} dur={13} />
  <Tag text="1970" x={660} y={420} at={30} dark={false} />
  <Redaction x={180} y={1250} w={720} h={26} at={44} color={VOX.navy} />
</VoxCamera>;

const Beat2 = () => <VoxCamera keys={[[0, 600, 960, 1.12], [30, 540, 960, 1.0]]} drift={[-0.5, 0]}>
  <Paper src="paper_navy.png" w={1300} h={2200} x={-110} y={-140} />
  <Bars x={150} y={560} w={560} h={560} values={[9, 7.5, 6, 4, 2.2]} at={4} color={VOX.coral} shrinkTo={{ index: 0, value: 1.4, at: 52 }} />
  <DrawLine pts={[[150, 1080], [290, 1010], [430, 900], [570, 760], [710, 520], [860, 380]]} at={18} dur={24} color={VOX.paper} width={9} />
  <Cutout src="cut_print.png" x={620} y={980} w={360} at={30} from="right" rot={4} />
  <Arrow x1={420} y1={1200} x2={600} y2={1080} at={44} color={VOX.yellow} />
</VoxCamera>;

const Beat3 = () => <VoxCamera keys={[[0, 540, 960, 1.0], [45, 540, 900, 1.1]]} drift={[0.3, 0]}>
  <Paper src="paper_offwhite.png" w={1300} h={2200} x={-110} y={-140} />
  <Cutout src="cut_color.png" x={90} y={430} w={290} at={2} from="drop" rot={-3} />
  <Cutout src="cut_print.png" x={395} y={400} w={290} at={6} from="drop" rot={2} />
  <Cutout src="cut_subject.png" x={700} y={470} w={300} at={10} from="drop" rot={-1} />
  <Spotlight cx={540} cy={620} r={190} at={30} dim={0.45} />
  <Underline x={420} y={900} w={250} at={40} />
  <TypeOn text="2 bn" x={360} y={300} size={110} at={20} italic color={VOX.ink} />
  <PulseDot x={850} y={360} at={34} />
</VoxCamera>;

const Demo = () => <AbsoluteFill style={{ background: "#000" }}>
  <style>{voxFonts}</style>
  <Sequence from={0} durationInFrames={B}><Beat1 /></Sequence>
  <Sequence from={B} durationInFrames={B}><Beat2 /></Sequence>
  <Sequence from={2 * B} durationInFrames={B}><Beat3 /></Sequence>
  <WordCaption words={[{ t: 4, text: "Every" }, { t: 14, text: "day," }, { t: 24, text: "we" }, { t: 30, text: "throw" }, { t: 38, text: "away", hl: "yellow" },
    { t: 80, text: "shipping" }, { t: 92, text: "got" }, { t: 100, text: "cheaper", hl: "yellow" }, { t: 155, text: "two billion", hl: "dark" }, { t: 175, text: "people" }, { t: 190, text: "fed." }]} y={1330} />
</AbsoluteFill>;

registerRoot(() => <Composition id="VoxDemo" component={Demo} durationInFrames={3 * B} fps={30} width={1080} height={1920} />);
