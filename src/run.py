"""Use a synthetic static canvas. Input model state tuples only, no connection or client."""
import time
from pathlib import Path
from dexter_server.session import ConnectionState,JpegFrame,Observation,format_task_prompt
from dexter_server.mlx_runner import MlxRunner,mx
from dexter_server.server import CAPTURE_SIZES
import argparse
import json,hashlib,random
ROOT=Path(__file__).resolve().parents[1]

def virtual(m,im,task,x=.5,y=.5,max_steps=8):
    frame=JpegFrame.read(im);h,w=frame.hw;config=m.checkpoint
    s=ConnectionState(config,format_task_prompt(task,'pc',w,h));s.begin('local')
    pos=[x,y]+[0.]*(config.action_dim-2);steps=[];idx=0
    def observe(ask):
        nonlocal idx
        s.observe(Observation('local',frame,pos.copy(),idx,idx/config.control_hz,ask))
        idx+=1
    observe(True)
    for j in range(max_steps):
        call=s.take_call()
        if not call: raise ValueError('bad frame')
        start=time.monotonic()
        res=m.run(call.fire)
        row=dict(time=round(time.monotonic()-start,4),status=[round(float(v),5) for v in res.task_status],path=[])
        steps.append(row)
        for i,item in enumerate(res.actions.tolist()):
            pos=item
            xy=[round(pos[0]*w,2),round(pos[1]*h,2)]
            row['path'].append(xy)
            if pos[2]>=.5:return dict(reason='click',point=xy,steps=steps)
            if pos[3]>=.5 or abs(pos[4])>=.5:return dict(reason='other',point=xy,steps=steps)
            observe(i==len(res.actions)-1)
        if res.task_status[1]>=.9:return dict(reason='finished',steps=steps)
        if res.task_status[2]>=.9:return dict(reason='impossible',steps=steps)
    return dict(reason='limit',steps=steps)
def instruction(text,loc):
    return ('Click the "'+text+'" button.') if loc=='en' else ('点击“'+text+'”按钮。')
def go(args):
    scenes=json.loads((ROOT/'scenes/scenes.json').read_text())
    model=MlxRunner.load(args.model.resolve(),mx.bfloat16,CAPTURE_SIZES)
    q=[(s,j,lang) for s in scenes for j in range(len(s['targets'])) for lang in ['en','zh']]
    random.Random(20261213).shuffle(q)
    assert len(q)==192 and model.checkpoint.control_hz==30 and model.checkpoint.chunk_size==4
    print('Running',len(q),'offline cases',flush=True)
    with args.out.open('x',encoding='utf-8') as out:
        for i,(scene,j,lang) in enumerate(q):
            im=(ROOT/'scenes'/(scene['id']+'.jpg')).read_bytes()
            assert hashlib.sha256(im).hexdigest()==scene['sha256']
            text=instruction(scene['targets'][j]['label'],lang)
            raw=virtual(model,im,text)
            out.write(json.dumps(dict(scene=scene['id'],j=j,lang=lang,instruction=text,**raw),ensure_ascii=False)+'\n')
            out.flush()
            if (i+1)%12==0:print(i+1,flush=True)
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('model',type=Path)
    ap.add_argument('out',type=Path)
    go(ap.parse_args())
