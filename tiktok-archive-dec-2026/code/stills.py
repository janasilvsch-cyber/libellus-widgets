from film import *
import os
os.makedirs("stills",exist_ok=True)
CSS=".lb-tg,.lb-toast,.cta{display:none!important}"
def shot(b,n,url,at,vw,vh,pre=3500,js=None,after=0,theme="dark",px=1400):
    c=b.new_context(viewport={"width":vw,"height":vh},device_scale_factor=px/vw,color_scheme=theme,timezone_id="America/Toronto",locale="en-US");p=c.new_page();p.add_init_script(SHIM%ms(at));p.goto(BASE+url);p.add_style_tag(content=CSS);p.evaluate("document.fonts.ready");p.wait_for_timeout(700)
    adv="d=>{for(let i=0;i<d/50;i++)__adv(50)}"
    p.evaluate(adv,pre)
    if js: p.evaluate(js)
    if after: p.evaluate(adv,after); p.wait_for_timeout(400)
    p.screenshot(path=f"stills/{n}.png"); c.close(); print(n)
AN="()=>{const a=document.getElementById('mo'),b=document.getElementById('dy');a.value=3;a.onchange();b.value=14;b.onchange();document.getElementById('go').click()}"
if __name__=="__main__":
    with sync_playwright() as p:
        b=p.chromium.launch()
        shot(b,"luna","luna/","2026-12-23T20:28",340,360)
        shot(b,"candle","candela/?burn=20","2026-12-25T21:00",330,370,pre=300)
        shot(b,"sigil","sigillum/?text=I%20choose%20courage%20this%20year&square=jupiter","2026-12-24T12:30",480,560)
        shot(b,"anni","anni/?year=2027","2026-12-26T12:30",400,440,js=AN,after=4200)
        shot(b,"anniback","anni/?year=2027","2026-12-26T12:30",400,440)
        shot(b,"mensis","mensis/?year=2027","2026-12-27T12:30",440,500)
        shot(b,"eclipsis","eclipsis/","2026-12-27T19:30",400,440,js="()=>document.querySelectorAll('#dots i')[3].click()",after=2000)
        shot(b,"horae","horae/?lat=43.7&lon=-79.4","2026-12-28T20:15",480,560)
        shot(b,"rota","rota/","2026-12-28T20:15",480,560)
        shot(b,"caelum","caelum/","2026-12-28T20:15",480,560)
