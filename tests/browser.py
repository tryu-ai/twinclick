"""Network-free browser checks on all original fixtures. Requires Playwright and Chrome."""
from pathlib import Path
import json
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
def audit(p):
    p.goto((ROOT/"index.html").as_uri()+"#zh")
    def get(k):return p.locator('#'+k).inner_text()
    def check():
        assert p.evaluate("document.documentElement.scrollWidth<=innerWidth+1"),p.viewport_size
        assert p.locator("button.spot").count()==48
    assert get('rate1')=='30 /48' and get('rate2')=='43 /48'
    check()
    p.locator("#next").click();assert "02 / 48"==get("idx");p.locator("#prev").click()
    p.locator("#diff").click();assert get("idx")!="01 / 48"
    p.locator("#play").click()
    p.locator("#a .view").click(position={"x":3,"y":4});assert "没有" in get("you")
    for i,(a,b) in enumerate([(30,43),(30,45),(35,48),(33,35),(31,30),(31,33),(31,31),(31,12)]):
        p.locator("#presets button").nth(i).click()
        assert int(get("rate1").split()[0])==a and int(get("rate2").split()[0])==b
        check()
    p.locator("#language").click()
    assert get("language")=="中文"
    p.locator("#methods").click()
    assert p.locator("#how").get_attribute('open') is not None
    p.locator('#controls select').first.select_option('0')
    p.locator('#controls select').nth(1).select_option('new-zh')
    assert get("rate1")=="32 /48"
    check()
    if p.viewport_size["width"]==1320:
        # Independently exercise every combination available in the local replay.
        total=p.evaluate("""async()=>{let hits=0;
        for(const g of groups)for(const a of g)for(const b of g)if(a!==b){
         pair(a,b);
         for(let k=0;k<keys.length;k++){
          choose(k,false);
          if(document.querySelectorAll('.spot[aria-pressed=true]').length!==1)throw Error("index");
          for(let [side,s] of [["a",a],["b",b]]){
            let r=C(s,k),v=document.querySelector("#"+side+" .instruction");
            if(v.innerText!==r[2])throw Error("prompt");
            let pic=document.querySelector("#"+side+" img");
            if(!pic.src.endsWith(DATA.screens[r[0]].jpeg.slice(-50)))throw Error("image");
            if(!document.querySelector("#"+side+" polyline").getAttribute("points").startsWith("683,384"))throw Error("path");
            hits++;
          }
         }
        }
        return hits}""")
        assert total==(3*2+7*6+4*3)*48*2,total
        print("Pane visits",total)
def verify(p):
    for name in ["scenes","extra","held"]:
        for s in json.loads((ROOT/"scenes"/(name+".json")).read_text()):
            p.goto((ROOT/"scenes"/(s["id"]+".html")).as_uri())
            actual=p.eval_on_selector_all('button','''xs=>xs.map(x=>{let r=x.getBoundingClientRect();return [r.x,r.y,r.width,r.height]})''')
            assert actual==[t['rect'] for t in s['targets']]
    print("32 fixture geometries passed")
if __name__=='__main__':
    errors=[];calls=[]
    with sync_playwright() as runner:
        b=runner.chromium.launch(channel='chrome')
        for width in (320,390,765,1320):
            p=b.new_page(viewport={'width':width,'height':905},locale='zh-CN',offline=True)
            p.set_default_timeout(8000)
            p.on("pageerror",lambda e:errors.append(str(e)))
            p.on("request",lambda r:calls.append(r.url) if r.url.startswith('http') else None)
            audit(p)
            print(width,'passed',flush=True)
            if width==1320:verify(p)
            p.close()
        b.close()
    assert not errors,errors
    assert not calls,calls
