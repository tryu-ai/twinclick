"""Independent layouts for a paired five-condition follow-up. Generate synthetic pages only."""
from pathlib import Path
import json,hashlib
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
TESTS=[
("office",("Work calendar","工作日历"),("November planning","十一月工作安排"),[
 ("Today","今天"),("Tomorrow","明天"),("Day view","日视图"),("Week view","周视图"),
 ("Add meeting","添加会议"),("Add reminder","添加提醒"),("Find room","查找会议室"),("Invite guests","邀请来宾"),
 ("Availability","查看空闲"),("My calendars","我的日历"),("Settings","偏好设置"),("Sync","同步日历")]),
("course",("Course library","课程中心"),("The architecture of cities","城市建筑史"),[
 ("Overview","课程概览"),("My notes","我的笔记"),("Lesson list","课程列表"),("Forum","课堂讨论"),
 ("Previous lesson","上一课"),("Next lesson","下一课"),("Transcript","查看讲稿"),("Captions","字幕选项"),
 ("Take quiz","开始测验"),("Ask tutor","提问老师"),("Practice","课后练习"),("Continue","继续学习")]),
("shipping",("Delivery desk","发货工作台"),("Warehouse south","南区仓库"),[
 ("New shipment","创建运单"),("Pending pickup","等待揽收"),("In transit","运输途中"),("Delivered","已签收"),
 ("Packing list","装箱清单"),("Return label","退货标签"),("Track parcel","跟踪包裹"),("Edit address","编辑地址"),
 ("Weigh parcel","包裹称重"),("Choose carrier","选择承运商"),("Print waybill","打印运单"),("Download list","下载列表")]),
("journey",("Day trips","周边旅行"),("Explore the coast","去海边走走"),[
 ("Trains","火车"),("Coaches","长途汽车"),("Ferries","渡轮"),("Bicycles","自行车"),
 ("Morning","上午出发"),("Afternoon","下午出发"),("Evening","傍晚出发"),("Any time","不限时间"),
 ("Fastest","用时最短"),("Cheapest","票价最低"),("Fewest stops","停靠最少"),("Direct only","仅看直达")])]
def rects(key):
    if key=='office': return [(369+j*218,130,197,61) for j in range(4)]+[(41,124+j*102,228,70) for j in range(4)]+[(344+j*242,588,219,60) for j in range(4)]
    if key=='course': return [(61+j*204,117,188,62) for j in range(4)]+[(60+j*221,611,195,67) for j in range(4)]+[(996,242+j*105,299,74) for j in range(4)]
    if key=='shipping':return [(44+j*332,124,282,72) for j in range(4)]+[(80+(j%2)*255,338+(j//2)*131,225,85) for j in range(4)]+[(776+(j%2)*255,338+(j//2)*131,225,85) for j in range(4)]
    return [(127+(j%4)*284,246+(j//4)*155,259,74) for j in range(12)]
def canvas(test,mode):
    name,t,sub,labels=test
    i=0 if mode=='en' else 1
    b=rects(name)
    bg,fg,accent,act,box={"office":('#eff3f9','#1d355b','#3246ba','#fff','#fff'),"course":('#161f28','#eff5ff','#d9f295','#16242a','#243340'),"shipping":('#f2f6f4','#1e3441','#123e4b','#e5f7fc','#fff'),"journey":('#f5eee9','#33221a','#a13d2b','#fff','#fffdf9')}[name]
    size=23 if mode=='large' else 17
    pieces=[f'''<!doctype html><html lang="{'zh-CN' if i else 'en'}"><meta charset=utf-8><meta http-equiv="Content-Security-Policy" content="default-src 'none';style-src 'unsafe-inline'"><title>{t[i]}</title>
<style>*{{box-sizing:border-box}}body{{margin:0;background:{bg};color:{fg};font:17px -apple-system,BlinkMacSystemFont,'PingFang SC','Microsoft YaHei',Arial,sans-serif}}button,div{{position:absolute;display:flex;align-items:center;overflow:hidden;white-space:nowrap}}button{{flex-direction:column;justify-content:center;gap:2px;color:inherit;background:{box};border:1px solid #8b9eb477;box-shadow:0 2px 3px #0001;border-radius:{'38' if name=='journey' else '11'}px;font:inherit;font-size:{size}px;font-weight:600;line-height:1.2}}small{{font-size:13px;font-weight:500}}.on{{background:{accent};color:{act};border-color:transparent}}</style><body>''']
    def part(x,y,w,h,text="",base="transparent",style=""):
        pieces.append(f'<div style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{base};border-radius:10px;{style}">{text}</div>')
    part(48,17,535,65,t[i],style='font-size:29px;font-weight:700')
    part(603,20,706,61,sub[i],style='font-size:21px;font-weight:600;justify-content:flex-end')
    if name=='office':
        for j in range(7):
            x=344+j*139;part(x,240,126,293,"",box);part(x+13,251,80,52,str(j+9),style="font-size:22px;font-weight:640")
            for m in range((j*5)%3+1):part(x+15,327+m*55,96,22,'',['#edcb7e','#91cbd1','#bfa3d8'][m])
    if name=='course':
        part(60,215,859,357,"","#3c525f");part(103,247,453,55,"04 / 12",style="font:500 23px monospace")
        part(106,300,784,128,sub[i],style="font:600 51px Georgia,serif")
        part(106,510,740,6,"","#a1b4c3");part(106,510,315,6,"",accent)
        part(996,162,325,54,('Study tools','学习工具')[i],style='font-size:21px')
    if name=="shipping":
        for j in (0,1):
            x=44+696*j;part(x,239,563,374,"",box)
            part(x+39,255,476,49,(('Shipment details','运单详情'),('Dispatch','发货操作'))[j][i],style="font-size:23px;font-weight:650")
            part(x+40,635,475,46,"WH · 0563 / 0"+str(j+1),style="font:16px monospace")
    if name=='journey':
        for j in range(3):
            part(132,182+155*j,1000,47,[('Getting there','交通方式'),('Start time','出发时段'),('Sort options','排序偏好')][j][i],style='font-size:22px;font-weight:640')
    for j,(x,y,w,h) in enumerate(b):
        text=labels[j][i]
        if mode=='dual': text+='<small>'+labels[j][0]+'</small>'
        pieces.append(f'<button class="{"on" if j in (0,5,11) else ""}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">{text}</button>')
    return "".join(pieces)+"</body></html>"
def render():
    out=ROOT/'scenes';meta=[]
    with sync_playwright() as pw:
        b=pw.chromium.launch(channel='chrome')
        p=b.new_page(viewport={'width':1366,'height':768},device_scale_factor=1,locale='en-US',offline=True)
        for test in TESTS:
            key=test[0]
            for mode in ['zh','large','dual','en']:
                name=key+'-'+mode;file=out/(name+'.html');file.write_text(canvas(test,mode),encoding='utf8')
                p.goto(file.resolve().as_uri());p.evaluate("document.fonts.ready")
                actual=p.eval_on_selector_all('button','''xs=>xs.map(x=>{let r=x.getBoundingClientRect(); if(x.scrollWidth>x.clientWidth||x.scrollHeight>x.clientHeight)throw Error(x.innerText);return [r.x,r.y,r.width,r.height]})''')
                assert actual==list(map(list,rects(key)))
                raw=p.screenshot(type='jpeg',quality=90,path=file.with_suffix('.jpg'))
                meta.append(dict(id=name,group=key,ui=mode,title=test[1][0 if mode=='en' else 1],targets=[dict(label=labels[0 if mode=='en' else 1],english=labels[0],rect=r) for r,labels in zip(actual,test[3])],sha256=hashlib.sha256(raw).hexdigest()))
        b.close()
    (out/'extra.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
if __name__=='__main__':render()
