import { type Sketch } from '../../../../../tools/src/figures/sketch.ts';
export default function draw(s: Sketch, t: Record<string,string>) {
  s.label(220,35,t.title,{bold:true,size:22});
  for (let i = 0; i < 3; i++) {
    const y = 60 + i * 102;
    s.panel(32,y,376,76);
    s.label(220,y+29,t['a'+i],{bold:true,size:19});
    s.label(220,y+56,t['b'+i],{size:17});
    if (i < 2) s.arrow(220,y+77,220,y+99);
  }
  return {width:440,height:360};
}
