import type { Sketch } from '../../../../../tools/src/figures/sketch.ts';

export default function draw(s: Sketch, t: Record<string,string>) {
  [t.before, t.after].forEach((title, index) => {
    const y = 14 + 154 * index;
    s.panel(8, y, 392, 138);
    s.label(24, y + 30, title, { anchor: 'start', size: 22, bold: true });
    s.rule(22, y + 44, 386, y + 44);
    for (const [row, name] of ['today', 'ready'].entries()) {
      const baseline = y + 80 + 36 * row;
      s.label(25, baseline, name, { mono: true, anchor: 'start', size: 21 });
      const cards = index === 0 ? (row === 0 ? 'T5   T8' : 'T5') : 'T8';
      s.label(171, baseline, cards, { mono: true, anchor: 'start', size: 22 });
    }
  });
  s.label(204, 338, t.scope, { size: 18 });
  return { width: 408, height: 352 };
}
