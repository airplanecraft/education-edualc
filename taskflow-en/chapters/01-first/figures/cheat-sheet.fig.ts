import type { Sketch } from '../../../../../tools/src/figures/sketch.ts';

export default function draw(s: Sketch, t: Record<string, string>) {
  s.panel(12, 8, 530, 90);
  s.label(30, 39, t.code0, { mono: true, anchor: 'start', size: 21, color: '#213854' });
  s.label(30, 74, t.note0, { anchor: 'start', size: 18, color: '#16756b' });
  s.arrow(275, 98, 275, 113);
  s.panel(12, 114, 530, 90);
  s.label(30, 145, t.code1, { mono: true, anchor: 'start', size: 21, color: '#213854' });
  s.label(30, 180, t.note1, { anchor: 'start', size: 18, color: '#16756b' });
  s.arrow(275, 204, 275, 219);
  s.panel(12, 220, 530, 90);
  s.label(30, 251, t.code2, { mono: true, anchor: 'start', size: 21, color: '#213854' });
  s.label(30, 286, t.note2, { anchor: 'start', size: 18, color: '#16756b' });
  return { width: 556, height: 318 };
}
