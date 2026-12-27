"""T-1220 house styles on top of the real renderer (libellus_cine.py, untouched). Cormorant Garamond only."""
import sys, os, json
sys.path.insert(0, os.path.expanduser("~/w/repo/libellus-assets-upload/assets"))
import libellus_cine as L
CR=(239,230,210); AM=(214,164,76)
L.STYLES["hook"]=dict(font=L.F_SEMI,size=92,color=CR,spacing=2,track=0)
L.STYLES["sub"]=dict(font=L.F_SEMI,size=76,color=CR,spacing=2,track=0)
L.STYLES["cta"]=dict(font=L.F_ITAL,size=56,color=AM,spacing=4,track=0)
_init=L.VideoShot.__init__
def _vi(self,*a):   # match the empty ground to the widget's own background, so no box edge shows
    _init(self,*a); im=L.np.asarray(L.Image.open(self.frames[0]).convert("RGB"),L.np.float32); self.ground[:]=L.np.median(im[-12:,:40].reshape(-1,3),0)
L.VideoShot.__init__=_vi
assert "Cormorant" in L.F_SEMI
if __name__=="__main__":
    spec=json.load(open(sys.argv[1])); out=os.path.abspath(sys.argv[2]); os.chdir(os.path.expanduser("~/w/run")); L.render(spec,out); print(out)
