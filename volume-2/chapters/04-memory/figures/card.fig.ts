import type { Sketch } from '../../../../../tools/src/figures/sketch.ts';

export default function draw(s: Sketch, t: Record<string,string>) {
  for (const [index, keys] of [['a','b','c'], ['d','e','f']].entries()) {
    const y = 12 + index * 142;
    s.panel(12, y, 388, 126);
    s.label(28, y + 30, t[keys[0]], { anchor: 'start', bold: true, size: 22 });
    s.rule(24, y + 41, 386, y + 41);
    s.label(28, y + 72, t[keys[1]], { anchor: 'start', size: 20 });
    s.label(28, y + 104, t[keys[2]], { anchor: 'start', size: 20 });
  }
  return { width: 412, height: 292 };
}
