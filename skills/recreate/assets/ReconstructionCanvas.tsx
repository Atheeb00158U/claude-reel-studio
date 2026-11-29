// raea wrapper for OpenMotion's reconstruction helpers (assets/reconstruction.js, Apache-2.0).
// Tested in raea 0.1.8 (Nov 29 2026): createTextureLayer (scrolling atlas, edge fades) and
// createParticleField (sprite breakup with release mask) both render correctly.
//
// raea specifics that make it work:
//  - images must be data: URLs (make them with recreate/scripts/embed_image.py -> NAME.gen.ts),
//    created with an explicit size: new Image(width, height). A staticFile URL never fires load.
//  - document only exists once rendering starts, so layers are created lazily on first draw.
//  - draw through a <canvas ref={callback}>; the callback runs every frame with the frame's time.
//
// Usage:
//   import "./reconstruction.js";
//   import panel from "./media/panel.gen";            // { src, width, height }
//   const layer = lazyLayer(() => R().createTextureLayer({ image: img(panel), box: [...], motion: [...] }));
//   <ReconstructionCanvas width={1080} height={1920} draw={(ctx, t) => layer().draw(ctx, t, 1)} />
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from "raea";

export type Embedded = { src: string; width: number; height: number };

export const R = (): any => (globalThis as any).OpenMotionReconstruction;

/** An Image raea can draw on a canvas: data: URL + explicit size. */
export function img(e: Embedded): any {
  const i: any = new (globalThis as any).Image(e.width, e.height);
  i.src = e.src;
  return i;
}

/** Create a layer/field once, on first use (after raea has a document). */
export function lazyLayer<T>(make: () => T): () => T {
  let v: T | null = null;
  return () => (v ??= make());
}

/** A full-frame canvas redrawn every frame. draw(ctx, seconds) must derive everything from time. */
export function ReconstructionCanvas(props: {
  width?: number;
  height?: number;
  background?: string;
  draw: (ctx: any, seconds: number) => void;
}) {
  const frame = useCurrentFrame();
  const { fps, width, height } = useVideoConfig();
  const w = props.width ?? width;
  const h = props.height ?? height;
  const t = frame / fps;
  const paint = (c: any) => {
    if (!c) return;
    const ctx = c.getContext("2d");
    ctx.save();
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    ctx.clearRect(0, 0, w, h);
    if (props.background) {
      ctx.fillStyle = props.background;
      ctx.fillRect(0, 0, w, h);
    }
    ctx.restore();
    props.draw(ctx, t);
  };
  return (
    <AbsoluteFill>
      <canvas ref={paint} width={w} height={h} style={{ width: w, height: h }} />
    </AbsoluteFill>
  );
}
