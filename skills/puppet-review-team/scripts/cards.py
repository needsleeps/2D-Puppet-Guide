"""Check the lots of a review round and write the open list.
python cards.py LOTS_DIR [--plan plan.json] [--out open.jsonl]
LOTS_DIR holds the results of the agents as JSON files: inspectors {"acts":[..],"cards":[..]}, judges {"verdicts":[..],"new_cards":[..]},
closers {"closed":["card id",..]}. Schemas: references/prompts.md.
plan.json (only the lead has it): {"acts":["all ids of the round"],
  "planted":[{"act":"wave","t":[1.2,1.4]}], "clean":["act id"], "false_cards":["card id"]}
Prints: acts nobody looked at, regions left at "cannot see", cards without verdict, cards with two different verdicts, planted faults missed,
clean acts reported, false cards confirmed, groups of 3 or more by cause. Exit code 1 = the round is not complete.
open.jsonl has the fields scripts/gate.sh of puppet-work-method reads: id, grade, state, what."""
import argparse,collections,glob,json,os,sys
sys.stdout.reconfigure(encoding='utf-8')
a=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter);a.add_argument('lots');a.add_argument('--plan');a.add_argument('--out');q=a.parse_args()
acts,cards,ver,closed,bad={},{},collections.defaultdict(list),set(),0
def say(title,L,fail=True):
    global bad
    print(f"{'FAIL' if L and fail else 'note' if L else 'ok  '}  {title}: {len(L)}")
    for x in list(L)[:30]:print('        ',x)
    bad|=bool(L and fail)
files=sorted(glob.glob(os.path.join(q.lots,'*.json')))
if not files:sys.exit('no JSON files in '+q.lots)
for f in files:
    if q.plan and os.path.exists(q.plan) and os.path.samefile(f,q.plan):continue
    J=json.load(open(f,encoding='utf-8'))
    for x in J.get('acts',[]):acts[x['id']]=x
    for c in J.get('cards',[])+J.get('new_cards',[]):
        if c['id'] in cards:sys.exit(f"card id {c['id']} is used twice ({f}): give every lot its own prefix")
        cards[c['id']]=c
    for v in J.get('verdicts',[]):ver[v['id']].append(v)
    closed|=set(J.get('closed',[]))
P=json.load(open(q.plan,encoding='utf-8')) if q.plan else {}
fake=set(P.get('false_cards',[]))
hit=lambda c,p:c['act']==p['act'] and min(c['t'])<=max(p['t'])+.15 and max(c['t'])>=min(p['t'])-.15
planted=lambda c:any(hit(c,p) for p in P.get('planted',[]))
print(len(files),'files,',len(acts),'acts,',len(cards),'cards,',sum(map(len,ver.values())),'verdicts')
if P.get('acts'):say('acts nobody looked at',[i for i in P['acts'] if i not in acts])
say('regions left at "cannot see"',[f"{i}: {r}" for i,x in acts.items() for r,w in x.get('regions',{}).items() if w=='cannot see'])
say('cards without second, side, part or crop',[i for i,c in cards.items() if not all(c.get(k) for k in('t','side','part','crop'))])
say('cards without verdict',[f"{i} grade {c.get('grade')} {c['act']}: {c['what'][:90]}" for i,c in cards.items() if i not in ver])
say('verdicts for unknown cards',[i for i in ver if i not in cards])
say('cards with different verdicts',[i for i,v in ver.items() if len({x['verdict'] for x in v})>1])
say('"real" without an own crop',[i for i,v in ver.items() for x in v if x['verdict']=='real' and not x.get('crop')])
if P:
    say('planted faults missed: do the lot again, larger',[p for p in P.get('planted',[]) if not any(hit(c,p) for c in cards.values())])
    say('false cards called real: give the batch to another judge',[i for i in fake if any(x['verdict']=='real' for x in ver.get(i,[]))])
    say('clean acts reported: judge this lot more strictly',[f"{i} {c['act']}" for i,c in cards.items() if c['act'] in P.get('clean',[]) and i not in fake],False)
n=collections.Counter(x['verdict'] for v in ver.values() for x in v);print('verdicts:',dict(n))
if not P.get('false_cards') and sum(n.values())>=20 and n['real']>.95*sum(n.values()):print('note  over 95 % "real" and no false card was planted: this does not show that the judges really check')
G=collections.defaultdict(list)
for i,v in ver.items():
    if v[-1]['verdict']=='real' and i in cards and i not in fake and not planted(cards[i]):G[(v[-1].get('kind',''),(v[-1].get('cause') or '').strip().lower())].append(i)
print('causes with 3 or more cards (one repair each):')
for (k,c),L in sorted(G.items(),key=lambda z:-len(z[1])):
    if c and len(L)>=3:print(f'  {len(L)} x {k}: {c}  {L[:8]}')
if q.out:
    O=[]
    for i,c in cards.items():
        if i in fake or planted(c):continue
        v=ver[i][-1] if i in ver else {};w=v.get('verdict')
        st='closed' if i in closed else 'tool' if w=='tool' else 'meant' if w=='meant' else 'open'
        O.append({**c,'grade':v.get('grade') or c.get('grade',2),'state':st,'cause':v.get('cause',''),'verdict':w or 'none'})
    O.sort(key=lambda c:(c['state']!='open',-c['grade']))
    with open(q.out,'w',encoding='utf-8',newline='\n') as h:h.writelines(json.dumps(c,ensure_ascii=False)+'\n' for c in O)
    print('open',sum(c['state']=='open' for c in O),'of',len(O),'->',q.out)
print('ROUND COMPLETE' if not bad else 'ROUND NOT COMPLETE');sys.exit(int(bad))
