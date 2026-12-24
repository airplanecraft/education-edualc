import type { Sketch } from '../../../../../tools/src/figures/sketch.ts';

export default function draw(s: Sketch, t: Record<string,string>) {
  const commands = ['/diff', '/reject', '/propose', '/diff', '/approve', '/verify', '/approve-tests'];
  commands.forEach((command, i) => {
    const y = 36 + 54 * i;
    if (i < commands.length - 1) s.rule(20, y, 20, y + 54);
    s.checkpoint(20, y);
    s.label(40, y + 6, command, { mono: true, anchor: 'start', size: 19 });
    s.label(224, y + 6, t['step' + i], { anchor: 'start', size: 20, bold: i === 4, color: i === 4 ? '#c2410c' : '#1f2328' });
  });
  return { width: 434, height: 388 };
}
