import { type Sketch } from '../../../../../tools/src/figures/sketch.ts';

export default function draw(s: Sketch, t: Record<string,string>) {
  s.label(219,30,t.title,{bold:true,size:23,color:'#213854'});
  for (let i=0; i<5; i++) {
    const y=55+i*65;
    s.panel(12,y,414,52);
    s.label(24,y+33,t['a'+i],{anchor:'start',bold:true,size:17,color:'#16756b'});
    s.label(160,y+33,t['b'+i],{size:17});
    s.label(331,y+33,t['c'+i],{size:16});
  }
  return {width:438,height:65+5*65};
}
