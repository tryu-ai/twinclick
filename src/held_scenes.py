"""Four independently laid out local pages for a new test of a specific observation."""
from pathlib import Path
import hashlib,json
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
NEW=[
("desk","服务台","本周工单",["收件箱","全部工单","待分配","待回复","处理中","已解决","标记已读","分配给我","添加标签","内部备注","转交同事","查看详情"],["Inbox","All tickets","Unassigned","Waiting","In progress","Resolved","Mark read","Assign to me","Add tag","Private note","Transfer","View details"]),
("photo","光影档案","胶片与数码",["相册","人物","地点","最近浏览","收藏","回收站","向左旋转","向右旋转","裁切","调整亮度","对比原图","放映"],["Albums","People","Places","Recents","Favorites","Trash","Rotate left","Rotate right","Crop","Brightness","Compare","Slide show"]),
("music","唱片馆","夏末的爵士之夜",["唱片","艺人","排行榜","曲风","播放列表","最近收听","下载单曲","收藏专辑","分享曲目","查看歌词","相似歌曲","演出日历"],["Records","Artists","Charts","Genres","Playlists","History","Download","Save album","Share song","Lyrics","Similar songs","Concerts"]),
("books","纸上书店","旅行文学",["新书上架","畅销排行","读者推荐","独立出版","小说","散文","诗歌","传记","按评分","按销量","查看样章","加入书架"],["New titles","Best sellers","Staff picks","Indie press","Fiction","Essays","Poetry","Biography","Top rated","Most sold","Sample","Bookshelf"])]
def controls(k):
 if k=='desk':return [(18,127+j*83,195,58) for j in range(6)]+[(280+(j%3)*220,459+(j//3)*95,187,59) for j in range(6)]
 if k=='photo':return [(44+j*211,85,188,55) for j in range(6)]+[(1063,188+j*85,232,63) for j in range(6)]
 if k=='music':return [(40+j*218,75,195,49) for j in range(6)]+[(442+(j%3)*282,296+(j//3)*131,254,76) for j in range(6)]
 return [(435+j*221,25,205,54) for j in range(4)]+[(62,238+j*76,173,55) for j in range(4)]+[(348+j*242,645,219,62) for j in range(4)]
def render(test,sub):
 k,title,line,z,e=test
 bg,fg,button,hi,size,mini={'desk':('#f4f5f9','#222a49','#ffffff','#4030ba',16,12),'photo':('#161616','#ffffff','#313131','#873581',19,14),'music':('#201b38','#f4f0ff','#382d51','#714ddd',15,11),'books':('#faefe1','#462321','#fffefa','#a32915',18,13)}[k]
 out=[f"""<!doctype html><html lang=zh-CN><meta charset=utf-8><meta http-equiv="Content-Security-Policy" content="default-src 'none';style-src 'unsafe-inline'"><title>{title}</title><style>*{{box-sizing:border-box}}body{{margin:0;background:{bg};color:{fg};font:17px -apple-system,BlinkMacSystemFont,"PingFang SC","Microsoft YaHei",Arial,sans-serif}}div,button{{position:absolute;display:flex;align-items:center;white-space:nowrap;overflow:hidden}}button{{background:{button};color:inherit;border:1px solid #8093a355;justify-content:center;font:inherit;font-weight:550;font-size:{size}px;flex-direction:column;gap:1px;border-radius:{26 if k=='music' else 7}px}}small{{font-size:{mini}px}}.hi{{background:{hi};color:#fff}}</style><body>"""]
 def part(x,y,w,h,text='',base='transparent',style=''):
  out.append(f'<div style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{base};{style}">{text}</div>')
 part(43,12,331,59,title,style="font-weight:720;font-size:28px")
 if k=='desk':
  part(254,43,1040,64,line,style="font-size:32px;font-weight:640")
  for j in range(4):
   y=136+j*58;part(272,y,1011,54,"",button);part(294,y,152,54,"SR-019"+str(j));part(464,y,444,54,["物流跟进","发票咨询","系统设置","账号合并"][j]);part(1105,y,129,54,['09:30','10:46','12:07','17:20'][j])
  part(274,385,314,47,"SR-0192 · 系统设置",style="font-weight:650")
 elif k=='photo':
  part(47,163,600,62,line,style="font-size:27px;font-weight:610")
  for j in range(6):
   x=47+j%3*328;y=235+j//3*237
   part(x,y,307,193,"",["linear-gradient(160deg,#558ba6,#e9a25a)","linear-gradient(50deg,#337b6c,#bfb956)","linear-gradient(120deg,#472a4b,#ea8275)"][j%3])
   part(x+14,y+146,207,36,"F 0"+str(j+1),style="font:18px monospace;color:#fff")
 elif k=='music':
  part(51,193,322,322,'','repeating-radial-gradient(circle,#131322 0 6px,#232249 7px 9px)','border-radius:50%')
  part(166,307,94,94,'','#e89264','border-radius:50%')
  part(446,166,855,75,line,style="font-weight:600;font-size:40px")
  part(59,650,1203,5,"","#4e5270");part(59,650,525,5,"","#bb9deb");part(59,602,302,40,"02:14   /   05:10")
 else:
  part(62,134,751,70,line,style="font-weight:670;font-size:36px")
  for j in range(4):
   x=355+242*j;part(x,245,192,282,'',['#a2443b','#1b655d','#1e4459','#a26a1c'][j]);part(x+26,268,130,100,['风的来信','月光海岸','山野四季','沿途的灯'][j],style="font-size:22px;color:white");part(x,542,185,44,"¥ "+str([32,57,64,41][j])+".00")
 for j,(x,y,w,h) in enumerate(controls(k)):
  msg=z[j]+('<small>'+e[j]+'</small>' if sub else '')
  out.append(f'<button class="{"hi" if j in [1,8] else ""}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">{msg}</button>')
 return ''.join(out)+'</body></html>'
if __name__=='__main__':
 out=ROOT/'scenes';meta=[]
 with sync_playwright() as pw:
  b=pw.chromium.launch(channel='chrome');p=b.new_page(viewport={'width':1366,'height':768},device_scale_factor=1,locale='en-US',offline=True)
  for test in NEW:
   k=test[0]
   for ui in ('zh','dual'):
    tag=k+'-'+ui;file=out/(tag+'.html');file.write_text(render(test,ui=='dual'),encoding='utf8')
    p.goto(file.resolve().as_uri());p.evaluate("document.fonts.ready")
    boxes=p.eval_on_selector_all('button','''xs=>xs.map(x=>{let r=x.getBoundingClientRect(); if(x.scrollWidth>x.clientWidth||x.scrollHeight>x.clientHeight)throw Error(x.innerText);return [r.x,r.y,r.width,r.height]})''')
    assert boxes==list(map(list,controls(k)))
    raw=p.screenshot(type='jpeg',quality=90,path=file.with_suffix('.jpg'))
    meta.append(dict(id=tag,group=k,ui=ui,title=test[1],targets=[dict(label=z,english=e,rect=r) for z,e,r in zip(test[3],test[4],boxes)],sha256=hashlib.sha256(raw).hexdigest()))
  b.close()
 (out/'held.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
