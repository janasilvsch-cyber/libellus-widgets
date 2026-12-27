from playwright.sync_api import sync_playwright
import film, os, json
os.makedirs("stills27",exist_ok=True)
U=[("anniback","anni/?year=2027","2026-12-29T12:30",400,450,None),("anni","anni/?year=2027","2026-12-29T12:30",400,450,"anni"),("mensyear","mensis/?year=2027","2026-12-31T12:30",440,500,None),("mensjan","mensis/?m=2027-01","2027-01-01T12:30",440,440,None),("hora","pomodoro/","2027-01-02T12:30",360,360,None),("lunanew","luna/","2027-01-06T20:00",360,400,None),("ecl","eclipsis/","2027-01-03T19:30",400,450,None),("candle","candela/?burn=20","2026-12-30T20:00",330,400,None),("luna","luna/","2026-12-31T20:00",360,400,None)]
with sync_playwright() as p:
    b=p.chromium.launch()
    for n,u,at,w,h,act in U:
        c=b.new_context(viewport={"width":w,"height":h},device_scale_factor=3,color_scheme="light",timezone_id="America/Toronto"); pg=c.new_page(); pg.add_init_script(film.SHIM%film.ms(at)); pg.goto(film.BASE+u+("&" if "?" in u else "?")+"theme=light"); pg.add_style_tag(content=".lb-tg,.lb-toast,.cta{display:none!important}"); pg.wait_for_timeout(800)
        if act=="anni": pg.evaluate("()=>{const a=document.getElementById('mo'),b=document.getElementById('dy');a.value=3;a.onchange();b.value=14;b.onchange();document.getElementById('go').click()}")
        pg.evaluate("()=>{for(let i=0;i<160;i++)__adv(50)}"); pg.wait_for_timeout(500); pg.evaluate("()=>{for(let i=0;i<20;i++)__adv(50)}"); pg.screenshot(path=f"stills27/{n}.png"); c.close()
    c=b.new_context(viewport={"width":440,"height":500},timezone_id="America/Toronto"); pg=c.new_page()
    for m in range(1,13):
        pg.goto(film.BASE+f"mensis/?m=2027-{m:02d}"); pg.wait_for_timeout(500); t=pg.evaluate("document.body.innerText").split("\n"); i=max(k for k,x in enumerate(t) if x.strip().isdigit()); print(m," ".join(t[i+1:])[:230])
