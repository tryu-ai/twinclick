"""Re-score the saved traces locally. Python 3.11+, stdlib only."""
from collections import Counter,defaultdict
from pathlib import Path
import argparse,hashlib,json,math
ROOT=Path(__file__).resolve().parents[1]
PHASES={
    'traces':(('en-en','en-zh','zh-en','zh-zh'),'scenes'),
    'replication':(('zh','large','dual','hint','en'),'extra'),
    'probe':(('subtitle','translate'),'extra'),
    'holdout':(('new-zh','new-dual','new-subtitle'),'held')
}
CONTRASTS=[
 ('new-subtitle','new-dual'),('new-subtitle','new-zh'),('new-dual','new-zh'),('zh-en','en-en'),('zh-zh','en-zh'),('en-zh','en-en'),('zh-zh','zh-en'),
 ('dual','zh'),('large','zh'),('hint','zh'),('en','zh'),('subtitle','dual'),('translate','zh'),('subtitle','translate')
]
def inside(p,box):
    x,y,w,h=box
    return x<=p[0]<x+w and y<=p[1]<y+h
def manifest(name):
    rows=json.loads((ROOT/'scenes'/(name+'.json')).read_text(encoding='utf8'))
    seen={}
    for s in rows:
        assert hashlib.sha256((ROOT/'scenes'/(s['id']+'.jpg')).read_bytes()).hexdigest()==s['sha256']
        assert len(s['targets'])==12
        rects=[x['rect'] for x in s['targets']]
        assert seen.setdefault(s['group'],rects)==rects
        for j,(x,y,w,h) in enumerate(rects):
            assert 0<=x<x+w<=1366 and 0<=y<y+h<=768
            for u,v,a,b in rects[j+1:]:
                assert x+w<=u or u+a<=x or y+h<=v or v+b<=y
    return {s['id']:s for s in rows}
def match(tr,s,c):
    j=tr['j'];t=s['targets'][j];label=t['label']
    c=c.removeprefix('new-')
    if c in ('subtitle','translate'):label=t['english']
    expected='点击“'+label+'”按钮。' if tr['lang']=='zh' else 'Click the "'+label+'" button.'
    if c=='hint':expected='点击“'+label+'”（'+t['english']+'）按钮。'
    assert expected==tr['instruction'] and tr['lang'] in ('zh','en')
    ui=(c.split('-')[0] if '-' in c else {'subtitle':'dual','translate':'zh','hint':'zh'}.get(c,c))
    assert ui==s['ui']
    if '-' not in c:assert tr['lang']=='zh'
    assert tr['reason'] in ('click','impossible','other','finished','limit')
    steps=tr['steps'];assert 1<=len(steps)<=8
    for step in steps:
        assert 0<step['time']<300 and len(step['status'])==3 and abs(sum(step['status'])-1)<.001
        assert 1<=len(step['path'])<=4
        assert all(len(x)==2 and all(math.isfinite(y) for y in x) for x in step['path'])
    if tr['reason']=='click':
        p=tr['point'];assert p==steps[-1]['path'][-1]
        x,y,w,h=t['rect']
        if min(abs(p[0]-x),abs(p[1]-y),abs(p[0]-x-w),abs(p[1]-y-h))<=.005:
            raise ValueError('ambiguous boundary after rounding')
        if inside(p,t['rect']):return 'hit'
        if any(inside(p,v['rect']) for v in s['targets']):return 'other_button'
        return 'empty'
    if tr['reason']=='impossible':assert steps[-1]['status'][2]>=.89999
    if tr['reason']=='finished':assert steps[-1]['status'][1]>=.89999
    if tr['reason']=='limit':assert len(steps)==8
    return tr['reason']
def collect(directory):
    pairs=defaultdict(dict)
    groups={}
    for name,(conditions,layout) in PHASES.items():
        scenes=manifest(layout)
        lines=(directory/(name+'.jsonl')).read_text(encoding='utf8').splitlines()
        assert len(lines)==len(conditions)*48
        per={}
        for line in lines:
            tr=json.loads(line);s=scenes[tr['scene']];g=s['group']
            c=tr.get("condition",s['ui']+'-'+tr['lang'])
            assert c in conditions
            key=(g,tr['j'])
            assert key not in pairs[c]
            assert 0<=tr['j']<12
            label=match(tr,s,c)
            scored=dict(**tr,outcome=label,conditionKey=c,group=g,center=inside([683,384],s['targets'][tr['j']]['rect']))
            pairs[c][key]=scored
        for c in conditions:
            cells=list(pairs[c].values())
            assert len(cells)==48
            per[c]={"observations":len(cells),"counts":dict(sorted(Counter(r['outcome'] for r in cells).items())),
                    "by_layout":{s:sum(row['outcome']=='hit' for row in cells if row['group']==s) for s in sorted({r['group'] for r in cells})},
                    "center_hits":sum(row['center'] for row in cells)}
        groups[name]=per
    contrasts={}
    for a,b in CONTRASTS:
        assert pairs[a].keys()==pairs[b].keys()
        delta=[int(pairs[a][k]['outcome']=='hit')-int(pairs[b][k]['outcome']=='hit') for k in pairs[a]]
        contrasts[a+' vs '+b]=dict(won=delta.count(1),lost=delta.count(-1),tied=delta.count(0),delta_pp=round(100*sum(delta)/len(delta),2))
    return dict(phases=groups,paired=contrasts),pairs
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--input',type=Path,default=ROOT/'results')
    ap.add_argument('--out',type=Path,default=ROOT/'results/score.json')
    args=ap.parse_args()
    data,cases=collect(args.input)
    args.out.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print({k:sum(r['outcome']=='hit' for r in g.values()) for k,g in cases.items()})
    for k,v in data['paired'].items():print(k,v['won'],v['tied'],v['lost'],v['delta_pp'])
