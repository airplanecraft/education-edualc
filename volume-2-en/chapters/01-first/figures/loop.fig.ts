import type { Sketch } from '../../../../../tools/src/figures/sketch.ts';

export default function draw(s: Sketch, t: Record<string,string>) {
  const rows = ['task', 'model', 'read', 'review', 'write', 'test'];
  rows.forEach((key, i) => {
    const y = 12 + 62 * i;
    s.panel(36, y, 364, 42);
    s.label(218, y + 28, t[key], { size: 20, bold: key === 'write', color: key === 'write' ? '#c2410c' : '#1f2328' });
    if (i < 5 && key !== 'read') s.arrow(196, y + 43, 196, y + 59);
  });
  s.link(401, 157, 421, 157, { head: false });
  s.link(421, 157, 421, 95, { head: false });
  s.link(421, 95, 401, 95);
  s.rule(35, 105, 22, 105);
  s.rule(22, 105, 22, 219);
  s.arrow(22, 219, 35, 219);
  s.link(35, 343, 6, 343, { head: false });
  s.link(6, 343, 6, 85, {head:false});
  s.link(6, 85, 35, 85);
  s.label(205, 391, t.reply, { size: 19, color: '#526d82' });
  s.rule(16,405,405,405);
  s.label(211,431,t.later,{size:17,color:'#526d82'});
  s.label(211,454,t.end,{size:17,color:'#526d82'});
  return { width: 432, height: 467 };
}
