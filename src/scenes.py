"""Generate fixed geometry bilingual test surfaces in a local browser, without OS capture."""
import json,hashlib
from pathlib import Path
from html import escape as esc
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
SCENES=[
("folders",("Project files","项目文件"),("Make space for the new issue","为新一期清出空间"),[
 ("New folder","新建文件夹"),("Upload files","上传文件"),("Select all","全选"),("Sort by date","按日期排序"),
 ("Move to archive","移至归档"),("Copy link","复制链接"),("Export PDF","导出文档"),("Add note","添加备注"),
 ("Share folder","共享文件夹"),("View history","查看历史"),("Rename","重命名"),("Open preview","打开预览")]),
("supply",("Inventory","库存管理"),("Stockroom A","一号仓"),[
 ("In stock","有库存"),("Low stock","库存预警"),("Out of stock","缺货"),("All products","全部商品"),
 ("Add product","新增商品"),("Edit details","编辑详情"),("Import table","导入表格"),("Export table","导出表格"),
 ("Price history","价格历史"),("Adjust stock","调整库存"),("Create order","创建订单"),("Print label","打印标签")]),
("studio",("Studio desk","声音工作室"),("Midnight at the pier","午夜的码头"),[
 ("New session","新建工程"),("Save as","另存为"),("Undo","撤销"),("Redo","重做"),
 ("Mute track","静音轨道"),("Solo track","独奏轨道"),("Add effect","添加效果"),("Add track","添加轨道"),
 ("Loop","循环播放"),("Play","播放"),("Pause","暂停"),("Export audio","导出音频")]),
("events",("Weekend listings","周末活动"),("Find your next workshop","找一场有趣的工作坊"),[
 ("This week","本周"),("Next week","下周"),("This month","本月"),("Next month","下月"),
 ("Photography","摄影"),("Ceramics","陶艺"),("Printmaking","版画"),("Drawing","绘画"),
 ("Show on map","地图查看"),("List view","列表查看"),("Saved events","收藏活动"),("Clear filters","清除筛选")])]
def geometry(key):
    if key=="folders":
        return [(x,30,w,44) for x,w in ((935,172),(1120,186))]+[(x,191,170,43) for x in (64,250)]+[(465+i%4*211,341+i//4*182,188,44) for i in range(8)]
    if key=="supply":
        return [(38,183+i*69,182,50) for i in range(4)]+[(330+(i%4)*245,225+(i//4)*302,192,52) for i in range(8)]
    if key=="studio":
        return [(38+i*161,25,147,40) for i in range(4)]+[(44,201+(i*64),168,42) for i in range(4)]+[(525+i*197,647,174,51) for i in range(4)]
    return [(141+i*272,260,258,49) for i in range(4)]+[(141+i*272,399,258,95) for i in range(4)]+[(141+i*272,605,258,51) for i in range(4)]
def make(s,lang):
    key,title,subtitle,buttons=s
    g=geometry(key)
    if lang not in (0,1) or len(g)!=12: raise ValueError(key)
    def i(a,b):return [a,b][lang]
    tone={"folders":"#2059d8","supply":"#14765d","studio":"#b9ef7e","events":"#903729"}[key]
    dark=key=="studio"
    bg={"folders":"#f3f6fc","supply":"#edf2ee","studio":"#191d27","events":"#f8f4e7"}[key]
    fg="#ecf1fa" if dark else "#182e38"
    accent="#313a4a" if dark else "white"
    parts=[f"""<!doctype html><html lang="{i('en','zh-CN')}"><meta charset=utf-8><meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'"><title>{esc(title[lang])}</title>
<style>*{{box-sizing:border-box}}body{{margin:0;width:1366px;height:768px;overflow:hidden;background:{bg};color:{fg};font:17px -apple-system,BlinkMacSystemFont,"PingFang SC","Microsoft YaHei",Arial,sans-serif}} div,button{{position:absolute;display:flex;align-items:center;white-space:nowrap;overflow:hidden}}button{{color:inherit;background:{accent};font:600 17px -apple-system,BlinkMacSystemFont,"PingFang SC","Microsoft YaHei",Arial,sans-serif;border:1px solid #8e9baf88;border-radius:9px;justify-content:center;cursor:pointer;box-shadow:0 2px 2px #13284007}}.hi{{background:{tone};color:{'#112717' if dark else '#fff'};border-color:transparent}}.group{{font-family:ui-monospace,monospace;font-size:14px;letter-spacing:1px}}</style><body>"""]
    def rect(x,y,w,h,text="",color="transparent",style=""):
        parts.append(f'<div style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{color};{style}">{esc(text)}</div>')
    if key=="folders":
        rect(0,0,1366,101,"","white");rect(55,18,580,64,title[lang],style="font-size:29px;font-weight:700")
        rect(64,117,1030,55,subtitle[lang],style="font-size:24px;font-weight:600")
        rect(63,273,339,363,"","#dbe7fa","border-radius:14px")
        rect(91,297,282,50,i("Coastal review","海岸季刊"),style="font-size:28px;font-weight:660")
        rect(92,362,264,30,i("Vol. 06   /   Edition 03","第 6 卷   /   第 3 期"));rect(91,477,217,100,"36.0 GB",style="font:600 46px monospace")
        for j,name in enumerate([i("Selected items","已选文件"),i("Folder actions","文件夹操作")]):
            y=271+j*182;rect(439,y,875,151,"","white","border-radius:14px");rect(466,y+14,400,36,name,style="font-weight:620")
        highlights={1,6}
    elif key=="supply":
        rect(0,0,257,768,"","#113a33");rect(36,36,194,60,title[lang],style="font-size:26px;color:white;font-weight:700")
        rect(326,41,900,65,subtitle[lang],style="font-size:39px;font-weight:700")
        for j,name in enumerate([i("Catalog tools","商品资料"),i("Quick actions","常用操作")]):
            y=155+302*j;rect(298,y,1040,197,"","white","border-radius:19px");rect(331,y+11,620,45,name,style="font-size:20px;font-weight:650")
        for j,n in enumerate(["186","8","12","¥ 72.50"]):
            rect(333+j*244,364,214,71,n,style="font:520 29px monospace")
        highlights={0,4,10}
    elif key=="studio":
        rect(0,0,1366,91,"","#232b39");rect(966,25,335,40,title[lang],style="font-size:25px;font-weight:680;justify-content:flex-end")
        rect(281,106,850,55,subtitle[lang],style="font-size:26px;font-weight:610")
        for j in range(3):
            rect(278,185+j*139,1019,119,"",["#2a354f","#413342","#244345"][j],"border-radius:9px")
            for k in range(155):
                h=6+(k*k*7+j*19+k*13)%86;rect(320+k*6,245+j*139-h/2,3,h,"",["#8aa4e9","#dd95cd","#84d8b1"][j])
        rect(898,176,2,417,"","#d6e8fa");rect(48,637,450,65,"00:01:24.720",style="font:600 33px monospace")
        highlights={9}
    else:
        rect(141,40,940,42,title[lang],style="font-size:21px;color:#963928;font-weight:700");rect(141,93,1100,86,subtitle[lang],style="font-size:54px;font-weight:710")
        for y,name in [(199,i("Dates","选择日期")),(339,i("Interests","兴趣主题")),(543,i("More options","更多选项"))]:
            rect(141,y,970,38,name,style="font-weight:620")
        highlights={0,4,8}
    for j,(label,(x,y,w,h)) in enumerate(zip(buttons,g)):
        name=esc(label[lang]);parts.append(f'<button type="button" class="{"hi" if j in highlights else ""}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">{name}</button>')
    return "".join(parts)+"</body></html>"
def render():
    out=ROOT/"scenes";out.mkdir(exist_ok=True)
    meta=[]
    with sync_playwright() as s:
        chrome=s.chromium.launch(channel='chrome')
        p=chrome.new_page(viewport={'width':1366,'height':768},device_scale_factor=1,locale="en-US",offline=True)
        for item in SCENES:
            name=item[0]
            for li,loc in enumerate(("en","zh")):
                file=out/(name+'-'+loc+'.html')
                file.write_text(make(item,li),encoding="utf8")
                p.goto(file.resolve().as_uri());p.evaluate("document.fonts.ready")
                rects=p.eval_on_selector_all("button","buttons=>buttons.map(b=>{let r=b.getBoundingClientRect();if(b.scrollWidth>b.clientWidth||b.scrollHeight>b.clientHeight)throw Error(b.textContent);return [r.x,r.y,r.width,r.height]})")
                assert [tuple(map(int,r)) for r in rects]==geometry(name)
                data=p.screenshot(type="jpeg",quality=90,path=file.with_suffix(".jpg"))
                meta.append(dict(id=name+"-"+loc,ui=loc,group=name,title=item[1][li],targets=[{"label":entry[li],"rect":r} for entry,r in zip(item[3],rects)],sha256=hashlib.sha256(data).hexdigest()))
        chrome.close()
    (out/"scenes.json").write_text(json.dumps(meta,indent=2,ensure_ascii=False)+"\n")
if __name__=="__main__":render()
