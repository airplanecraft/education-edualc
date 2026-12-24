import type { Sketch } from '../../../../../tools/src/figures/sketch.ts';
export default function draw(s: Sketch, t: Record<string,string>) {
  ['a', 'b', 'c', 'd'].forEach((key, index) => {
    const y = 10 + index * 58;
    s.panel(12, y, 310, 45);
    s.label(167, y + 29, t[key], { size: 18 });
  });
  return { width: 334, height: 244 };
}
