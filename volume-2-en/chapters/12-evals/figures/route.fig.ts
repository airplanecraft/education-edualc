import type { Sketch } from '../../../../../tools/src/figures/sketch.ts';
export default function draw(s: Sketch, t: Record<string,string>) {
  s.panel(72, 8, 190, 42);
  s.label(167, 35, t.a, { size: 18 });
  for (const x of [84,250]) {
    s.arrow(x === 84 ? 136 : 198, 54, x, 89);
    s.panel(x - 76, 94, 152, 45);
    s.panel(x - 76, 186, 152, 45);
    s.arrow(x, 143, x, 181);
  }
  s.label(84, 122, t.b, {size:17});
  s.label(250, 122, t.c, {size:17});
  s.label(84, 215, t.e, {size:18});
  s.label(250, 215, t.d, {size:18});
  return { width: 334, height: 242 };
}
