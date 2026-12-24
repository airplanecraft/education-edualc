import { type Sketch } from '../../../../../tools/src/figures/sketch.ts';

export default function draw(s: Sketch, t: Record<string,string>) {
  s.label(220,32,t.title,{bold:true,size:22,color:'#213854'});
  for (let i=0; i<3; i++) {
    const y=58+i*91;
    s.panel(115,y,270,63);
    s.label(58,y+35,t['a'+i],{size:18,bold:true,color:'#16756b'});
    s.label(250,y+25,t['b'+i],{size:18,bold:true,color:'#213854'});
    s.label(250,y+49,t['c'+i],{size:15});
    if (i<2) s.arrow(250,y+65,250,y+87);
  }
  return {width:440,height:320};
}
