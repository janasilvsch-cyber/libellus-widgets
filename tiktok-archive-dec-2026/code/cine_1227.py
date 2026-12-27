"""T-1227 styles: light (parchment, dark ink) and dark, on the untouched renderer."""
import cine_1220 as C, sys, os, json
L=C.L; INK=(43,33,24); OX=(122,46,34)
L.STYLES["hookL"]=dict(font=L.F_SEMI,size=96,color=INK,spacing=2,track=0)
L.STYLES["hook"]=dict(font=L.F_SEMI,size=96,color=C.CR,spacing=2,track=0)
L.STYLES["ctaL"]=dict(font=L.F_SEMI,size=58,color=OX,spacing=4,track=0)
L.STYLES["cta"]=dict(font=L.F_SEMI,size=58,color=C.AM,spacing=4,track=0)
_t=L.text_layer
def tl(text,style,ink_dark=False):
    if not style.endswith("L"): return _t(text,style,ink_dark)
    st=dict(L.STYLES[style]); f=L.ImageFont.truetype(st["font"],st["size"]); ls=text.split("\n"); lh=int(st["size"]*1.22)+st["spacing"]
    w=int(max(f.getlength(l) for l in ls))+40; im=L.Image.new("RGBA",(w,lh*len(ls)+40),st["color"]+(0,)); d=L.ImageDraw.Draw(im)
    for i,l in enumerate(ls): d.text(((w-f.getlength(l))/2,20+i*lh),l,font=f,fill=st["color"]+(255,))
    return im.resize((860,int(im.height*860/w)),L.Image.LANCZOS) if w>860 else im
L.text_layer=tl
if __name__=="__main__":
    for s in sys.argv[1:]:
        o=os.path.expanduser("~/w/run/out/"+os.path.basename(s)[:-5]+".mp4"); L.render(json.load(open(s)),o); print(o,flush=True)
