import { type Sketch } from '../../../../../tools/src/figures/sketch.ts';
export default function draw(s: Sketch,t:Record<string,string>) {
  s.label(225,32,t.title,{size:22,bold:true});
  for(let i=0;i<4;i++){
    const y=58+67*i;
    s.panel(12,y,230,43);
    s.label(127,y+27,t['a'+i],{size:17});
    s.arrow(245,y+21,279,y+21);
    s.label(354,y+27,t['b'+i],{size:17,bold:true,color:'#16756b'});
  }
  return {width:450,height:328};
}
