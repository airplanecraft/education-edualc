import { type Sketch } from '../../../../../tools/src/figures/sketch.ts';

export default function draw(s: Sketch, t: Record<string,string>) {
  s.label(218,28,t.title,{bold:true,size:22,color:'#213854'});
  s.lifeline(70,56,277,t.a0,{w:114});
  s.lifeline(216,56,277,t.b0,{w:114});
  s.lifeline(364,56,277,t.b1,{w:115});
  s.message(70,216,139,t.request);
  s.message(216,364,185,t.deliver);
  s.message(364,216,225,t.answer,{reply:true});
  s.message(216,70,265,t.result,{reply:true});
  return {width:438,height:299};
}
