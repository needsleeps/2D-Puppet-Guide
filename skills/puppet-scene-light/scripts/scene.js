// Helpers for living scenes. No DOM, no GL. Copy what is needed. Self-test: node scene.js
// Time constants are guesses unless noted in references/clips.md.
const TAU=2*Math.PI, clamp=(x,a,b)=>Math.min(b,Math.max(a,x)), ease=x=>{x=clamp(x,0,1);return x*x*(3-2*x)};
// one gust for all: t seconds, x 0..1 across the picture. .18 at rest, 1 in a full gust. Call with t-lag.
const wind=(t,x=0)=>{const u=t-x*.8,g=clamp((Math.sin(u*TAU/11)+.5*Math.sin(u*TAU/17+1.3)-.35)/1.15,0,1);return .18+.82*ease(g)};
const WIND={leaf:[1,0],curtain:[1,.2],hair:[.35,.3],hem:[.15,.4],dust:[.2,.1]};           // strength, lag in s
const blow=(k,t,x)=>WIND[k][0]*wind(t-WIND[k][1],x);
// repeatable random 0..1
const rnd=n=>{const s=Math.sin(n*127.1+11.7)*43758.5453;return s-Math.floor(s)};
// lamp value around 1. kind: sun, candle, stage, moon. cue = seconds since the last stage cue
function lamp(kind,t,cue=1e9){
  if(kind==='sun')return 1+.02*Math.sin(t*TAU/7)+.01*Math.sin(t*TAU/17+.8);
  if(kind==='candle'){const T=1.35,i=Math.floor(t/T),a=i?1-.12*rnd(i-1):1,b=1-.12*rnd(i);return a+(b-a)*ease((t-i*T)/.55)}   // ramp .55 s, then hold
  if(kind==='stage')return 1+.9*(cue<1.6?ease(cue/1.6):1-ease((cue-1.6)/1.2));
  if(kind==='moon'){const p=t%33;return 1-.2*ease(p/6)*(1-ease((p-12)/6))}
  return 1}
const LAMPW={plate:1,floor:.8,beam:1,figure:.5,face:.25};                                  // how much each one follows
const lit=(who,l)=>1+(l-1)*LAMPW[who];
// depth: shift relative to the figure, in the unit of cam. Floor: 0 at the feet row, -cam at the horizon row
const depth=(cam,Z)=>cam*(1/Z-1), floorShift=(cam,y,yFeet,yHorizon)=>-cam*(yFeet-y)/(yFeet-yHorizon), layerZoom=(zoom,Z)=>1+(zoom-1)/Z;
const follow=(x,goal,dt,tau=.25)=>x+(goal-x)*(1-Math.exp(-dt/tau));                         // same look at 30 and 60 frames/s
const jumpShadow=h=>({op:1/(1+h/160),size:1+h/900});
if(typeof module!=='undefined'){module.exports={wind,blow,lamp,lit,depth,floorShift,layerZoom,follow,jumpShadow};
  if(require.main===module){const ok=(n,c)=>{console.log((c?'ok   ':'FAIL ')+n);if(!c)process.exitCode=1},S=(f,n=60000,d=.01)=>Array.from({length:n},(_,i)=>f(i*d));
    const w=S(t=>wind(t));ok('wind .18-1, now '+Math.min(...w).toFixed(2)+'-'+Math.max(...w).toFixed(2),Math.min(...w)>.179&&Math.max(...w)<=1.0001&&Math.max(...w)>.9);
    console.log('     share of time at rest '+(w.filter(v=>v<.2).length/w.length*100).toFixed(0)+' %');
    for(const[k,a,b]of[['sun',.965,1.035],['candle',.879,1.001],['moon',.799,1.001]]){const v=S(t=>lamp(k,t)),j=Math.max(...v.slice(1).map((x,i)=>Math.abs(x-v[i])));ok(k+' '+Math.min(...v).toFixed(3)+'-'+Math.max(...v).toFixed(3)+', largest step in .01 s '+j.toFixed(4),Math.min(...v)>=a&&Math.max(...v)<=b&&j<.01)}
    const g=S(t=>lamp('stage',0,t),400);ok('stage peak 1.9 at 1.6 s, back to 1 at 2.8 s',Math.abs(g[160]-1.9)<.001&&Math.abs(g[281]-1)<.001);
    ok('face follows a 12 % candle by 3 %',Math.abs(lit('face',.88)-.97)<1e-9);
    ok('floor stands still at the feet, -cam at the horizon',Math.abs(floorShift(1.5,900,900,500))<1e-9&&floorShift(1.5,500,900,500)===-1.5);
    let a=0,b=0;for(let i=0;i<30;i++)a=follow(a,1,1/30);for(let i=0;i<60;i++)b=follow(b,1,1/60);ok('follow equal at 30 and 60 frames/s',Math.abs(a-b)<1e-9)}}
