import json
def v(c,d,t0=0,y=.535,**k): return dict(src=f"clips/{c}.mp4",video=True,dur=d,vstart=t0,vwidth=1.0,vy=y,trans="cut",tdur=0,**k)
A="Libellus · link in bio"; B="search “Libellus” on Etsy"
def T(t0,t1,s,st="hook",y=.15,f=.18): return dict(t0=t0,t1=t1,text=s,style=st,y=y,fade=f,scrim=0)
def end(t,tot,s,cta): return [T(t,tot-.45,s),T(t+.15,tot-.45,cta,"cta",.2)]
S={
"01-F6_last-full-moon":([v("luna",8.8)],[T(0,2.35,"tonight is the last\nfull moon of 2026",f=0),T(2.4,6.3,"fifteen nights,\nfrom dark to full")]+end(6.35,8.8,"Full Moon · 8:28 pm ET",A)),
"03-F6_one-sentence-three-planets":([v("sigil",8.6,y=.565)],[T(0,1.9,"one sentence.\nthree planets.",f=0),T(1.95,3.6,"on Jupiter’s square"),T(3.65,6.05,"on Mars’s square")]+end(6.1,8.6,"type yours, watch it draw",B)),
"05-F6_read-until-it-burns-down":([v("candle",8.8,y=.56)],[T(0,5.95,"light it. read until\nit burns down.",f=0)]+end(6.0,8.8,"a candle inside my Notion",A)),
"06-F2_four-things-on-its-own":([v("caelum",2.7,y=.565),v("horae",1.6,y=.565),v("rota",1.5,y=.565),v("retro",2.4,y=.565)],[T(0,1.1,"4 things my Notion\ndoes on its own",f=0),T(1.15,2.7,"1 · draws\ntoday’s sky",f=.1),T(2.7,4.3,"2 · tells the\nplanetary hour",f=.1),T(4.3,5.8,"3 · counts down\nto Imbolc",f=.1),T(5.8,7.75,"4 · watches retrogrades",f=.1),T(6.3,7.75,B,"cta",.2)]),
"07-F6_your-card-for-2027":([v("anni",8.55,y=.565)],[T(0,4.35,"your tarot card\nfor 2027",f=0),T(4.4,6.7,"your birth month,\nyour day, the year")]+end(6.75,8.55,"which one is yours?",B)),
"09-F6_every-moon-of-2027":([v("mensis_year",4.4),v("mensis_jan",2.0,y=.585),v("mensis_aug",2.4,y=.585)],[T(0,4.4,"every moon of 2027\non one page",f=0),T(4.4,6.4,"January: full moon\nin Leo, the 22nd",f=.1)]+end(6.4,8.8,"2 Aug · total solar eclipse",B)),
"10-F2_five-dates-before-march":([v("eclipsis",8.25)],[T(0,1.45,"5 dates in the sky\nbefore March",f=0),T(1.45,2.9,"2 · Mars retrograde\n10 January",f=.1),T(2.9,4.35,"3 · Imbolc\n1 February",f=.1),T(4.35,5.8,"4 · solar eclipse\n6 February",f=.1)]+end(5.8,8.25,"5 · lunar eclipse, 20 Feb",A)),
}
for k,(sh,tx) in S.items():
    json.dump(dict(fps=30,grade="none",grain=.028,vignette=.22,flicker=0,shots=sh,texts=tx,label=False,loop=True),open(f"specs/T-1220-{k}.json","w"),ensure_ascii=False,indent=1)
