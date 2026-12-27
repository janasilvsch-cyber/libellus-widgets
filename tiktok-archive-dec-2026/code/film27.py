import film; from film import *; import sys
def cam(b,name,url,at,w,h,scheme="light",**k):
    # same camera, light or dark
    o=b.new_context
    class B: 
        def new_context(s,**kw): kw["color_scheme"]=scheme; return o(**kw)
    return Cam(B(),name,url+("&" if "?" in url else "?")+"theme="+scheme,at,w,h,**k)
def f01(b):
    c=cam(b,"n01","luna/","2026-12-28T20:00",360,400,"dark"); base=ms("2026-12-28T20:00")
    def at(m): c.js("d=>{__day(d);__fire()}",m-base)
    c.run(1.9,each=lambda u:at(base-24*DAY*ease(u)))
    for x in ["2001-07-14T22:00","2003-11-08T20:13","2004-03-22T22:00"]: at(ms(x)); c.run(1.45)
    c.run(1.0,each=lambda u:at(base-14*DAY*(1-ease(u)))); at(base); c.run(1.55); c.done()
def f03(b):
    c=cam(b,"n03","annus/","2026-12-29T12:30",440,500); g=lambda n:c.js("d=>{__day(d);__fire()}",-n*DAY)
    c.run(1.0); c.run(.7,each=lambda u:g(round(362*ease(u)))); c.run(5.2,each=lambda u:g(round(362*(1-ease(u))))); g(0); c.run(1.8); c.done()
def f07(b):
    T="I finish what I start"; c=cam(b,"n07","sigillum/?square=jupiter&text="+T.replace(" ","%20"),"2026-12-31T12:30",480,560,pre=6000)
    k=[-1]
    def ty(u):
        n=round(len(T)*u)
        if n!=k[0]: k[0]=n; c.js("""v=>{const i=document.querySelector('input');i.value=v;i.dispatchEvent(new Event('input',{bubbles:true}))}""",T[:n])
    c.run(1.1); c.run(1.2,each=ty); c.run(2.2,rate=1.35)
    for i in range(2): c.js("document.getElementById('sq').click()"); c.run(2.1,rate=1.35)
    c.done()
def f09(b):
    c=cam(b,"n09","caelum/","2027-01-01T12:00",480,560); g=lambda n:c.js("d=>{__day(d);__fire()}",n*DAY); p=0
    for sec,q in((1.5,6.1),(1.5,7.4),(.3,9),(1.4,10.5),(.6,20.8),(1.5,22),(.6,30)):
        c.run(sec,each=lambda u:g(p+(q-p)*u)); p=q
    c.run(1.3); c.done()
def f11(b):
    c=cam(b,"n11","speculum/?demo=1","2027-01-02T12:30",480,380,"dark",pre=0); c.run(3.4); c.done()
def f13(b):
    c=cam(b,"n13","horae/?lat=43.7&lon=-79.4","2027-01-03T08:05",480,560); g=lambda n:c.js("d=>{__day(d);__fire()}",n*DAY)
    c.run(1.5,each=lambda u:g(-.9*(1-u)))
    for i in range(7): g(i); c.run(.8,rate=4)
    c.run(1.5,each=lambda u:g(6+1*ease(u))); c.done()
if __name__=="__main__":
    with sync_playwright() as p:
        b=p.chromium.launch()
        for n in sys.argv[1:]: globals()[n](b)
