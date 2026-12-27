import sys
from capture import *
B="https://bevel-harrier-f06.notion.site/"
D={"dash":(B+"Libellus-8dc44d7ab53583e2806b017d668886ca",{"floor":(425,860,250,290),"score":(98,1650,982,190),"today":(98,1960,510,215),"ritual":(650,2180,335,460),"coming":(650,2650,335,260),"journal":(98,3370,900,520),"hero":(0,0,1080,1300)}),
"grim":(B+"Grimoire-6cf44d7ab53583f4942b81c574cc4b35",{"log":(98,1790,982,560),"recur":(98,2950,890,620),"deck":(98,5100,982,900),"spreads":(98,11140,890,840),"gtop":(0,300,1080,1440)})}
with sync_playwright() as pw:
    b=pw.chromium.launch()
    for k in sys.argv[1:]:
        u,cl=D[k]
        for th in ("dark","light"):
            c={**DEF,"settle_ms":2500}
            ctx=b.new_context(viewport={"width":1080,"height":1920},device_scale_factor=3,color_scheme=th,reduced_motion="reduce",locale="en-US",timezone_id="America/Toronto")
            p=ctx.new_page();p.goto(u,timeout=45000);ready(p,c)
            for y in range(0,min(height(p),12000)+960,960): scroll(p,y=y);p.wait_for_timeout(350)
            scroll(p,y=0);p.wait_for_timeout(1500)
            p.set_viewport_size({"width":1080,"height":min(height(p),12000)});p.wait_for_timeout(5000)
            for n,(x,y,w,h) in cl.items():
                p.screenshot(path=f"det/{k}_{n}_{th}.png",clip=dict(x=x,y=y,width=w,height=h),animations="disabled",caret="hide")
            ctx.close();print(k,th,flush=True)
