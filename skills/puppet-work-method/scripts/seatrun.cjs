// NEEDS THE MiraZ PAGE (not included): it reads internal variables of that page. With another page it must be adapted.
// node seatrun.cjs PAGE [outfit=o_navy] [ids,comma|all] [part] [of] : plays every SEATED act for 4 s and fails on page errors or broken numbers.
// allrun.cjs does not contain the seated acts; in an earlier round the seated act s_hs crashed in a published page while allrun said "bad 0, errors 0".
// Crash test only: it says nothing about looks. Run from <PROJECT>; PAGE is a path below that folder. Exit code 1 = failed.
const {chromium}=require(process.env.PLAYWRIGHT|| 'playwright');
const ROOT=process.env.REBORN||process.cwd();
(async()=>{
  const [,,pg,outfit='o_navy',only='all',part='0',of='1']=process.argv;
  if(!pg){console.log('usage: node seatrun.cjs PAGE [outfit] [ids]');process.exit(2)}
  const b=await chromium.launch({channel:'chrome',args:['--use-angle=d3d11']}),p=await b.newPage({viewport:{width:500,height:500}}),err=[];
  p.on('pageerror',e=>err.push(e.message));p.on('console',m=>m.type()=='error'&&err.push(m.text().slice(0,200)));
  await p.goto('file:///'+ROOT+'/'+pg);await p.waitForFunction('window.ready');
  let ids=await p.evaluate(async o=>{window.hold=true;auto=false;let s=7;Math.random=()=>(s=(s*16807)%2147483647)/2147483647;
    await SEAT.load();await SEAT.set('desk');SEAT.wear(o);await new Promise(r=>setTimeout(r,500));return SEAT.acts.map(q=>q.id||q)},outfit);
  // values that are broken before any act runs: a value missing in P of rig.js stays NaN until settle({...BASE}) is called. The live page calls settle({},1), the test tools call settle({...BASE}), so they hide it.
  const load=await p.evaluate(()=>Object.keys(P).filter(q=>typeof P[q]=='number'&&!isFinite(P[q])));
  if(load.length)console.log('BROKEN FROM LOAD (cure: give them a start value in P, rig.js):',load.join(' '));
  if(only!='all')ids=ids.filter(q=>only.split(',').includes(q));
  ids=ids.filter((v,i)=>i%of==part);const bad=[];
  for(const id of ids){
    const r=await p.evaluate(([id,load])=>{try{SEAT.play('s_idle');for(let i=0;i<10;i++){step(1/30);deform()}SEAT.play(id);
      const B={};for(let i=0;i<120;i++){step(1/30);deform();if(i%30==0){render();for(const m of V)if(!m.hide)for(let j=0;j<m.pos.length;j+=37)if(!isFinite(m.pos[j])){B['mesh '+(m.name||m.id||V.indexOf(m))]=1;break}}
        for(const q in P)if(typeof P[q]=='number'&&!isFinite(P[q])&&!load.includes(q))B[q]=1}
      return Object.keys(B).join(' ')}catch(e){return 'CRASH '+e.message}},[id,load]);
    if(r){bad.push(id+': '+r);console.log('BAD',id,r)}}
  console.log('seated acts',ids.length,'outfit',outfit,'bad',bad.length,'errors',err.length);bad.concat([...new Set(err)]).slice(0,20).forEach(x=>console.log('  '+x));
  await Promise.race([b.close(),new Promise(r=>setTimeout(r,5000))]);process.exit(bad.length||err.length||load.length||!ids.length?1:0)
})().catch(e=>{console.log('FAIL',e.message.slice(0,300));process.exit(1)});
