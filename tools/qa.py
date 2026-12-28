"""python -X utf8 tools/qa.py [chunk no ...]  : 번역 검사 (변수/태그/누락/금지문자)"""
import json,re,sys,glob,collections,os
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/work/'
items={i['id']:i for i in json.load(open(root+'items.json',encoding='utf8'))}
T=re.compile(r'\{[^{}]*\}|\[[^\]]*\]|<[^<>]*>')
OK=set(' \n\t'+''.join(map(chr,range(33,127)))+'©®™□△')
def load(n):
    d={}
    for f in sorted(glob.glob(root+f'ko{n}_*.json')): d.update({int(k):v for k,v in json.load(open(f,encoding='utf8')).items()})
    return d
def check(i,ko):
    en=items[i]['en']; r=[]
    if collections.Counter(T.findall(en))!=collections.Counter(T.findall(ko)): r.append('TAG')
    if not ko.strip(): r.append('EMPTY')
    bad={c for c in ko if c not in OK and not 0xAC00<=ord(c)<=0xD7A3}
    if bad-set(en): r.append('CHAR '+''.join(bad))
    if (en[0]==' ')!=(ko[:1]==' ') or (en[-1]==' ')!=(ko[-1:]==' '): r.append('SPACE')
    return r
if __name__=='__main__':
    for n in sys.argv[1:] or [str(x) for x in range(1,len(glob.glob(root+'chunk*.txt'))+1)]:
        ids=[int(l.split('\t')[0]) for l in open(root+f'chunk{n}.txt',encoding='utf8')]
        d=load(n); miss=[i for i in ids if i not in d]; e=[(i,check(i,d[i]),d[i][:80]) for i in ids if i in d and check(i,d[i])]
        print(f'chunk{n}: {len(ids)} strings, missing {len(miss)} {miss[:20]}, errors {len(e)}'); [print('  ',x) for x in e[:40]]
