import { type Sketch } from '../../../../../tools/src/figures/sketch.ts';

export default function draw(s:Sketch,t:Record<string,string>) {
  s.label(24,29,t.banner,{anchor:'start',size:15});
  s.label(215,74,t.title,{bold:true,size:26});
  s.label(215,114,t.goal,{size:18});
  for(const [i,key] of ['a','b','c'].entries()) {
    s.badge(74,159+i*46,String(i+1));
    s.label(108,166+i*46,t[key],{anchor:'start',size:21});
  }
  for(const [i,num] of ['1','2','3'].entries()) {
    const y=286+i*82;
    s.panel(13,y,405,56,{title:t['k'+num],tagW:108});
    s.label(215,y+36,t['d'+num],{size:17});
  }
  return {width:433,height:529};
}
