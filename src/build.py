"""Bundle the original local screenshots + every scored trajectory into one page."""
import argparse,base64,json
from score import ROOT,collect,manifest
def bundle():
    summary,pairs=collect(ROOT/'results')
    screens={}
    for k in ('scenes','extra','held'):
        for key,s in manifest(k).items():
            s['jpeg']=base64.b64encode((ROOT/'scenes'/(key+'.jpg')).read_bytes()).decode()
            screens[key]=s
    cases={}
    for cid,table in pairs.items():
        cases[cid]={}
        for (g,i),c in table.items():
            cases[cid][g+'-'+str(i)]=[c['scene'],i,c['instruction'],c['outcome'],[p for step in c['steps'] for p in step['path']]]
    return json.dumps(dict(screens=screens,cases=cases,summary=summary),ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--out',type=type(ROOT),default=ROOT/'index.html')
    args=p.parse_args()
    template=(ROOT/'src/replay.html').read_text(encoding='utf8')
    assert template.count('%%DATA%%')==1
    args.out.write_text(template.replace('%%DATA%%',bundle()),encoding='utf8')
    print('Built',args.out.name,args.out.stat().st_size,'bytes')
