import { type Sketch } from '../../../../../tools/src/figures/sketch.ts';

export default function draw(s: Sketch, t: Record<string,string>) {
  s.label(220,32,t.title,{bold:true,size:22,color:'#213854'});
  for (let i=0; i<3; i++) {
    const y=64+i*90;
    s.label(62,y+25,t['a'+i],{size:18,bold:true,color:'#213854'});
    s.panel(125,y-2,140,45);
    s.label(195,y+25,t['b'+i],{size:17,color:'#16756b'});
    s.label(352,y+25,t['c'+i],{size:15});
    if (i<2) s.arrow(195,y+47,195,y+83);
  }
  s.arrow(195,290,195,322);
  s.panel(50,325,340,65);
  s.label(220,350,t.a3+' · '+t.b3,{size:17,color:'#213854'});
  s.label(220,377,t.c3,{size:17,bold:true,color:'#16756b'});
  return {width:440,height:408};
}
