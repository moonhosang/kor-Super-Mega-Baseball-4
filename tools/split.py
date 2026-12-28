import json,re
A=[x for x in json.load(open('work/all.json',encoding='utf8')) if not x[0].startswith('ConsentPopUp') and x[1].strip()]
A.sort(key=lambda x:x[0])
G={}
for k,e,j in A: G.setdefault((k.split('/')[0],e),[]).append(k)
items=[dict(cat=c,keys=v,en=e) for (c,e),v in G.items()]
cost=lambda i:len(i['en'])*1.0+45
N=7; tot=sum(map(cost,items)); out=[[]]; acc=0
for n,it in enumerate(items):
    if acc>=tot*len(out)/N and it['cat']!=items[n-1]['cat']: out.append([])
    it['id']=n; out[-1].append(it); acc+=cost(it)
json.dump(items,open('work/items.json','w',encoding='utf8'),ensure_ascii=False)
for i,o in enumerate(out,1):
    with open(f'work/chunk{i}.txt','w',encoding='utf8') as f:
        for it in o: f.write(f"{it['id']}\t{it['keys'][0]}{' (+%d)'%(len(it['keys'])-1) if len(it['keys'])>1 else ''}\t{json.dumps(it['en'],ensure_ascii=False)}\n")
    print(i,len(o),sum(len(x['en']) for x in o),o[0]['cat'],'..',o[-1]['cat'])
