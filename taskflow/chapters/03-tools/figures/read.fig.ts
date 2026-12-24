import { type Sketch } from '../../../../../tools/src/figures/sketch.ts';
export default function draw(s: Sketch, t: Record<string,string>) {
  s.label(213, 32, t.title, {bold:true, size:22, color:'#213854'});
  s.panel(20, 60, 180, 64);
  s.label(110, 83, t.a, {size:16, color:'#213854'});
  s.label(110, 109, t.b, {size:17, color:'#16756b'});
  s.panel(230, 152, 180, 64);
  s.label(320, 175, t.c, {size:16, color:'#213854'});
  s.label(320, 201, t.d, {size:17, color:'#16756b'});
  s.panel(20, 252, 180, 64);
  s.label(110, 275, t.e, {size:16, color:'#213854'});
  s.label(110, 301, t.f, {size:17, color:'#16756b'});
  s.panel(230, 252, 180, 64);
  s.label(320, 275, t.g, {size:16, color:'#213854'});
  s.label(320, 301, t.h, {size:17, color:'#16756b'});
  s.arrow(110, 122, 320, 154);
  s.arrow(320, 218, 122, 253);
  s.arrow(320, 218, 330, 253);
  s.panel(20, 152, 180, 64);
  s.label(110, 175, t.i, {size:16, color:'#213854'});
  s.label(110, 201, t.j, {size:17, color:'#16756b'});
  s.arrow(110, 125, 110, 150);
  return {width:430, height:332};
}
