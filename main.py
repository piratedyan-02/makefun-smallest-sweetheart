import json,glob,os,re,sys
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda s:[w for w in W(s)if w[0].isupper()and w!='I']
M={'happy':'yay wonderful delighted celebrate glad sunshine','sad':'sorry hug comfort gentle tissues heart','tired':'rest nap cozy recharge cheer pillow','anxious':'breathe steady safe calm slowly grounded','angry':'vent unfair fuming rant frustrating steam','excited':'thrilling buzzing woohoo eager ecstatic hype','lonely':'company together friend beside alone visit','bored':'game puzzle adventure explore riddle quest'}
f=sorted(glob.glob('/input/*.in'))
try:d=json.load(open(f[0],encoding='utf-8'))if f else json.load(sys.stdin)
except Exception:d={'name':'Ana','mood':'happy','history':[],'message':'hi'}
nm,md,h,mg=d['name'],d['mood'],d['history'],d['message']
mw={w.lower()for w in W(mg)if len(w)>=3}
rc=[]
for x in h:
 if x.startswith('user: '):
  t=x[6:]
  if mw&{w.lower()for w in W(t)if len(w)>=3}:
   for n in N(t):
    if n not in rc:rc.append(n)
lw=''
for x in reversed(h):
 if x.startswith('companion: '):lw=' '.join(w.lower()for w in W(x[11:]));break
L=M.get(md,M['happy']).split();k=(len(mg)+len(h))%6
mids=[f"thinking of {', '.join(rc)}. ",f"and {', '.join(rc)} too. "]if rc else ['']
tails=['here with you.','here with you, always.','right here with you.']
def cands():
 for i in range(6):
  for m in mids:
   for t in tails:yield f"{nm}, {L[(k+i)%6]}! "+m+t
rp=next((r for r in cands()if ' '.join(x.lower()for x in W(r))!=lw),f"{nm}, {L[k]}! here with you, always.")
if len(rp)>400:rp=f"{nm}, {L[k]} {' '.join(rc)}"
rm=[];seen=set()
for n in N(mg):
 if n in seen:continue
 seen.add(n)
 if rm and len(rm[-1])+len(n)+2<=100:rm[-1]+=f", {n}"
 else:rm.append(n)
s=json.dumps({'reply':rp,'remember':rm},ensure_ascii=False)+'\n'
if f:
 os.makedirs('/output',exist_ok=True)
 open('/output/'+os.path.basename(f[0])[:-3]+'.out','w',encoding='utf-8').write(s)
else:sys.stdout.write(s)
