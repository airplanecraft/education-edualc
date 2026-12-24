import { type Sketch } from '../../../../../tools/src/figures/sketch.ts';

export default function draw(s: Sketch, t: Record<string,string>) {
  s.label(218,28,t.title,{bold:true,size:22,color:'#213854'});
  for (const [column, count] of [2,4].entries()) {
    const x=12+column*220;
    s.label(x+99,67,column === 0 ? t.first : t.second,{size:17,bold:true});
    for(let i=0;i<count;i++) {
      const y=81+i*62;
      s.panel(x,y,194,51,{dashed:i>=2});
      s.label(x+15,y+32,t['a'+i],{anchor:'start',size:16,color:'#16756b'});
      s.label(x+145,y+32,t['b'+i],{size:15});
    }
  }
  return {width:438,height:330};
}
