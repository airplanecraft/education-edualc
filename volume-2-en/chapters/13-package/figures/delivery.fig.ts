import type { Sketch } from '../../../../../tools/src/figures/sketch.ts';
export default function draw(s: Sketch, t: Record<string, string>) {
  ['a', 'b', 'c'].forEach((key, row) => {
    const y = 10 + row * 65;
    s.panel(12, y, 365, 50);
    s.label(194, y + 32, t[key], { size: 18 });
  });
  return { width: 392, height: 200 };
}
