import type { Sketch } from '../../../../../tools/src/figures/sketch.ts';
export default function draw(s: Sketch, t: Record<string,string>) {
  ['a','b','c'].forEach((key, index) => {
    const top = 8 + index * 63;
    s.panel(8, top, 400, 50);
    s.label(208, top + 32, t[key], { size: 20 });
  });
  return {width: 416, height: 194};
}
