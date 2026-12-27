import json
def v(c,d,t0=0,y=.6): return dict(src=f"clips/{c}.mp4",video=True,dur=d,vstart=t0,vwidth=1.0,vy=y,trans="cut",tdur=0)
def s(src,d,z=(1,1.05),**k): return dict(src=src,dur=d,move="push",focus=[.5,.5],zoom=list(z),fit="fill",trans="cut",tdur=0,**k)
R="/root/w/repo/libellus-assets-upload/assets/img/"; B="search “Libellus” on Etsy"
def mk(k,shots,texts,light,vig):
    tot=sum(x["dur"] for x in shots); tx=[]
    for i,(t,tt,*c) in enumerate(texts):
        e=texts[i+1][0] if i+1<len(texts) else tot-.4
        tx.append(dict(t0=t,t1=e,text=tt,style="hookL" if light else "hook",y=.2,fade=0 if i==0 else .1,scrim=0))
        if c and c[0]=="cta": tx.append(dict(t0=t+.15,t1=e,text=B,style="ctaL" if light else "cta",y=.272 if "\n" in tt else .245,fade=.15,scrim=0))
    json.dump(dict(fps=30,grade="none",grain=.012 if light else .028,vignette=vig,flicker=0,shots=shots,texts=tx,label=False,loop=True),open(f"specs/T-1227-{k}.json","w"),ensure_ascii=False,indent=1); print(k,round(tot,2))
mk("01-F6_moon-you-were-born-under",[v("n01",8.8)],[(0,"what moon were you\nborn under?"),(1.9,"14 July 2001"),(3.35,"8 November 2003"),(4.8,"22 March 2004"),(6.25,"comment a date.\nI’ll tell you its moon.")],0,.18)
mk("03-F6_two-days-left",[v("n03",8.7)],[(0,"2 days left\nin 2026"),(1.7,"every day of the year,\ndrawn as a dot"),(6.7,"tomorrow it moves by one","cta")],1,.08)
mk("05-F4_read-more-in-2027",[s("still_bg/W27.jpg",2.0,grade="candle"),s("still_bg/ritual.png",1.9),s("still_bg/W20.jpg",1.8,grade="candle"),s("still_bg/floor.png",2.8)],[(0,"“I’ll read more\nin 2027”","art"),(2.0,"how many pages,\non your worst day?"),(3.9,"8 a day is 2,920\npages a year","art"),(5.7,"the page counts\nthem down","cta")],0,.3)
mk("07-F6_draw-your-resolution",[v("n07",8.7,y=.61)],[(0,"don’t write resolutions.\ndraw one."),(1.1,"type one sentence"),(2.4,"on Jupiter’s square"),(4.55,"on Mars’s square"),(6.65,"on Saturn’s square","cta")],1,.08)
mk("09-F6_january-sky",[v("n09",8.7,y=.61)],[(0,"the sky of January,\nday by day"),(1.5,"7 Jan · new moon\nin Capricorn"),(3.05,"10 Jan · Mars\nturns retrograde"),(4.75,"22 Jan · full moon\nin Leo"),(6.8,"your sky, every day","cta")],1,.08)
mk("11-F6_card-that-followed-you",[s(R+"T18_moon.jpg",1.8,z=(1,1.08)) | dict(fit="frame"),v("n11",3.4,y=.56),s("still_bg/recur.png",3.4,z=(1,1.02))],[(0,"which card followed\nyou through 2026?","art"),(1.8,"log your readings,\nsee every card"),(5.2,"and the ones that\nkeep coming back","cta")],0,.25)
D=["Sunday · the Sun","Monday · the Moon","Tuesday · Mars","Wednesday · Mercury","Thursday · Jupiter","Friday · Venus","Saturday · Saturn"]
mk("13-F6_every-day-has-a-planet",[v("n13",8.6,y=.61)],[(0,"every day belongs\nto a planet")]+[(round(1.5+.8*i,2),x) for i,x in enumerate(D)]+[(7.1,"and so does every hour","cta")],1,.08)
