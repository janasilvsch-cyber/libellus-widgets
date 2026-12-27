"""Hermes widget camera: films live Libellus widgets by stepping their clock (no screen recording, no dropped frames)."""
import sys, subprocess, math
from playwright.sync_api import sync_playwright
BASE="http://localhost:8123/"
SHIM="""(()=>{const RD=Date;let off=%d-RD.now(),T0=RD.now(),T=0,day=0,id=1;const q=new Map();
function now(){return T0+off+T+day}
function D(){const x=[].slice.call(arguments);if(!(this instanceof D))return new RD(now()).toString();return x.length?new RD(...x):new RD(now())}
D.prototype=RD.prototype;D.now=now;D.UTC=RD.UTC;D.parse=RD.parse;window.Date=D;performance.now=()=>T;
window.setTimeout=(f,d,...a)=>{q.set(id,{f:()=>f(...a),t:T+(d||0)});return id++};
window.setInterval=(f,d,...a)=>{q.set(id,{f:()=>f(...a),t:T+d,e:Math.max(d,1)});return id++};
window.clearTimeout=window.clearInterval=i=>q.delete(i);
window.requestAnimationFrame=f=>{q.set(id,{f:()=>f(T),t:T+1});return id++};
const seen=new WeakMap();
window.__adv=dt=>{const end=T+dt;for(let g=0;g<4000;g++){let b=null,bi=0;for(const[i,x]of q)if(x.t<=end&&(!b||x.t<b.t)){b=x;bi=i}if(!b)break;T=Math.max(T,b.t);if(b.e)b.t+=b.e;else q.delete(bi);b.f()}T=end;
 document.documentElement.getBoundingClientRect();
 for(const a of document.getAnimations()){const s=seen.has(a)?seen.get(a)+dt:0;seen.set(a,s);const e=a.effect.getComputedTiming().endTime;a.pause();if(s>=e&&isFinite(e)){try{a.finish()}catch(_){a.currentTime=e}}else a.currentTime=s}};
window.__day=ms=>{day=ms};window.__fire=()=>{for(const x of q.values())if(x.e)x.f()};})()"""
import datetime as dt, zoneinfo
def ms(s): return int(dt.datetime.fromisoformat(s).replace(tzinfo=zoneinfo.ZoneInfo("America/Toronto")).timestamp()*1000)
ease=lambda u:.5-.5*math.cos(math.pi*min(max(u,0),1))
class Cam:
    def __init__(s,b,name,url,at,vw,vh,pre=2500,css="",init=""):
        s.c=b.new_context(viewport={"width":vw,"height":vh},device_scale_factor=1080/vw,color_scheme="dark",timezone_id="America/Toronto",locale="en-US")
        s.p=s.c.new_page(); s.p.add_init_script(SHIM%ms(at)); 
        if init: s.p.add_init_script(init)
        s.p.goto(BASE+url); s.p.add_style_tag(content=".lb-tg,.lb-toast,.cta{display:none!important}"+css); s.p.evaluate("document.fonts.ready"); s.p.wait_for_timeout(900)
        if pre: s.p.evaluate("d=>{for(let i=0;i<d/50;i++)__adv(50)}",pre)
        H=round(1080*vh/vw/2)*2
        s.H=H; s.n=0; s.name=name
        s.ff=subprocess.Popen(["ffmpeg","-v","error","-y","-f","image2pipe","-c:v","mjpeg","-r","30","-i","-","-vf",f"scale=1080:{H}","-c:v","libx264","-preset","veryfast","-crf","8","-pix_fmt","yuv444p",f"clips/{name}.mp4"],stdin=subprocess.PIPE)
    def js(s,x,*a): return s.p.evaluate(x,*a)
    def run(s,sec,rate=1,each=None):
        N=round(sec*30)
        for i in range(N):
            if each: each((i+1)/N)
            s.js("d=>__adv(d)",1000/30*rate)
            s.ff.stdin.write(s.p.screenshot(type="jpeg",quality=96)); s.n+=1
    def done(s): s.ff.stdin.close(); s.ff.wait(); s.c.close(); print(s.name,s.n/30,"s",s.H,flush=True)
DAY=864e5
def luna(b):
    c=Cam(b,"luna","luna/","2026-12-23T20:28",360,400)
    def at(d): c.js("d=>{__day(d);__fire()}",d*DAY)
    c.run(1.1)
    c.run(1.2,each=lambda u:at(-14.9*ease(u)))
    c.run(4.0,each=lambda u:at(-14.9*(1-ease(u))))
    at(0); c.run(2.5); c.done()
def sigil(b):
    c=Cam(b,"sigil","sigillum/?text=I%20choose%20courage%20this%20year&square=saturn","2026-12-24T12:30",480,560)
    c.run(1.1)
    for i in range(3): c.js("document.getElementById('sq').click()"); c.run(2.5,rate=1.25)
    c.done()
def candle(b):
    c=Cam(b,"candle","candela/?burn=20","2026-12-25T21:00",330,400,css="#candle,#candle *{transition:none!important}")
    c.run(.9)
    st={"e":0}
    # time-lapse: the clock (not the flame) runs fast; 18 of the 20 minutes pass in 4.6 s
    c.run(4.6,each=lambda u:c.js("d=>{__day(d);__fire()}",18*60000*ease(u)))
    c.run(.5); c.js("document.getElementById('stage').click()"); c.run(1.5)
    c.js("__day(0);document.getElementById('stage').click()"); c.run(1.3); c.done()
def anni(b):
    c=Cam(b,"anni","anni/?year=2027","2026-12-26T12:30",400,450)
    def go(m,d):
        c.js("""([m,d])=>{const a=document.getElementById('mo'),b=document.getElementById('dy');document.getElementById('card').classList.contains('open');a.value=m;a.onchange();b.value=d;b.onchange();document.getElementById('go').click()}""",[m,d])
    go(3,14); c.run(4.3)
    c.js("document.getElementById('dy').onchange()"); c.run(.35)
    go(9,2); c.run(3.95); c.done()
def mensis(b):
    c=Cam(b,"mensis_year","mensis/?year=2027&demo=1","2026-12-27T12:30",440,500,pre=5700)
    c.run(4.6); c.done()
    c=Cam(b,"mensis_jan","mensis/?m=2027-01","2026-12-27T12:30",440,500,pre=0); c.run(2.0); c.done()
    c=Cam(b,"mensis_aug","mensis/?m=2027-08","2026-12-27T12:30",440,500,pre=0); c.run(2.4); c.done()
def eclipsis(b):
    c=Cam(b,"eclipsis","eclipsis/","2026-12-27T19:30",400,450,pre=2000)
    print(c.js("[...document.querySelectorAll('#dots i')].map(x=>x.title)"))
    n=5
    for i in range(n):
        c.js("i=>document.querySelectorAll('#dots i')[i].click()",i); 
        if i==0: c.js("for(let k=0;k<30;k++)__adv(50)")
        c.run(1.45 if i<n-1 else 2.4)
        if i==0: pass
    c.done()
def auto(b):
    # each time-lapses its own clock
    def lapse(name,url,at,vw,vh,hours,sec):
        c=Cam(b,name,url,at,vw,vh)
        c.run(sec,each=lambda u:c.js("d=>{__day(d);__fire()}",hours*36e5*u)); c.done()
    lapse("caelum","caelum/","2026-12-25T19:30",480,560,24*9,3.4)
    lapse("horae","horae/?lat=43.7&lon=-79.4","2026-12-25T17:00",480,560,9,2.0)
    lapse("rota","rota/","2026-12-25T12:00",480,560,24*30,2.0)
    lapse("retro","retro/","2026-12-27T12:00",400,466,24*20,2.4)
S={"luna":luna,"sigil":sigil,"candle":candle,"anni":anni,"mensis":mensis,"eclipsis":eclipsis,"auto":auto}
if __name__=="__main__":
    with sync_playwright() as p:
        b=p.chromium.launch()
        for n in sys.argv[1:] or S: S[n](b)
