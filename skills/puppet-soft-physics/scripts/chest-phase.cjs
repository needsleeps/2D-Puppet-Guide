// NEEDS THE MiraZ PAGE (not included): it reads internal variables of that page. With another page it must be adapted.
// Is the chest in phase with the trunk?  node chest-phase.cjs PAGE.html OUTFIT act1 act2 ...
// Prints per act: trunk travel, chest total travel, gain and lag of the up-down motion, largest own offset beside the trunk,
// how often the squash changes sign, and the jolt. Run it from the folder of the page (path is taken as given).
// Needs the page globals of the MiraZ rig (step, deform, setAct, FLN, bodyW, AX). Read only.
const path=require('path');let chromium;for(const m of['playwright',process.env.PLAYWRIGHT])if(m&&!chromium)try{chromium=require(m).chromium}catch{}
(async()=>{const[,,pg,of,...L]=process.argv;if(!chromium||!L.length)throw Error('usage: chest-phase.cjs PAGE OUTFIT act...  (playwright needed)');
const b=await chromium.launch({channel:'chrome',args:['--use-angle=d3d11']}),p=await b.newPage({viewport:{width:160,height:160}});p.on('pageerror',e=>console.log('PAGE ERROR',e.message));
await p.goto('file:///'+path.resolve(pg).replace(/\\/g,'/'));await p.waitForFunction('window.ready');
for(const a of L)console.log(a.padEnd(18)+await p.evaluate(([of,a])=>{window.hold=true;auto=true;let sd=7;Math.random=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};
 setOutfit(of);setAct('idle',true);settle({...BASE},.4);setAct(a);const o=[0,0],Y=[],C=[],X=[],U=[];
 for(let i=0;i<240;i++){step(1/60);deform();const f=FLN[outfit].chest;bodyW(AX,2300,o);const oy=(f[0].oy+f[1].oy)/2,ox=(f[0].ox+f[1].ox)/2;Y.push(o[1]);C.push(o[1]+oy);X.push(ox);U.push(f[0].u||0)}
 const mean=v=>v.reduce((s,q)=>s+q,0)/v.length,rng=v=>Math.max(...v)-Math.min(...v),D=v=>v.slice(1).map((q,i)=>q-v[i]),dy=D(Y),dc=D(C);
 // lag: shift of the chest speed that fits the trunk speed best, plus = chest late
 let best=[-2,0];for(let k=-12;k<=12;k++){let sab=0,saa=0,sbb=0;for(let i=12;i<dy.length-12;i++){const u=dy[i],v=dc[i+k];sab+=u*v;saa+=u*u;sbb+=v*v}const r=sab/Math.sqrt(saa*sbb+1e-9);if(r>best[0])best=[r,k]}
 const own=C.map((v,i)=>v-Y[i]),m=mean(own);let sg=0,l=0;for(const u of U)if(Math.abs(u)>.04){const s=Math.sign(u);if(l&&s!=l)sg++;l=s}
 const j=v=>{let m=0,t=0;for(let i=3;i<v.length;i++){const q=Math.abs(v[i]-3*v[i-1]+3*v[i-2]-v[i-3]);if(q>m){m=q;t=i/60}}return m.toFixed(1)+' @'+t.toFixed(2)};
 return`trunk ${rng(Y).toFixed(0)}  chest ${rng(C).toFixed(0)}  gain ${(rng(C)/Math.max(1,rng(Y))).toFixed(2)}  lag ${(best[1]/60).toFixed(2)} s (r ${best[0].toFixed(3)})  own up-down ${Math.min(...own).toFixed(0)}..${Math.max(...own).toFixed(0)}  own sideways ${Math.min(...X).toFixed(0)}..${Math.max(...X).toFixed(0)}  squash max ${Math.max(...U.map(Math.abs)).toFixed(2)} sign changes ${sg}  jolt chest ${j(own)}`},[of,a]));
await Promise.race([b.close(),new Promise(r=>setTimeout(r,4000))]);process.exit(0)})().catch(e=>{console.error(e.message);process.exit(1)});
