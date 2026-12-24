import { type Sketch } from '../../../../../tools/src/figures/sketch.ts';

export default function draw(s: Sketch, t: Record<string,string>) {
  const ink = '#213854';
  s.label(220,30,t.title,{bold:true,size:22,color:ink});
  s.panel(73,52,294,73);
  s.label(220,79,t.b0,{size:19,bold:true,color:ink});
  s.label(220,105,t.c0,{size:16});
  s.label(220,152,t.a0,{size:17,bold:true,color:ink});
  for (let i=1; i<=2; i++) {
    const x = i===1 ? 111 : 329;
    s.arrow(i===1 ? 190 : 250,163,x,201);
    s.panel(x-99,207,198,95);
    s.label(x,233,t['a'+i],{size:16,bold:true,color:'#16756b'});
    s.label(x,260,t['b'+i],{size:19,bold:true,color:ink});
    s.label(x,285,t['c'+i],{size:16});
  }
  return {width:440,height:320};
}
