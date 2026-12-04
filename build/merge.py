import json,re,glob
raw=json.load(open('raw.json'))
for f in glob.glob('m1*.json'):
    for k,v in json.load(open(f)).items(): raw[k]={'src':'scan-manual','s':v}
Y={81:2007,82:2007,84:2008,85:2008,87:2009,88:2009,90:2010,91:2010}
for n in range(93,141):
    Y[n]=2011+(n-93)//3
qs=[]
for k in sorted(raw,key=int):
    n=int(k); s=raw[k]['s']
    assert [len(x) for x in s]==[13,6,6,6],(k,[len(x) for x in s])
    for si,sess in enumerate(s):
        for qi,t in enumerate(sess):
            t=t.replace('․','·').replace('ㆍ','·').replace(' ,',',')
            t=re.sub(r'\s+',' ',t).strip()
            qs.append({'id':f'{n}-{si+1}-{qi+1}','r':n,'y':Y[n],'s':si+1,'n':qi+1,'t':t})
json.dump(qs,open('qs0.json','w'),ensure_ascii=False)
print(len(qs), len(raw))
for q in qs: print(q['id'],q['y'],q['t'])
FIG='원 문제지에 도면·그림이 포함된 문제입니다(큐넷 원본 참조).'
for q in qs:
    t=q['t'].replace('\xad','-').replace('‧','·').replace('ž','·')
    t=re.sub(r'\s*⦁\s*',' • ',t).strip()
    t=re.sub(r'\s*1\s*[–-]\s*1$','',t)
    if '<그림>' in t: t=t.replace('<그림>','[그림]'); q['fig']=FIG
    q['t']=t
d={q['id']:q for q in qs}
d['118-1-12']['t']='도시·군관리계획의 실효(失效)'
x=d['130-4-6']; x['t']=x['t'].split('설명하시오.')[0]+'설명하시오. [도면]'
x['fig']=FIG+' 범례: 허용용도 1 제1종·제2종 근린생활시설, 2 방송통신·교육연구시설, 3 의료·숙박시설, 4 업무·문화및집회시설, 주거복합건축물 / 불허용도 6 골프연습장·창고시설, 7 위락시설·자동차관련시설 / F, H 획지: 특별계획구역'
d['136-4-6']['fig']=FIG
for k in ['115-3-1']: d[k]['fig']='그림을 그려 설명하는 문제입니다.'
json.dump(qs,open('qs0.json','w'),ensure_ascii=False)
