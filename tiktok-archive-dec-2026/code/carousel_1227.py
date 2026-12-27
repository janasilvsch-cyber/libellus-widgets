from build import *
CSS=CSS.replace("img{display:block}","img{display:block}.c2{display:flex;gap:26px;width:100%;flex:1;min-height:0;align-items:center;justify-content:center}")
L="file:///root/w/run/stills27/"; D="file:///root/w/rig/det/"
def end(t,s): return ("l",f'<div style="flex:1"></div><h1>{t}</h1><p style="margin:50px 0 80px;font-style:italic">{s}</p><p class=x style="font-size:66px">{B}</p><div style="flex:1"></div>')
def cardl(num,t,sub,f): return ("l",f'<div class=k>{num}</div><h2>{t}</h2>{img(T(f),"height:800px")}<p class=i>{sub}</p>')
def rows(rs,fs=48): return f'<div class=g><table style="font-size:{fs}px">'+"".join(f'<tr><td style="width:190px;white-space:nowrap">{a}</td><td>{b}</td></tr>' for a,b in rs)+'</table></div>'
O=dict(C); C.clear() if False else None
N={}
N["T-1227-02-F7_reading-tracker-before-after"]=O["T-1220-04-F7_reading-tracker-before-after"][:-1]
N["T-1227-02-F7_reading-tracker-before-after"][4]=ba("deadlines I found out about late","every deadline, in days",img(D+"dash_coming_light.png","width:800px"))
N["T-1227-02-F7_reading-tracker-before-after"].append(end("a Notion system for people who read","a page tracker, a nightly floor, a journal and a menu of tasks"))
f=[("l",h.replace(S+"anniback.png",L+"anniback.png").replace(S+"anni.png",L+"anni.png").replace(A,B)) for c,h in O["T-1220-08-F5_find-your-2027-card"]]
N["T-1227-04-F5_find-your-2027-card"]=f
def grid(a,b,mo): return "<div style='display:grid;grid-template-columns:repeat(3,1fr);gap:22px 34px;width:100%'>"+"".join(f"<div><div style='height:250px;border:3px solid var(--a);display:flex;align-items:center;justify-content:center;font-size:92px;color:var(--a)'>{n}</div><p style='font-size:42px;margin-top:8px'>{mo[n-a]}</p></div>" for n in range(a,b+1))+"</div>"
M="January February March April May June July August September October November December".split()
N["T-1227-06-F5_year-ahead-spread"]=[
 ("l",f'<h1>a 13-card spread for the year ahead</h1>{img(T("T10_wheel-of-fortune.jpg"),"height:900px")}<p class=i>one card a month, one for the year</p>'),
 cardl("CARD 1","the theme of the year","draw it first, set it in the middle","T21_world.jpg"),
 ("l",f'<div class=k>CARDS 2 TO 7</div><h2>January to June</h2><div class=g>{grid(2,7,M[:6])}</div><p class=i>what does this month ask of you?</p>'),
 ("l",f'<div class=k>CARDS 8 TO 13</div><h2>July to December</h2><div class=g>{grid(8,13,M[6:])}</div><p class=i>read them against card 1</p>'),
 ("l",f'<h2>how to read it</h2><div class=g style="flex-direction:column;gap:46px"><p>Look for suits that repeat. Several cups in a row is a season, one cup is a visit.</p><p>Mark the major arcana. Those are the months to plan around.</p><p>Then leave it alone, and open each card on the first of its month.</p></div>'),
 ("l",f'<h2>write it down, or it’s gone by March</h2>{img(D+"log_crop.png","width:870px")}<p class=i>a reading log that keeps the date and the moon</p>'),
 end("this spread and ten more, in your Notion","log all 13 cards once, come back every month")]
N["T-1227-08-F7_my-practice-2026-vs-2027"]=[
 ("l",f'<h1>my tarot practice,<br>2026 vs 2027</h1>{img(T("W22_macrocosm-debry.jpg"),"height:830px")}<p class=x>swipe →</p>'),
 ba("readings in a notes app, undated","every reading, with its date",img(D+"log_crop.png","width:880px")),
 ba("“what was the moon doing?”","the phase fills itself in",img(L+"luna.png","height:760px","")),
 ba("“didn’t I draw this last week?”","the cards that keep coming back",img(D+"grim_recur_light.png","width:880px")),
 ba("the same three-card spread","eleven spreads to choose from",img(D+"grim_spreads_light.png","width:880px")),
 end("one Notion grimoire for the whole year","78 cards, eleven spreads, a moon that keeps up")]
R1=[("7 Jan","new · Capricorn"),("22 Jan","full · Leo"),("6 Feb","new · Aquarius · solar eclipse"),("20 Feb","full · Virgo · penumbral eclipse"),("8 Mar","new · Pisces"),("22 Mar","full · Libra"),("6 Apr","new · Aries"),("20 Apr","full · Scorpio")]
R2=[("6 May","new · Taurus"),("20 May","full · Scorpio"),("4 Jun","new · Gemini"),("18 Jun","full · Sagittarius"),("3 Jul","new · Cancer"),("18 Jul","full · Capricorn · penumbral eclipse"),("2 Aug","new · Leo · solar eclipse"),("17 Aug","full · Aquarius · penumbral eclipse"),("31 Aug","new · Virgo")]
R3=[("15 Sep","full · Pisces"),("29 Sep","new · Libra"),("15 Oct","full · Aries"),("29 Oct","new · Scorpio"),("13 Nov","full · Taurus"),("27 Nov","new · Sagittarius"),("13 Dec","full · Gemini"),("27 Dec","new · Capricorn")]
SB=[("1 Feb","Imbolc"),("20 Mar","Ostara"),("1 May","Beltane"),("21 Jun","Litha"),("1 Aug","Lughnasadh"),("23 Sep","Mabon"),("31 Oct","Samhain"),("21 Dec","Yule")]
N["T-1227-10-F5_2027-moon-calendar"]=[
 ("l",f'<h1>every new and full moon of 2027</h1>{img(L+"mensjan.png","height:900px","")}<p class=i>save it once, use it all year</p>'),
 ("l",f'<div class=k>JANUARY TO APRIL</div>{rows(R1,50)}<p class=i style="font-size:42px">dates in Eastern time</p>'),
 ("l",f'<div class=k>MAY TO AUGUST</div>{rows(R2,50)}<p class=i style="font-size:42px">dates in Eastern time</p>'),
 ("l",f'<div class=k>SEPTEMBER TO DECEMBER</div>{rows(R3,50)}<p class=i style="font-size:42px">dates in Eastern time</p>'),
 ("l",f'<div class=k>THE EIGHT SABBATS</div>{rows(SB,60)}<p class=i style="font-size:42px">northern hemisphere</p>'),
 ("l",f'<h2>or a year that marks itself</h2>{img(L+"mensyear.png","height:900px","")}<p class=i style="font-size:60px">{B}</p>')]
N["T-1227-12-F7_new-term-before-after"]=[
 ("l",f'<h1>my new term, before vs after</h1>{img(T("W18_astronomer-window.jpg"),"width:860px")}<p class=x>swipe →</p>'),
 ba("deadlines spread over five syllabi","one list, counted in days",img(D+"dash_coming_light.png","width:800px")),
 ba("a to-do list of forty things","today, and nothing else",img(D+"dash_today_light.png","width:800px")),
 ba("reading it all the night before","eight pages, every day",img(D+"ritual_crop.png","width:790px")),
 ba("“where did the hour go?”","an hour that belongs to something",img(L+"hora.png","height:760px","")),
 end("a Notion planner for people who read","deadlines, a daily menu and a page tracker in one place")]
N["T-1227-14-F5_new-moon-intentions-spread"]=[
 ("l",f'<h1>a four-card spread for the first new moon of 2027</h1>{img(L+"lunanew.png","height:760px","")}<p class=i>Thu 7 Jan · 3:25 pm ET · Capricorn</p>'),
 cardl("1","what is ready to begin","what has been waiting for a start?","T00_fool.jpg"),
 cardl("2","the intention to set","say it in one sentence","T01_magician.jpg"),
 cardl("3","what will support it","who or what is already there?","T03_empress.jpg"),
 cardl("4","what to watch for this cycle","what could pull you off it?","T07_chariot.jpg"),
 ("l",f'<h2>log it, then check it at the full moon</h2>{img(D+"log_crop.png","width:870px")}<p class=i>Fri 22 Jan, in Leo</p>'),
 end("this spread and ten more, in your Notion","the date and the moon phase, kept with every reading")]
if __name__=="__main__":
    import sys
    with sync_playwright() as p:
        b=p.chromium.launch(); pg=b.new_page(viewport={"width":1080,"height":1920})
        for k,ps in N.items():
            os.makedirs(f"out/{k}",exist_ok=True)
            for i,(cl,h) in enumerate(ps,1):
                open("t.html","w").write(f'<meta charset=utf-8><style>{CSS}</style><body class="{cl}"><div class=n>{i}/{len(ps)}</div><div class=w>{h}</div>')
                pg.goto("file:///root/w/car/t.html"); pg.wait_for_timeout(300); pg.screenshot(path=f"out/{k}/{k}_p{i}.png")
                o=pg.evaluate("()=>{const w=document.querySelector('.w');return [w.scrollHeight-w.clientHeight,[...document.images].filter(x=>!x.naturalWidth).map(x=>x.src)]}")
                if o!=[0,[]]: print(k,i,o)
