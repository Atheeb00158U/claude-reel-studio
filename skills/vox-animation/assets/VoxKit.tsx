// Reel Studio Vox kit (raea 0.1.8): the Vox mixed-media collage look built in code.
// Paper fields, archival cutouts (make them with scripts/vox_assets.py), marker circles and underlines that draw
// themselves, arrows, redaction/highlight bars, growing bars, self-drawing lines and routes, spotlight, scale
// multiplication, serif word captions with a yellow key-word box, and the Vox camera (fast start, long soft settle,
// constant drift, optional animation on twos).
// Media in src/media/: paper_*.png, cut_*.png, texgyretermes-*.otf (Times stand-in), Inter-Bold.otf.
import React from "react";
import { AbsoluteFill, Easing, Img, interpolate, staticFile, useCurrentFrame } from "raea";

export const VOX = {
  yellow: "#F2C14E", paper: "#F1ECE2", navy: "#1D2B4A", coral: "#E8604C", ink: "#151515", marker: "#E23B2E",
  hl: "#F6E23B", grey: "#3A3A3A",
};
export const voxFonts = `
@font-face{font-family:VoxSerif;src:url(${staticFile("texgyretermes-regular.otf")})}
@font-face{font-family:VoxSerifB;src:url(${staticFile("texgyretermes-bold.otf")})}
@font-face{font-family:VoxSerifI;src:url(${staticFile("texgyretermes-italic.otf")})}
@font-face{font-family:VoxSans;src:url(${staticFile("Inter-Bold.otf")})}`;

const clamp = { extrapolateLeft: "clamp" as const, extrapolateRight: "clamp" as const };
export const E = {
  pop: Easing.bezier(0.34, 1.56, 0.64, 1),          // entrances with overshoot
  out: Easing.out(Easing.cubic),
  draw: Easing.bezier(0.45, 0, 0.2, 1),             // marker strokes: a confident single stroke
  voxMove: Easing.bezier(0.3, 0, 0.0, 1),           // short acceleration, long soft settle (bible-vox-still-motion)
};
export const r01 = (fr: number, a: number, d: number, e = E.out) => interpolate(fr, [a, a + Math.max(d, 1)], [0, 1], { ...clamp, easing: e });
const abs: React.CSSProperties = { position: "absolute" };

/** Hold every n frames (animation on twos/threes): a hand-made feel. Pass 1 to disable. */
export const useStepFrame = (n = 1) => { const f = useCurrentFrame(); return n > 1 ? f - (f % n) : f; };

// ---------- camera ----------
export type CamKey = [frame: number, x: number, y: number, zoom: number];
/** (x, y) = the world point centred in the view. Moves ease with E.voxMove; between keys the view keeps drifting. */
export const VoxCamera = ({ keys, drift = [0.6, -0.25], step = 1, w = 1080, h = 1920, children }:
  { keys: CamKey[]; drift?: [number, number]; step?: number; w?: number; h?: number; children: React.ReactNode }) => {
  const fr = useStepFrame(step);
  const ks: CamKey[] = []; for (const k of keys) { const p = ks.length ? ks[ks.length - 1][0] : -1e9; ks.push([Math.max(k[0], p + 1), k[1], k[2], k[3]]); }
  const fs = ks.map((k) => k[0]);
  const g = (i: number) => ks.length > 1 ? interpolate(fr, fs, ks.map((k) => k[i]), { ...clamp, easing: E.voxMove }) : ks[0][i];
  const x = g(1) + drift[0] * fr, y = g(2) + drift[1] * fr, z = g(3);
  return <div style={{ ...abs, left: 0, top: 0, width: w, height: h, overflow: "hidden" }}>
    <div style={{ ...abs, left: 0, top: 0, transformOrigin: "0 0", transform: `translate(${w / 2 - x * z}px, ${h / 2 - y * z}px) scale(${z})` }}>{children}</div>
  </div>;
};

// ---------- paper ----------
export const Paper = ({ src, w = 1080, h = 1920, x = 0, y = 0 }: { src: string; w?: number; h?: number; x?: number; y?: number }) =>
  <Img src={staticFile(src)} style={{ ...abs, left: x, top: y, width: w, height: h }} />;

// ---------- cutout: pops or slides in, settles with a little overshoot, keeps a slow float ----------
export const Cutout = ({ src, x, y, w, at, from = "pop", rot = 0, shadow = 0.35, float = 0.25, step = 1 }:
  { src: string; x: number; y: number; w: number; at: number; from?: "pop" | "left" | "right" | "bottom" | "top" | "drop"; rot?: number; shadow?: number; float?: number; step?: number }) => {
  const fr = useStepFrame(step);
  const p = r01(fr, at, 9, E.pop);
  const vis = fr >= at;
  let tx = 0, ty = 0, s = 1;
  if (from === "pop") s = 0.82 + 0.18 * p;
  else if (from === "drop") { ty = -120 * (1 - p); s = 1.08 - 0.08 * p; }
  else { const d = 900 * (1 - r01(fr, at, 11, E.out)); tx = from === "left" ? -d : from === "right" ? d : 0; ty = from === "bottom" ? d : from === "top" ? -d : 0; }
  const fl = Math.sin((fr - at) / 40) * 6 * float;
  return vis ? <Img src={staticFile(src)} style={{ ...abs, left: x, top: y, width: w, transformOrigin: "50% 60%",
    transform: `translate(${tx}px, ${ty + fl}px) rotate(${rot + fl * 0.15}deg) scale(${s})`,
    filter: `drop-shadow(0px 14px 18px rgba(0,0,0,${shadow}))` }} /> : null;
};

// ---------- hand-drawn marks (paths drawn by growing a clip; strokeDashoffset also works but clip is engine-proof) ----------
const wobbleEllipse = (cx: number, cy: number, rx: number, ry: number, seed = 1, turns = 1.12) => {
  const pts: string[] = []; const n = 90;
  for (let i = 0; i <= n; i++) {
    const t = (i / n) * Math.PI * 2 * turns - 0.6;
    const k = 1 + 0.035 * Math.sin(t * 3 + seed) + 0.02 * Math.sin(t * 7 + seed * 2) + (i / n) * 0.05;
    pts.push(`${(cx + Math.cos(t) * rx * k).toFixed(1)},${(cy + Math.sin(t) * ry * k).toFixed(1)}`);
  }
  return "M" + pts.join(" L");
};
const pathLen = (d: string) => { const p = d.slice(1).split(" L").map((s) => s.split(",").map(Number)); let L = 0; for (let i = 1; i < p.length; i++) L += Math.hypot(p[i][0] - p[i - 1][0], p[i][1] - p[i - 1][1]); return L; };

export const MarkerCircle = ({ cx, cy, rx, ry, at, dur = 14, color = VOX.marker, width = 9, seed = 2 }:
  { cx: number; cy: number; rx: number; ry: number; at: number; dur?: number; color?: string; width?: number; seed?: number }) => {
  const fr = useCurrentFrame(); const p = r01(fr, at, dur, E.draw);
  if (fr < at) return null;
  const d = wobbleEllipse(cx, cy, rx, ry, seed); const L = pathLen(d);
  return <svg style={{ ...abs, left: 0, top: 0 }} width={cx + rx * 1.4} height={cy + ry * 1.4}>
    <path d={d} fill="none" stroke={color} strokeWidth={width} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={`${L} ${L}`} strokeDashoffset={L * (1 - p)} />
  </svg>;
};

export const Underline = ({ x, y, w, at, dur = 9, color = VOX.marker, width = 8 }: { x: number; y: number; w: number; at: number; dur?: number; color?: string; width?: number }) => {
  const fr = useCurrentFrame(); const p = r01(fr, at, dur, E.draw);
  if (fr < at) return null;
  const d = `M${x},${y + 4} Q${x + w * 0.5},${y - 6} ${x + w},${y + 2}`;
  return <svg style={{ ...abs, left: 0, top: 0 }} width={x + w + 20} height={y + 30}>
    <path d={d} fill="none" stroke={color} strokeWidth={width} strokeLinecap="round" strokeDasharray={`${w * 1.1} ${w * 1.1}`} strokeDashoffset={w * 1.1 * (1 - p)} />
  </svg>;
};

export const Arrow = ({ x1, y1, x2, y2, at, dur = 10, color = VOX.ink, width = 7 }: { x1: number; y1: number; x2: number; y2: number; at: number; dur?: number; color?: string; width?: number }) => {
  const fr = useCurrentFrame(); const p = r01(fr, at, dur, E.draw);
  if (fr < at) return null;
  const mx = (x1 + x2) / 2 + (y2 - y1) * 0.18, my = (y1 + y2) / 2 - (x2 - x1) * 0.18;
  const d = `M${x1},${y1} Q${mx},${my} ${x2},${y2}`; const L = Math.hypot(x2 - x1, y2 - y1) * 1.15;
  const a = Math.atan2(y2 - my, x2 - mx), hl = 34, head = r01(fr, at + dur - 2, 4);
  return <svg style={{ ...abs, left: 0, top: 0 }} width={Math.max(x1, x2) + 80} height={Math.max(y1, y2) + 80}>
    <path d={d} fill="none" stroke={color} strokeWidth={width} strokeLinecap="round" strokeDasharray={`${L} ${L}`} strokeDashoffset={L * (1 - p)} />
    <path d={`M${x2 - hl * Math.cos(a - 0.45)},${y2 - hl * Math.sin(a - 0.45)} L${x2},${y2} L${x2 - hl * Math.cos(a + 0.45)},${y2 - hl * Math.sin(a + 0.45)}`}
      fill="none" stroke={color} strokeWidth={width} strokeLinecap="round" strokeLinejoin="round" opacity={head} />
  </svg>;
};

// ---------- blocks and data ----------
export const Redaction = ({ x, y, w, h, at, dur = 7, color = VOX.ink, fromRight = false }: { x: number; y: number; w: number; h: number; at: number; dur?: number; color?: string; fromRight?: boolean }) => {
  const fr = useCurrentFrame(); const p = r01(fr, at, dur, E.out);
  return fr < at ? null : <div style={{ ...abs, left: fromRight ? x + w * (1 - p) : x, top: y, width: w * p, height: h, background: color }} />;
};

export const Bars = ({ x, y, w, h, values, at, stagger = 3, dur = 12, color = VOX.coral, gap = 0.28, shrinkTo }:
  { x: number; y: number; w: number; h: number; values: number[]; at: number; stagger?: number; dur?: number; color?: string; gap?: number; shrinkTo?: { index: number; value: number; at: number } }) => {
  const fr = useCurrentFrame(); const n = values.length; const bw = w / (n + (n - 1) * gap); const mx = Math.max(...values);
  return <>{values.map((v, i) => {
    let val = v * r01(fr, at + i * stagger, dur, E.pop);
    if (shrinkTo && shrinkTo.index === i) val = interpolate(fr, [shrinkTo.at, shrinkTo.at + 10], [val, shrinkTo.value], { ...clamp, easing: E.out });
    const bh = (val / mx) * h;
    return <div key={i} style={{ ...abs, left: x + i * bw * (1 + gap), top: y + h - bh, width: bw, height: Math.max(0, bh), background: color, boxShadow: "0 8px 0 rgba(0,0,0,.12)" }} />;
  })}</>;
};

/** A polyline that draws itself (line charts, routes). dashed=true for routes. */
export const DrawLine = ({ pts, at, dur = 20, color = VOX.ink, width = 8, dashed = false, dot = true }:
  { pts: [number, number][]; at: number; dur?: number; color?: string; width?: number; dashed?: boolean; dot?: boolean }) => {
  const fr = useCurrentFrame(); if (fr < at) return null;
  const p = r01(fr, at, dur, E.draw);
  let L = 0; const seg = pts.slice(1).map((q, i) => { const l = Math.hypot(q[0] - pts[i][0], q[1] - pts[i][1]); L += l; return l; });
  let left = L * p; const shown: [number, number][] = [pts[0]];
  for (let i = 0; i < seg.length && left > 0; i++) { const t = Math.min(1, left / seg[i]); shown.push([pts[i][0] + (pts[i + 1][0] - pts[i][0]) * t, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * t]); left -= seg[i]; }
  const d = "M" + shown.map((q) => q.join(",")).join(" L"); const tip = shown[shown.length - 1];
  const W = Math.max(...pts.map((q) => q[0])) + 60, H = Math.max(...pts.map((q) => q[1])) + 60;
  return <svg style={{ ...abs, left: 0, top: 0 }} width={W} height={H}>
    <path d={d} fill="none" stroke={color} strokeWidth={width} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={dashed ? `${width * 2.2} ${width * 1.6}` : undefined} />
    {dot && <circle cx={tip[0]} cy={tip[1]} r={width * 1.5} fill={color} />}
  </svg>;
};

export const PulseDot = ({ x, y, at, color = VOX.coral, r = 16 }: { x: number; y: number; at: number; color?: string; r?: number }) => {
  const fr = useCurrentFrame(); if (fr < at) return null;
  const s = r01(fr, at, 7, E.pop), ring = ((fr - at) % 30) / 30;
  return <><div style={{ ...abs, left: x - r * 2.6 * ring, top: y - r * 2.6 * ring, width: r * 5.2 * ring, height: r * 5.2 * ring, borderRadius: "50%", border: `4px solid ${color}`, opacity: 1 - ring }} />
    <div style={{ ...abs, left: x - r * s, top: y - r * s, width: 2 * r * s, height: 2 * r * s, borderRadius: "50%", background: color }} /></>;
};

/** Dim everything except a circle (isolate one cutout). */
export const Spotlight = ({ cx, cy, r, at, dim = 0.62, w = 1080, h = 1920 }: { cx: number; cy: number; r: number; at: number; dim?: number; w?: number; h?: number }) => {
  const fr = useCurrentFrame(); const p = r01(fr, at, 10, E.out);
  return fr < at ? null : <div style={{ ...abs, left: 0, top: 0, width: w, height: h, background: `radial-gradient(circle at ${cx}px ${cy}px, rgba(0,0,0,0) ${r}px, rgba(0,0,0,${dim * p}) ${r + 40}px)` }} />;
};

/** One object multiplying into rows (scale comparisons). */
export const Multiply = ({ src, x, y, size, cols, count, at, stagger = 1.5 }: { src: string; x: number; y: number; size: number; cols: number; count: number; at: number; stagger?: number }) => {
  const fr = useCurrentFrame();
  return <>{Array.from({ length: count }, (_, i) => { const a = at + i * stagger; if (fr < a) return null; const s = r01(fr, a, 6, E.pop);
    return <Img key={i} src={staticFile(src)} style={{ ...abs, left: x + (i % cols) * size * 1.08, top: y + Math.floor(i / cols) * size * 1.08, width: size, transform: `scale(${s})` }} />; })}</>;
};

// ---------- typography (bible-vox-still-motion): small serif words, yellow box on the key word ----------
export type VoxWord = { t: number; text: string; hl?: "yellow" | "dark" };
export const WordCaption = ({ words, x = 540, y = 1180, size = 64, color = "#fff" }: { words: VoxWord[]; x?: number; y?: number; size?: number; color?: string }) => {
  const fr = useCurrentFrame(); let cur: VoxWord | null = null;
  for (const w of words) if (fr >= w.t) cur = w;
  if (!cur) return null;
  const pop = r01(fr, cur.t, 4, E.pop);
  const box = cur.hl === "yellow" ? { background: VOX.hl, color: "#111", textShadow: "none" } : cur.hl === "dark" ? { background: "#2B2B2B", color: "#fff", textShadow: "none" } : {};
  return <div style={{ ...abs, left: 0, top: y, width: 1080, display: "flex", justifyContent: "center", transform: `translateX(${x - 540}px)` }}>
    <span style={{ fontFamily: "VoxSerif", fontSize: size, color, padding: cur.hl ? "2px 16px 6px" : 0, textShadow: "0 2px 10px rgba(0,0,0,.45)", transform: `scale(${0.9 + 0.1 * pop})`, display: "inline-block", ...box }}>{cur.text}</span>
  </div>;
};

/** Big serif title or figure typed on letter by letter (years, money, "What if I told you?"). */
export const TypeOn = ({ text, x, y, size, at, cps = 1.2, font = "VoxSerifB", color = VOX.ink, italic = false }: { text: string; x: number; y: number; size: number; at: number; cps?: number; font?: string; color?: string; italic?: boolean }) => {
  const fr = useCurrentFrame(); if (fr < at) return null;
  const n = Math.min(text.length, Math.floor((fr - at) * cps) + 1);
  return <div style={{ ...abs, left: x, top: y, fontFamily: italic ? "VoxSerifI" : font, fontSize: size, color, whiteSpace: "pre", lineHeight: 1 }}>{text.slice(0, n)}</div>;
};

/** Small mono-style tag (PARIS, CARTIER) on a dark or yellow chip. */
export const Tag = ({ text, x, y, at, dark = true }: { text: string; x: number; y: number; at: number; dark?: boolean }) => {
  const fr = useCurrentFrame(); if (fr < at) return null; const s = r01(fr, at, 6, E.pop);
  return <div style={{ ...abs, left: x, top: y, padding: "6px 14px", background: dark ? "#1E1E1E" : VOX.hl, color: dark ? "#fff" : "#111", fontFamily: "VoxSans", fontSize: 30, letterSpacing: 2, transform: `scale(${s})`, transformOrigin: "0 50%" }}>{text}</div>;
};
