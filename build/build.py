import json,glob,re,os,urllib.parse,collections
OUT='/home/user/urban_master/data'
YMIN=2017  # 최근 10년(2017~)만 수록
qs=[q for q in json.load(open('qs1.json')) if q['y']>=YMIN]; freq=json.load(open('freq.json'))
art={l.split()[0]:l.split()[1] for l in open('../list.txt',encoding='utf-8')}
def law(name,a):
    return 'https://www.law.go.kr/법령/'+name.replace(' ','')+('/'+a if a else '')
def riss(q): return 'https://www.riss.kr/search/Search.do?isDetailSearch=N&searchGubun=true&query='+urllib.parse.quote(q)
def parse(path):
    res={}
    for blk in open(path,encoding='utf-8').read().split('=== ')[1:]:
        lines=blk.split('\n'); qid=lines[0].strip()
        refs=[];trend='';body=[]
        for l in lines[1:]:
            if l.startswith('@law '):
                n,a=l[5:].split('|'); refs.append({'k':'법령','t':f'「{n}」 {a}','u':law(n,a)})
            elif l.startswith('@molit '): refs.append({'k':'정부·지침','t':l[7:]})
            elif l.startswith('@seoul '): refs.append({'k':'지자체','t':l[7:]})
            elif l.startswith('@kicox '): refs.append({'k':'공공기관','t':l[7:]})
            elif l.startswith('@krihs '):
                q=l[7:]; refs.append({'k':'국토연구원','t':'검색어: '+q,'u':'https://www.krihs.re.kr/','u2':riss(q)})
            elif l.startswith('@paper '): refs.append({'k':'논문·문헌','t':l[7:],'u':riss(l[7:].split('(')[0].split(',')[0])})
            elif l.startswith('@trend '): trend=l[7:]
            else: body.append(l)
        res[qid]={'b':'\n'.join(body).strip(),'r':refs,'tr':trend}
    return res
answered={}
for f in glob.glob('ans/*.txt'):
    a=parse(f)
    for k,v in a.items(): answered.setdefault(k.split('-')[0],{})[k]=v
for r,d in answered.items():
    json.dump(d,open(f'{OUT}/ans/{r}.json','w'),ensure_ascii=False)
    for k,v in d.items():
        q=next(x for x in qs if x['id']==k); L=len(re.sub(r'\s','',v['b']))
        print(k,q['s'],L)
ids=set(k for d in answered.values() for k in d)
for q in qs: 
    if q['id'] in ids: q['a']=1
rounds=collections.OrderedDict()
for q in qs: rounds.setdefault(q['r'],q['y'])
meta={'rounds':[{'r':r,'y':y,'art':art.get(str(r))} for r,y in rounds.items()],
      'cats':[c for c,_ in collections.Counter(q['c'] for q in qs).most_common()],
      'n':len(qs),'answered':len(ids),'built':'2026-12-05'}
# lookup art ids
lst=[l.split(None,1) for l in open('../list.txt',encoding='utf-8')]
for m in meta['rounds']:
    for a,t in lst:
        if re.search(r'제\s*%d회'%m['r'],t): m['art']=a
json.dump({'meta':meta,'q':[{k:q[k] for k in ('id','r','y','s','n','t','c','a','fig') if k in q} for q in qs],
           'f':[{k:f[k] for k in ('k','n','rounds','recent','ids','first','last')} for f in freq]},
          open(f'{OUT}/bank.json','w'),ensure_ascii=False,separators=(',',':'))
print(os.path.getsize(f'{OUT}/bank.json'))
