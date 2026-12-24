import { type Sketch } from '../../../../../tools/src/figures/sketch.ts';

export default function draw(s: Sketch, t: Record<string,string>) {
  s.label(220,32,t.title,{bold:true,size:22,color:'#213854'});
  for (let i=0; i<4; i++) {
    const x=12+(i%2)*214, y=63+Math.floor(i/2)*166;
    s.panel(x,y,198,142);
    s.label(x+99,y+29,t['a'+i],{bold:true,size:17,color:'#213854'});
    s.label(x+99,y+60,t['b'+i],{size:16});
    s.arrow(x+99,y+67,x+99,y+96);
    s.label(x+99,y+123,t['c'+i],{size:16,bold:true,color:'#16756b'});
  }
  return {width:440,height:390};
}
