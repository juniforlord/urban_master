import re,glob,os,json,sys
T='/tmp/claude-0/s/343769418173/scratchpad/txt'
SKIP=re.compile(r'(국가기술|기술사\s*제|^\s*분\s|^\s*야\s|^\s*\d\s*-\s*\d\s*$|채점기준|▶수험자|<표>|시험시간|수험\s*번호|^\s*번호|^\s*명\s*$|^\s*성\s*$)')
def pick(n):
    h=[f for f in glob.glob(f'{T}/{n:03d}_*.hwp.txt') if os.path.getsize(f)>500]
    if h: return h[0]
    p=[f for f in glob.glob(f'{T}/{n:03d}_*.txt') if not f.endswith('.hwp.txt') and os.path.getsize(f)>500]
    return p[0] if p else None
def parse(path):
    lines=open(path,encoding='utf-8',errors='ignore').read().replace('\f','\n').split('\n')
    sess=[];cur=None;q=None
    for raw in lines:
        l=raw.rstrip()
        if '※' in l and ('문제' in l):
            cur=[];sess.append(cur);q=None;continue
        m=re.match(r'^\s*(\d{1,2})\s*[.．]\s*(.*)$',l)
        if m and m.group(1)=='1' and (cur is None or len(cur)>0) and not SKIP.search(l):
            cur=[];sess.append(cur);q=None
        if cur is None or not l.strip() or SKIP.search(l):
            continue
        if m and int(m.group(1))==len(cur)+1:
            q=[m.group(2).strip()];cur.append(q);continue
        if q is not None: q.append(l.strip())
    out=[]
    for s in sess:
        out.append([re.sub(r'\s+',' ',' '.join(x)).strip() for x in s])
    return out
res={}
for n in range(81,141):
    p=pick(n)
    if not p: continue
    res[n]={'src':os.path.basename(p),'s':parse(p)}
    print(n,os.path.basename(p),[len(s) for s in res[n]['s']])
json.dump(res,open('/tmp/claude-0/s/343769418173/scratchpad/build/raw.json','w'),ensure_ascii=False,indent=1)
