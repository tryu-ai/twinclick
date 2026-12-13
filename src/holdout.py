"""Paired, pre-specified follow-up. Scoring lives in a separate script."""
from run import ROOT, virtual, MlxRunner, mx, CAPTURE_SIZES, json, random, hashlib, instruction, argparse, Path
def main(model_dir,outfile):
    scenes=json.loads((ROOT/'scenes/held.json').read_text())
    model=MlxRunner.load(model_dir.resolve(),mx.bfloat16,CAPTURE_SIZES)
    q=[(s,j,cond) for s in scenes for j in range(len(s['targets'])) for cond in (['new-zh'] if s['ui']=='zh' else ['new-dual','new-subtitle'])]
    random.Random(20261216).shuffle(q)
    assert len(q)==144
    with outfile.open('x',encoding='utf8') as f:
        for i,(s,j,cond) in enumerate(q):
            target=s['targets'][j];text=instruction(target['label'],'zh')
            if cond=='new-subtitle':text=instruction(target['english'],'zh')
            raw=(ROOT/'scenes'/(s['id']+'.jpg')).read_bytes()
            assert hashlib.sha256(raw).hexdigest()==s['sha256']
            d=virtual(model,raw,text)
            f.write(json.dumps(dict(scene=s['id'],j=j,lang='zh',condition=cond,instruction=text,**d),ensure_ascii=False)+'\n')
            f.flush()
            if (i+1)%16==0:print(i+1,flush=True)
if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('model',type=Path)
    cli.add_argument('out',type=Path)
    a=cli.parse_args();main(a.model,a.out)
