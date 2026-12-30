"""Export a question, study or article together with its cross-references from the volume."""
from pathlib import Path
import argparse,csv,hashlib,io,json,os,posixpath as pp,re,zipfile
from urllib.parse import unquote

def enc(v):
    if isinstance(v,bytes):return v
    return v.encode('utf-8')
def data(v):return enc(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
# A volume can cite an article stored under a different question. Plan for
# all reachable files before constructing the local index.
from functools import lru_cache

@lru_cache(maxsize=12000)
def digest(content):
    return hashlib.sha256(content).hexdigest()

def stamps(files):
    return enc(''.join(digest(files[n])+'  '+n+'\n'
                       for n in sorted(files) if n!='SHA256SUMS'))

@lru_cache(maxsize=12000)
def references(content, repository):
    prefix=repository.rstrip('/')+'/'
    if prefix.encode() not in content:
        return set()
    s=content.decode('utf-8-sig').replace(r'\_','_')
    return {unquote(t).rstrip('.,:;/')
            for t in re.findall(re.escape(prefix)+r'(?:blob|tree|raw)/main/([-A-Za-z0-9_+./%]+)',s)}

def make_index(files):
    c=json.loads(files['catalog.json'])
    repo=json.loads(files['volume.json'])['repository']
    E={e['id']:e for e in c['entries']}
    A={a['id']:a for a in c['articles']}
    W={v['Study']:v for v in csv.DictReader(io.StringIO(files['Studies.csv'].decode()))}
    plan={i[-4:]:{x['entry_id'] for x in a['contributions']} for i,a in A.items()}
    plan.update({'Q'+i[-3:]:{i} for i in E})
    for i,w in W.items():
        plan[i]=set().union(*(plan[a[-4:]] for a in w['Articles'].split()))
    parts={}
    for n in files:
        parts.setdefault('/'.join(n.split('/')[:2])+'/',[]).append(n)
    owners={}
    for k in E:owners['entries/'+k+'/']={k}
    for k in A:owners['articles/'+k+'/']=plan[k[-4:]].copy()
    for k in W:owners['studies/'+k+'/']=plan[k].copy()
    for e in E:owners['Papers/Q'+e[-3:]+'/']={e}
    for kind,ref in [('families','family_ids'),('objects','object_ids')]:
        for p in c[kind]:
            ids={j for j in E if p['id'] in E[j][ref]}
            for a in A:
                if p['id'] in A[a][ref]:ids.update(plan[a[-4:]])
            owners[kind+'/'+p['id']+'/']=ids
    need={e:{e} for e in E}
    def root(n):
        if n in ('Point-evaluation.tex','Point-evaluation.pdf'):return plan['Q007']
        return owners.get('/'.join(n.split('/')[:2])+'/',set())
    for n,content in files.items():
        if not n.endswith(('.md','.tex','.bib','.json','.cff')):continue
        origin=root(n)
        if not origin:continue
        for target in references(content,repo):
            add=root(target)
            if not add and target not in files:raise ValueError((n,target))
            for eid in origin:need[eid].update(add)
    # All pieces of a study and all questions of a joint article travel together.
    for members in plan.values():
        for eid in members:need[eid].update(members)
    for selected in plan.values():
        todo=list(selected)
        while todo:
            for eid in need[todo.pop()]-selected:
                selected.add(eid)
                todo.append(eid)
    return E,A,W,plan,c,parts

def extract(files,code,index):
    E,A,W,plan,c,parts=index
    if code=='repo':return files
    if code not in plan:raise ValueError('Use a question, study or article code from the index')
    eids=plan[code].copy()
    while True:
        prev=len(eids)
        arts={k for k,a in A.items()if eids.intersection(x['entry_id']for x in a['contributions'])}
        ww={k for k,w in W.items()if arts.intersection(w['Articles'].split())}
        for k in ww:eids.update(plan[k])
        for k in arts:eids.update(plan[k[-4:]])
        if len(eids)==prev:break
    sel=[E[k]for k in E if k in eids]+[A[k]for k in A if k in arts]
    choose={'entries':eids,'articles':arts,'objects':{i for x in sel for i in x['object_ids']},'families':{i for x in sel for i in x['family_ids']}}
    choose['objects'].update(i for f in c['families'] if f['id']in choose['families'] for i in f.get('object_ids',[]))
    sub={k:[r for r in c[k]if r['id']in choose[k]]for k in choose}
    keep=set(n for n in files if n.startswith(('tools/','LICENSES/'))or n in ['LICENSE','LICENSE.md','CITATION.cff','RIGHTS.md','PROVENANCE.json','THIRD_PARTY.md','THIRD_PARTY-extra.txt','verify.py','REPRODUCING.md','.gitattributes','.gitignore'])
    for k in choose:
        for i in choose[k]:keep.update(parts.get(k+'/'+i+'/',[]))
    for k in ww:keep.update(parts.get('studies/'+k+'/',[]))
    if any(x.endswith('-007')for x in eids):keep.update(['Point-evaluation.tex','Point-evaluation.pdf'])
    for eid in eids:keep.update(parts.get('Papers/Q'+eid[-3:]+'/',[]))
    out={n:files[n]for n in keep}
    v=json.loads(files['volume.json'])
    v.pop('guide',None)
    v['entries']=len(eids)
    v['subjects']=list(dict.fromkeys(z for r in sub['entries']for z in r['subjects']))
    v['description']='Standalone selection '+code+' from '+v['identifier']+'.'
    out['volume.json']=data(v)
    out['catalog.json']=data(sub)
    jobs=json.loads(files['checks.json'])
    out['checks.json']=data({i:jobs[i]for i in jobs if i in eids})
    for i in eids:
        for j in jobs[i]:
            for n in j.get('inputs',[])+[j[k]for k in ('script','expected','stdout_file','stderr_file')if k in j]:
                if n not in out:out[n]=files[n]
    where=next((a['path']for a in sub['articles']if a['id'].endswith('-'+code)),sub['entries'][0]['path'])
    if code in W:where=W[code]['Path']
    if code[0]=='Q':where=E['PC-'+v['identifier']+'-'+code[1:]]['path']
    buf=io.StringIO()
    writer=csv.DictWriter(buf,list(next(iter(W.values()))),lineterminator='\n')
    writer.writeheader()
    writer.writerows([row for w,row in W.items() if w in ww])
    out['Studies.csv']=enc(buf.getvalue())
    v['article_index']='Articles.md'
    out['volume.json']=data(v)
    first=['# '+v['identifier']+' · '+code,
           '[Start here]('+where+') · [Reproduction](REPRODUCING.md) · [Rights](LICENSE.md)',
           '[Questions](CATALOG.md) · [Studies](Studies.md) · [Articles](Articles.md) · [Citations in this selection](Citations.md)',
           'This selection includes related questions, studies, and the local sources cited from this volume. The reading order begins with the selected item.']
    for title,filename,rows in [
        ('Questions','CATALOG.md',[(e['id'],e['title'],e['path']) for e in sub['entries']]),
        ('Studies','Studies.md',[(w,R['Title'],R['Path']) for w,R in W.items() if w in ww]),
        ('Articles','Articles.md',[(a['id'],a['title'],a['path']) for a in sub['articles']])]:
        section=['- ['+key+' · '+title1+']('+path+')' for key,title1,path in rows]
        out[filename]=enc('# '+title+'\n\n[Start here](README.md)\n\n'+'\n'.join(section)+'\n')
        if filename=='CATALOG.md':first+=['## Questions','\n'.join(section)]
    out['README.md']=enc('\n\n'.join(first)+'\n')
    v['disciplines']=list(dict.fromkeys(x for k in sub for r in sub[k] for x in r.get('disciplines',[])))
    out['volume.json']=data(v)
    steps=['# Reproducing '+code,
           '[Start here]('+where+') · [Test specifications](checks.json) · [Article index](Articles.md)',
           'Open a terminal at the root of this selection. Use a 64-bit installation of Python 3.12 with assertions enabled. These commands check the files, local links and catalog.',
           '    python -B verify.py\n    python -B tools/check_volume.py .']
    selected=[e for e in sub['entries']]
    selected.sort(key=lambda e:(e['id'] not in plan[code],e['id']))
    jobs_here=[j for e in selected for j in jobs[e['id']]]
    if any(e['id'].endswith('-061') for e in selected):
        steps+=['Install the grid dependencies before replay in a fresh environment. See [the code guide](articles/PC-ESP-01-A373/code/README.md) for memory and arithmetic assumptions.', '    python -m pip install -r articles/PC-ESP-01-A373/code/requirements.txt']
    if any(e['id'].endswith('-062') for e in selected):
        steps+=['The facet enumerations use Node.js and a C++17 compiler. See [the computation guide](articles/PC-ESP-01-A374/code/README.md) for optional additional searches.']
    if jobs_here:
        steps+=['## Registered calculations',
                'The runner copies each script and its declared inputs to a temporary directory. It compares parsed JSON or checks the digest of the output with line endings normalized to LF. Run all registered occurrences, including repeats, with the following command.',
                '    python -B verify.py --replay all --each']
        if any(j['script'].endswith(('.cjs','.js')) for j in jobs_here):
            steps+=['The JavaScript programs use Node.js 24.12.0.']
        if len(selected)==1 and selected[0]['id'].endswith('-061'):
            steps+=['The grid calculation uses the libraries listed in the local computation guide. Its mathematical inputs are included.']
        else:
            steps+=['Consult each local code guide for package dependencies, runtime details and separate calculations. The register covers the listed commands only.']
    for e in selected:
        eid=e['id']
        steps+=['## '+eid[-3:]+' · '+e['title'],'[Question and sources]('+e['path']+')']
        if jobs[eid]:
            steps+=['    python -B verify.py --replay '+eid+' --each']
        else:
            steps+=['This question has no registered command. See the individual manuscripts and their supporting files.']
        group=[a for a in sub['articles'] if any(j['entry_id']==eid for j in a['contributions'])]
        steps.append('\n'.join('- ['+a['id'][-4:]+' · '+a['title']+']('+a['path']+')'+(' · [Calculations]('+a['code']+')' if a.get('code') else '') for a in group))
    steps+=['## Typesetting',
            'For an article with article.tex, run the following command three times in its own directory using TeX Live 2026. Supplementary papers may have separate instructions.',
            '    pdflatex -no-shell-escape -halt-on-error article.tex',
            'The mathematical scope of a computation is stated in the article. File integrity and matching outputs establish only the checks that were performed.']
    out['REPRODUCING.md']=enc('\n\n'.join(steps)+'\n')
    cache={}
    for n,b in out.items():
        if not n.endswith(('.tex','.md','.bib','.json','.cff')):continue
        for target in references(b,v['repository']):
            local=target if target in out else target+'/README.md'
            if local not in out:raise ValueError(('Missing volume citation',code,n,target))
            cache[target]=local
    # Keep the published citation URL intact and give an offline path next to it.
    out['Citations.md']=enc('# Local copies of cited volume material\n\n[Selection](README.md)\n\nEach path below opens a file inside this selection. Published links in the manuscripts retain their canonical addresses.\n\n'+'\n'.join('- ['+p+']('+cache[p]+')' for p in sorted(cache))+'\n')
    out['SHA256SUMS']=stamps(out)
    return out

def write_zip(files,output):
    with zipfile.ZipFile(output,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=6)as z:
        for n in sorted(files):
            item=zipfile.ZipInfo(n)
            item.compress_type=zipfile.ZIP_DEFLATED
            item.external_attr=0o100644<<16
            z.writestr(item,files[n])
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('code',help='For example Q007, W023 or A024')
    parser.add_argument('output',type=Path)
    a=parser.parse_args()
    base=Path(__file__).resolve().parent
    files={'SHA256SUMS':(base/'SHA256SUMS').read_bytes()}
    for row in files['SHA256SUMS'].decode('ascii').splitlines():
        n=row[66:]
        if not re.fullmatch(r'[a-zA-Z0-9_./-]+',n)or '..'in n.split('/')or n.startswith('/'):raise ValueError(n)
        b=(base/n).read_bytes()
        if row[:64]!=hashlib.sha256(b).hexdigest():raise ValueError(n)
        files[n]=b
    write_zip(extract(files,a.code,make_index(files)),a.output)
