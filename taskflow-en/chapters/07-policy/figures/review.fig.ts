import { type Sketch } from '../../../../../tools/src/figures/sketch.ts';
export default function draw(s: Sketch,t:Record<string,string>) {
  s.label(219,30,t.title,{size:21,bold:true});
  for (let i=0;i<2;i++) {
    const y=57+153*i;
    s.panel(12,y,414,128);
    s.label(113,y+28,t['target'+i],{size:16,bold:true});
    s.label(111,y+67,t.old,{size:17});
    s.arrow(166,y+61,218,y+61);
    s.label(316,y+67,t['new'+i],{size:17,color:'#c2410c'});
    s.label(219,y+105,t['result'+i],{size:16});
  }
  return {width:438,height:354};
}
