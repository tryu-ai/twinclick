"""Only the requested label changes in the primary paired comparison."""
from run import ROOT, virtual, MlxRunner, mx, CAPTURE_SIZES, json, random, hashlib, instruction, argparse, Path
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('model',type=Path)
    ap.add_argument('out',type=Path)
    a=ap.parse_args()
    model=MlxRunner.load(a.model.resolve(),mx.bfloat16,CAPTURE_SIZES)
    scenes=json.loads((ROOT/'scenes/extra.json').read_text())
    q=[(s,j) for s in scenes if s['ui'] in ('zh','dual') for j in range(len(s['targets']))]
    random.Random(20261215).shuffle(q)
    assert len(q)==96
    with a.out.open('x',encoding='utf8') as f:
        for i,(s,j) in enumerate(q):
            text=instruction(s['targets'][j]['english'],'zh')
            raw=(ROOT/'scenes'/(s['id']+'.jpg')).read_bytes()
            assert hashlib.sha256(raw).hexdigest()==s['sha256']
            d=virtual(model,raw,text)
            cond="subtitle" if s['ui']=="dual" else "translate"
            f.write(json.dumps(dict(scene=s['id'],j=j,lang='zh',condition=cond,instruction=text,**d),ensure_ascii=False)+'\n')
            f.flush()
            if (i+1)%12==0:print(i+1,flush=True)
