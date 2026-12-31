// NEEDS THE MiraZ PAGE (not included): it reads internal variables of that page. With another page it must be adapted.
// Step test for ears, tail, bow and hem on the MiraZ rig.   node ear-tail-step.cjs PAGE.html [OUTFIT] [HAIR]
// Test A: the head turns 0 -> 30 deg and tilts 0 -> 10 in 0.4 s, then holds.  Test B: the hips slide 90 units in 0.4 s, then hold.
// Prints for every part its peaks as [seconds after the move starts, value beside the final value] and when it stays under 8 % of its peak.
// Read only. The parts must NOT all show the same times; a part with no value is reported as missing.
const path=require('path');let chromium;for(const m of['playwright',process.env.PLAYWRIGHT])if(m&&!chromium)try{chromium=require(m).chromium}catch{}
(async()=>{const[,,pg,of='o_navy',hair='master']=process.argv;if(!chromium||!pg)throw Error('usage: ear-tail-step.cjs PAGE [OUTFIT] [HAIR]  (playwright needed)');
const b=await chromium.launch({channel:'chrome',args:['--use-angle=d3d11']}),load=async mode=>{ // a fresh page for every run: the tail keeps its clock between runs, so runs on one page cannot be compared
const p=await b.newPage({viewport:{width:200,height:300}});p.on('pageerror',e=>console.log('PAGE ERROR',e.message));
// seed and clock are fixed BEFORE the page loads, or the tail starts each run at another place of its wave
await p.addInitScript(()=>{window.hold=true;Math.random=()=>.5;let c=0;performance.now=()=>c+=1e-3});
await p.goto('file:///'+path.resolve(pg).replace(/\\/g,'/'));await p.waitForFunction('window.ready',null,{polling:200});
const R=await p.evaluate(([of,hair,mode])=>{window.hold=true;auto=false;Math.random=()=>.5;const N=240;
 setOutfit(of);setHair(hair);setAct('idle',true);settle({...BASE},1);const quiet=()=>{fx.ear.t=99;windOn=0;P.wind=0;ptr.on=false};
 const tail=()=>{const m=V.tail;if(!m||m.hide)return null;let k=0,best=-1;for(let i=0;i<m.n;i++)if(m.rest[2*i]>best){best=m.rest[2*i];k=i}return m.pos[2*k]};
 const tip=g=>{const c=g&&g.ch[g.ch.length>>1];if(!c)return null;const q=c.q[c.q.length-1];return q[0]-c.q[0][0]};
 const read=()=>({earL:fx.catL.a,earR:fx.catR.a,earTipL:fx.catL.tip,earTipR:fx.catR.tip,tailTip:tail(),bow:tip(typeof gBow=='undefined'?null:gBow),backHair:tip(typeof gBack=='undefined'?null:gBack),hem:tip(OUT[outfit].g)});
 const S=t=>{const u=Math.min(1,t/.4);return u*u*(3-2*u)},d=mode=='turn'?t=>{P.yaw=30*S(t);P.roll=10*S(t)}:mode=='hip'?t=>{P.hx=90*S(t)}:null;
 T=3;settle({...BASE},1);quiet();const R=[];for(let i=0;i<N;i++){quiet();if(d)d(i/60);headSetup();physics(1/60);TAILS.step(1/60);deform();R.push(read())}return R},[of,hair,mode]);await p.close();return R};
// the idle motion is measured first and taken away, so the slow wave of the tail does not count as an answer
const A=await load('idle'),N=A.length;for(const[mode,name]of[['turn','head turn 30 + tilt 10 deg in 0.4 s, then hold'],['hip','hips slide 90 units in 0.4 s, then hold']]){const B=await load(mode);console.log('## '+name);
 for(const k in B[0]){if(B[0][k]==null){console.log(k.padEnd(9)+'missing');continue}const v=B.map((q,i)=>q[k]-A[i][k]),e=v.slice(-15).reduce((a,c)=>a+c)/15,w=v.map(q=>q-e),mx=Math.max(...w.map(Math.abs)),pk=[];
  for(let i=1;i<N-1;i++)if(Math.abs(w[i])>.06*mx&&(w[i]-w[i-1])*(w[i+1]-w[i])<0)pk.push('['+(i/60).toFixed(2)+', '+w[i].toFixed(1)+']');let s=0;w.forEach((q,i)=>{if(Math.abs(q)>.08*mx)s=i});
  console.log(k.padEnd(9)+'end '+e.toFixed(1)+'  largest '+mx.toFixed(2)+(mx<.5?'  = as good as still':'  calm '+(s/60).toFixed(2)+' s  '+pk.slice(0,6).join(' ')))}}
await Promise.race([b.close(),new Promise(r=>setTimeout(r,4000))]);process.exit(0)})().catch(e=>{console.error(e.message);process.exit(1)});
