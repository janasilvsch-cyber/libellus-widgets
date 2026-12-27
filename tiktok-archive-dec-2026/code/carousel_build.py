from playwright.sync_api import sync_playwright
import os,html
R="file:///root/w/repo/libellus-assets-upload/assets/"; S="file:///root/w/run/stills/"; P="file:///root/w/pins/jpg/"
CSS=f"""@font-face{{font-family:CG;src:url({R}fonts/CormorantGaramond-Medium.ttf);font-weight:500}}@font-face{{font-family:CG;src:url({R}fonts/CormorantGaramond-SemiBold.ttf);font-weight:600}}@font-face{{font-family:CG;src:url({R}fonts/CormorantGaramond-MediumItalic.ttf);font-weight:500;font-style:italic}}
*{{box-sizing:border-box;margin:0}}body{{width:1080px;height:1920px;font-family:CG;font-weight:500;position:relative;overflow:hidden;background:#14100c;color:#efe6d2;--a:#d6a44c;--x:#c98a7c}}
body.l{{background:#efe6d2;color:#2b2118;--a:#9a6a1c;--x:#7a2e22}}body.l::after{{content:"";position:absolute;inset:0;background:radial-gradient(ellipse at 50% 45%,transparent 55%,rgba(90,60,30,.22));pointer-events:none}}
.n{{position:absolute;right:92px;top:205px;font-size:34px;color:var(--a);letter-spacing:.1em}}
.w{{position:absolute;left:90px;right:120px;top:250px;bottom:400px;display:flex;flex-direction:column;align-items:center;text-align:center}}
h1{{font-weight:600;font-size:100px;line-height:1.08}}h2{{font-weight:600;font-size:80px;line-height:1.1}}
.k{{font-size:44px;letter-spacing:.14em;color:var(--a);margin-bottom:14px}}.b{{font-size:58px;font-style:italic;text-decoration:line-through;opacity:.62;margin-bottom:44px}}
p{{font-size:50px;line-height:1.28}}.i{{font-style:italic;color:var(--a);font-size:52px}}.x{{color:var(--x);font-style:italic;font-size:54px}}
img{{display:block}}.f{{border:3px solid #c8963e}}.g{{flex:1;display:flex;align-items:center;justify-content:center;width:100%;min-height:0;padding:44px 0}}
table{{font-size:56px;border-collapse:collapse;width:100%;text-align:left}}td{{padding:13px 10px}}td:first-child{{color:var(--a);width:130px;text-align:right;padding-right:44px}}td img{{height:92px}}"""
def img(u,s,c="f"): return f'<div class=g><img class="{c}" src="{u}" style="{s}"></div>'
T=lambda n:R+"img/"+n
def card(num,t,sub,f): return ("",f'<div class=k>{num}</div><h2>{t}</h2>{img(T(f),"height:840px")}<p class=i>{sub}</p>')
A="Libellus · link in bio"; B="search “Libellus” on Etsy"
tn={1:"magician",2:"high-priestess",3:"empress",4:"emperor",5:"hierophant",6:"lovers",7:"chariot",8:"strength",9:"hermit",10:"wheel-of-fortune",11:"justice",12:"hanged-man",13:"death",14:"temperance",15:"devil",16:"tower",17:"star",18:"moon",19:"sun",20:"judgement",21:"world",0:"fool"}
nm={k:("" if k in(8,10,11,13,14,20) else "The ")+v.replace("-"," ").title().replace("Of","of") for k,v in tn.items()}
def red(n):
    while n>22:n=sum(map(int,str(n)))
    return 0 if n==22 else n
def table(a,b): return "<table>"+"".join(f"<tr><td>{s}</td><td style='width:90px'><img src='{T(f'T{red(s+11):02d}_{tn[red(s+11)]}.jpg')}'></td><td>{nm[red(s+11)]}</td></tr>" for s in range(a,b+1))+"</table>"
def ba(b,a,im): return ("l",f'<div class=k style="color:var(--x)">BEFORE</div><div class=b>{b}</div><div class=k>AFTER</div><h2>{a}</h2>{im}')
C={
"T-1220-02-F5_full-moon-release-spread":[
 ("",f'<h1>a four-card spread for tonight’s full moon</h1>{img(S+"luna.png","height:760px","")}<p class=i>Wed 23 Dec · 8:28 pm ET · save it</p>'),
 card("1","what has come to light","what can you see now?","T18_moon.jpg"),
 card("2","what to release","what are you done holding?","T12_hanged-man.jpg"),
 card("3","what to celebrate","what went right this month?","T19_sun.jpg"),
 card("4","what to carry on","what stays as the moon wanes?","T17_star.jpg"),
 ("",f'<h2>log it, and the moon writes itself in</h2>{img(P+"log2.jpg","width:870px")}<p class=i>set the date, the phase fills in</p>'),
 ("",f'<h2>this spread and ten more, in your Notion</h2>{img(P+"spreadcard.jpg","width:760px")}<p class=i style="font-size:62px">{B}</p>')],
"T-1220-04-F7_reading-tracker-before-after":[
 ("l",f'<h1>my reading tracker, before vs after</h1>{img(T("W16_scholar-globe-dark.jpg"),"height:830px")}<p class=x>swipe →</p>'),
 ba("“I’m about halfway through”","95 pages to the end",img(P+"floor.jpg","width:760px")),
 ba("reading when I felt like it","eight pages, every day",img(P+"ritual.jpg","width:790px")),
 ba("one more chapter at 2 am","read until the candle burns down",img(S+"candle_l.png","height:720px")),
 ba("deadlines I found out about late","every deadline, in days",img(P+"coming.jpg","width:800px")),
 ("l",f'<div style="flex:1"></div><h1>a Notion system for people who read</h1><p style="margin:50px 0 80px;font-style:italic">a page tracker, a nightly floor, a journal and a menu of tasks</p><p class=x style="font-size:66px">{A}</p><p style="opacity:.65;font-style:italic;margin-top:20px">save this for January</p><div style="flex:1"></div>')],
"T-1220-08-F5_find-your-2027-card":[
 ("",f'<h1>find your tarot card for 2027</h1>{img(S+"anniback.png","height:900px","")}<p class=i>two sums, one table · save it</p>'),
 ("",f'<div class=k>STEP 1</div><h2>add the digits of your birth month and day</h2><div class=g style="flex-direction:column;gap:44px"><p style="font-size:64px">14 March</p><p style="font-size:120px;color:var(--a)">3 + 1 + 4 = 8</p><p style="font-size:64px">29 September</p><p style="font-size:104px;color:var(--a)">9 + 2 + 9 = 20</p></div><p class=i>keep your total</p>'),
 ("",f'<div class=k>TOTAL 2 TO 11</div>{table(2,11)}'),
 ("",f'<div class=k>TOTAL 12 TO 20</div>{table(12,20)}'),
 ("",f'<h2>why it works out this way</h2><div class=g style="flex-direction:column;gap:46px"><p>2027 adds up to 2 + 0 + 2 + 7 = 11, so the table adds 11 to your total.</p><p>Over 22? Add the digits again.<br>22 itself is the Fool.</p><p>Everyone shares a card too:<br>2027 is 11, Justice.</p></div>'),
 ("",f'<h2>or let the page do the sum</h2>{img(S+"anni.png","height:900px","")}<p class=i style="font-size:60px">{A}</p>')]}
if __name__=="__main__":
    with sync_playwright() as p:
        b=p.chromium.launch(); pg=b.new_page(viewport={"width":1080,"height":1920})
        for k,ps in C.items():
            os.makedirs(f"out/{k}",exist_ok=True)
            for i,(cl,h) in enumerate(ps,1):
                open("t.html","w").write(f'<meta charset=utf-8><style>{CSS}</style><body class="{cl}"><div class=n>{i}/{len(ps)}</div><div class=w>{h}</div>')
                pg.goto("file:///root/w/car/t.html"); pg.wait_for_timeout(350); pg.screenshot(path=f"out/{k}/{k}_p{i}.png")
                o=pg.evaluate("()=>{const w=document.querySelector('.w');return [w.scrollHeight-w.clientHeight,[...document.images].filter(x=>!x.naturalWidth).length]}")
                if o!=[0,0]: print(k,i,o)
