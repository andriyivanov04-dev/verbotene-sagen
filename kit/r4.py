# Folge 4: Die Wilde Jagd. Holt Bausteine aus r.py, r2.py, r3.py; neu: Lichtfiguren als Sprites (Reiter, Hunde, leeres Pferd), Wäscheleine, Laken, Hemd, Marthe, Dach.
r3=open('r3.py').read();exec(r3[:r3.index("T2=cp('Es k")])
import cv2
P_RAUH=((.86,.88,1),(.31,.29,.52),(.055,.045,.14))
P_HUNT=((.80,.95,.93),(.20,.38,.47),(.03,.05,.13))
P_DAWN=((1,.88,.80),(.72,.52,.60),(.22,.20,.38))
NB=(.045,.035,.095);NS=(.50,.52,.74)
def cut(w,h,fn,fade=None,detail=None):
    """ausgeschnittenes Licht mit dunklem Papierrand"""
    s=C.ImageSurface(C.FORMAT_ARGB32,w,h);c=C.Context(s);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);fn(c);s.flush()
    A=np.frombuffer(s.get_data(),np.uint8).reshape(h,w,4).astype(np.float32)/255
    E=cv2.GaussianBlur(cv2.dilate(A[...,3],cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11))),(3,3),0)
    o=np.zeros_like(A);o[...,3]=E
    for k,v in enumerate(EDGE[::-1]): o[...,k]=v*E
    o=A+o*(1-A[...,3:4])
    if fade: o*=np.interp(np.arange(h),[fade[0],fade[1]],[1,fade[2]])[:,None,None].astype(np.float32)
    o=(np.clip(o,0,1)*255).astype(np.uint8);z=C.ImageSurface.create_for_data(bytearray(o.tobytes()),C.FORMAT_ARGB32,w,h,w*4)
    if detail: d=C.Context(z);d.set_line_cap(C.LINE_CAP_ROUND);d.set_operator(C.OPERATOR_ATOP);detail(d)
    return z
SZ=1000;HX,HY,HS=470,900,560
def reiter(c,ph,kind):
    bob=.03*HS*math.sin(ph);c.save();c.translate(HX-10,HY+bob-HS*.74);c.scale(HS,HS);f=.03*math.sin(ph);c.set_source_rgb(*CREAM)
    c.set_line_width(.095);c.move_to(0,-.02);c.line_to(.13,.12);c.stroke();c.set_line_width(.07);c.move_to(.13,.12);c.line_to(.07,.31);c.line_to(.15,.32);c.stroke()
    if kind=='frau':
        # Hemd weht nach hinten
        c.move_to(.02,-.38);c.curve_to(-.10,-.36,-.09,-.20,-.11,-.12);c.curve_to(-.26,-.12+f,-.44,-.20+f,-.66,-.16+2*f);c.curve_to(-.56,-.08+f,-.60,-.02,-.68,.05+f);c.curve_to(-.45,.06,-.32,.10+f,-.20,.18);c.curve_to(-.1,.24,.02,.26,.12,.24);c.curve_to(.15,.14,.13,.02,.09,-.05);c.curve_to(.11,-.2,.12,-.34,.02,-.38);c.fill()
        c.set_line_width(.05);c.move_to(.02,-.36);c.line_to(.03,-.44);c.stroke()
        c.save();c.translate(.035,-.475);c.scale(1.12,1.12);c.save();c.scale(.058,.068);c.arc(0,0,1,0,7);c.restore();c.fill();c.move_to(.045,-.035);c.curve_to(.06,-.01,.065,0,.085,.014);c.curve_to(.07,.022,.068,.03,.068,.042);c.curve_to(.066,.062,.04,.07,.0,.066);c.fill()
        c.move_to(.055,-.035);c.curve_to(.04,-.10,-.05,-.105,-.082,-.03);c.curve_to(-.10,.0+f,-.15,.0+f,-.21,-.01+2*f);c.curve_to(-.16,.05+f,-.08,.09,.01,.078);c.curve_to(.02,.04,.03,.0,.055,-.035);c.fill();c.restore()
        c.set_line_width(.055);c.move_to(.04,-.30);c.line_to(.17,-.19);c.line_to(.30,-.17);c.stroke()
    else:
        c.move_to(.03,-.36);c.curve_to(-.14,-.36,-.3,-.28+f,-.52,-.32+2*f);c.curve_to(-.45,-.22,-.57,-.14-f,-.62,-.06+3*f);c.curve_to(-.40,-.08,-.2,.04+f,-.05,.08);c.line_to(.10,.06);c.curve_to(.11,-.1,.13,-.33,.03,-.36);c.fill()
        # Kapuze
        c.move_to(.115,-.40);c.curve_to(.135,-.50,.10,-.60,.01,-.61);c.curve_to(-.07,-.61,-.11,-.55,-.13,-.47);c.curve_to(-.14,-.42,-.16,-.38,-.19,-.35);c.curve_to(-.12,-.32,-.02,-.31,.08,-.33);c.curve_to(.10,-.35,.11,-.37,.115,-.40);c.fill()
        c.set_line_width(.055)
        if kind=='horn':
            c.move_to(.03,-.28);c.line_to(.17,-.22);c.line_to(.22,-.36);c.stroke()
            c.move_to(.12,-.425);c.curve_to(.22,-.40,.30,-.42,.34,-.56);c.line_to(.44,-.50);c.curve_to(.38,-.33,.24,-.32,.12,-.39);c.fill()
            c.set_line_width(.024) # Geweih
            for q in(0,.07): c.move_to(-.03+q,-.59);c.curve_to(-.05+q,-.70,-.12+q*2.2,-.74,-.10+q*3,-.86);c.move_to(-.065+q*1.4,-.70);c.line_to(-.15+q*1.5,-.77);c.move_to(-.09+q*2.4,-.77);c.line_to(-.02+q*2.8,-.81);c.stroke()
        else: # Speer steil nach oben
            c.move_to(.03,-.28);c.line_to(.13,-.17);c.line_to(.25,-.27);c.stroke();c.set_line_width(.022);c.move_to(.32,.10);c.line_to(.17,-.76);c.stroke();c.move_to(.15,-.90);c.line_to(.205,-.75);c.line_to(.135,-.735);c.fill()
    c.restore()
def rdetail(ph,kind):
    def d(c):
        bob=.03*HS*math.sin(ph);c.translate(HX-10,HY+bob-HS*.74);c.scale(HS,HS);c.set_source_rgba(.40,.30,.18,.5);c.set_line_width(.007)
        for k in range(3): c.move_to(-.03-k*.02,-.24+k*.08);c.curve_to(-.18,-.20+k*.08,-.32,-.18+k*.05,-.48,-.22+k*.06);c.stroke()
        if kind=='frau':
            for k in(-.03,.03,.08): c.move_to(k,-.02);c.curve_to(k-.02,.08,k,.15,k+.01,.23);c.stroke()
            for k in range(6): c.move_to(.055,-.33+k*.022);c.line_to(.085,-.325+k*.022);c.stroke()
            c.set_line_width(.010);c.move_to(.095,-.52);c.curve_to(.075,-.46,.06,-.42,.045,-.39);c.stroke()
        else:
            c.save();c.translate(.090,-.465);c.scale(.050,.088);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(.04,.03,.06);c.fill()
            for q in(.075,.108): c.save();c.translate(q,-.478);c.scale(1,.7);c.arc(0,0,.0085,0,7);c.restore();c.set_source_rgb(.65,1,.93);c.fill()
    return d
def pdetail(ph):
    def d(c):
        bob=.03*HS*math.sin(ph);c.translate(HX-10,HY+bob-HS*.74);c.scale(HS,HS);c.set_source_rgba(.40,.30,.18,.6);c.set_line_width(.008);c.move_to(.58,-.17);c.curve_to(.45,-.10,.32,-.06,.27,-.17);c.stroke()
        c.move_to(-.12,.0);c.curve_to(0,.06,.08,.05,.16,.0);c.stroke();c.arc(.62,-.27,.014,0,7);c.set_source_rgb(.05,.04,.05);c.fill()
    return d
NPH=16;SP={}
def pferd(kind,ph):
    k=int(ph/6.2832*NPH)%NPH;key=(kind,k)
    if key not in SP:
        p=k/NPH*6.2832
        z=cut(SZ+100,SZ,lambda c:horse(c,HX,HY+.03*HS*math.sin(p),HS,p,1,0,CREAM),(700,930,.25),pdetail(p))
        if kind!='leer': d=C.Context(z);d.set_source_surface(cut(SZ+100,SZ,lambda c:reiter(c,p,kind),None,rdetail(p,kind)),0,0);d.paint()
        SP[key]=z
    return SP[key]
def steh():
    if 'steh' not in SP:
        def d(c):
            c.translate(HX-10,HY-HS*.74);c.scale(HS,HS);c.set_source_rgba(.40,.30,.18,.6);c.set_line_width(.008);c.move_to(.58,-.17);c.curve_to(.42,-.06,.2,.02,.10,-.02);c.stroke();c.arc(.62,-.27,.014,0,7);c.set_source_rgb(.05,.04,.05);c.fill()
            c.move_to(-.16,-.06);c.curve_to(-.1,.03,.05,.03,.13,-.06);c.line_to(.14,.09);c.curve_to(.05,.13,-.1,.13,-.17,.09);c.close_path();c.set_source_rgba(.40,.30,.18,.35);c.fill()
        SP['steh']=cut(SZ+100,SZ,lambda c:horse(c,HX,HY,HS,0,0,0,CREAM),(820,930,.5),d)
    return SP['steh']
def hund(ph):
    k=int(ph/6.2832*NPH)%NPH
    if ('h',k) not in SP:
        p=k/NPH*6.2832
        def fn(c):
            c.translate(230,150);c.scale(200,200);c.rotate(.10*math.sin(p));c.set_source_rgb(*CREAM)
            for hx,o in((-.42,0),(-.36,.6),(.34,2.9),(.40,3.5)):
                a=.95*math.sin(p+o);b=a-(.9*max(0,math.cos(p+o)))*(1 if hx>0 else .3)-(.0 if hx>0 else .25);kx,ky=hx+math.sin(a)*.24,.08+math.cos(a)*.24;c.set_line_width(.085);c.move_to(hx,.05);c.line_to(kx,ky);c.stroke();c.set_line_width(.05);c.move_to(kx,ky);c.line_to(kx+math.sin(b)*.24,ky+math.cos(b)*.24);c.stroke()
            c.move_to(-.52,-.02);c.curve_to(-.5,-.20,-.2,-.16,.05,-.18);c.curve_to(.25,-.20,.40,-.26,.50,-.36);c.curve_to(.52,-.44,.55,-.48,.50,-.60);c.curve_to(.60,-.55,.66,-.48,.70,-.45);c.curve_to(.80,-.42,.90,-.40,.97,-.36);c.line_to(.95,-.30);c.line_to(.78,-.30);c.line_to(.90,-.22);c.curve_to(.78,-.20,.68,-.22,.62,-.20);c.curve_to(.58,-.05,.50,.10,.38,.14);c.curve_to(.15,.16,-.05,.02,-.25,.04);c.curve_to(-.4,.12,-.5,.1,-.52,-.02);c.fill()
            c.set_line_width(.045);c.move_to(-.48,-.08);c.curve_to(-.68,-.12,-.8,-.25,-.98,-.22+.06*math.sin(p));c.stroke()
        def d(c): c.arc(230+.68*200,150-.40*200,5,0,7);c.set_source_rgb(.05,.04,.05);c.fill()
        SP['h',k]=cut(480,300,fn,(190,260,.35),d)
    return SP['h',k]
def blit(c,s,ax,ay,x,y,z,rot=0,al=1,shadow=None):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(z,z)
    if shadow: c.set_source_rgba(*shadow);c.mask_surface(s,-ax,-ay)
    else: c.set_source_surface(s,-ax,-ay);c.paint_with_alpha(al)
    c.restore()
def ross(c,kind,x,y,s,ph,rot=0,al=1,halo=.45):
    if halo: glow(c,x,y-s*.8,s*1.1,(.8,1,.97),halo*al)
    blit(c,pferd(kind,ph),HX,HY,x,y,s/HS,rot,al)
def tanne(c,x,y,h,col,seed=0,snowy=0):
    r=R0(seed);c.set_source_rgb(*col);c.rectangle(x-h*.02,y-h*.12,h*.04,h*.14);c.fill();n=6
    for lay in(0,1) if snowy else (0,):
        for k in range(n):
            f=k/n;yb=y-h*(.08+.80*f);w=h*.25*(1-f)**.8+h*.03;yt=yb-h*.26
            c.set_source_rgb(*(col if not lay else NS))
            if not lay:
                c.move_to(x,yt);c.curve_to(x+w*.3,yb-h*.08,x+w*.7,yb-h*.02,x+w,yb+h*.01);c.curve_to(x+w*.5,yb+h*.02,x+w*.3,yb-.005*h,x,yb+h*.015);c.curve_to(x-w*.3,yb-.005*h,x-w*.5,yb+h*.02,x-w,yb+h*.01);c.curve_to(x-w*.7,yb-h*.02,x-w*.3,yb-h*.08,x,yt);c.fill()
            else: c.set_line_width(h*.010);c.move_to(x+w*.35,yb-h*.055);c.curve_to(x+w*.6,yb-h*.02,x+w*.8,yb-h*.004,x+w*.97,yb+h*.004);c.stroke()
def wald(c,y,seed,n,h0,h1,col,snowy=0,gap=None):
    r=R0(seed)
    for k in range(n):
        x=-60+1200*(k+r.uniform(-.3,.3))/(n-1)
        if gap and gap[0]<x<gap[1]: continue
        tanne(c,x,y+r.uniform(-8,8),r.uniform(h0,h1),col,k,snowy)
def boden(c,y,a,b,bump=16):
    g=C.LinearGradient(0,y,0,1920);g.add_color_stop_rgb(0,*a);g.add_color_stop_rgb(1,*b);c.set_source(g);c.move_to(-300,y+bump);c.curve_to(150,y-bump,500,y+bump,800,y);c.curve_to(950,y-bump,1200,y,1400,y+bump);c.line_to(1400,2300);c.line_to(-300,2300);c.fill()
def haus(c,x,y,w,h,col,win=(1,.78,.38)):
    """Haus mit Schneedach"""
    c.set_source_rgb(*col);c.rectangle(x,y-h,w,h);c.fill();c.rectangle(x+w*.70,y-h-w*.60,w*.12,w*.5);c.fill()
    c.move_to(x-w*.12,y-h+4);c.line_to(x+w/2,y-h-w*.62);c.line_to(x+w*1.12,y-h+4);c.close_path();c.fill()
    c.set_source_rgb(.74,.76,.92);c.move_to(x-w*.14,y-h+6);c.curve_to(x+w*.1,y-h-w*.35,x+w*.35,y-h-w*.62,x+w/2,y-h-w*.70);c.curve_to(x+w*.65,y-h-w*.62,x+w*.9,y-h-w*.35,x+w*1.14,y-h+6);c.line_to(x+w*1.05,y-h+4);c.line_to(x+w/2,y-h-w*.52);c.line_to(x-w*.05,y-h+4);c.close_path();c.fill()
    c.rectangle(x+w*.68,y-h-w*.63,w*.16,w*.05);c.fill()
    if win:
        for q in(.17,.58):
            c.set_source_rgb(*win);c.rectangle(x+w*q,y-h*.72,w*.25,h*.36);c.fill();c.set_source_rgb(*col);c.set_line_width(w*.022);c.move_to(x+w*(q+.125),y-h*.72);c.rel_line_to(0,h*.36);c.move_to(x+w*q,y-h*.54);c.rel_line_to(w*.25,0);c.stroke()
def dorf(c,y,col,win=(1,.78,.38)):
    for x,w,h in((-70,230,140),(190,170,110),(640,180,120),(850,250,150)): haus(c,x,y+(8 if w>200 else 0),w,h,col,win)
    c.set_source_rgb(*col);c.rectangle(440,y-330,110,330);c.fill();c.move_to(424,y-326);c.line_to(495,y-560);c.line_to(566,y-326);c.fill();c.set_source_rgb(.74,.76,.92);c.move_to(424,y-324);c.line_to(495,y-560);c.line_to(480,y-440);c.line_to(446,y-326);c.fill()
    c.set_source_rgb(*(win or (.8,.8,.9)));c.arc(495,y-255,30,0,7);c.fill();c.set_source_rgb(*col);c.set_line_width(5);c.move_to(495,y-255);c.line_to(495,y-280);c.move_to(495,y-255);c.line_to(497,y-274);c.stroke()
LX0,LX1=70,1010
def ly(x,y0,sag=36): u=(x-LX0)/(LX1-LX0);return y0+4*sag*u*(1-u)
def leine(c,y0,yb,col=NB,sag=36,sway=0,schnee=1):
    c.set_source_rgb(*col);c.set_line_width(24)
    for x in(LX0,LX1): c.move_to(x,yb);c.line_to(x,y0-30);c.stroke();c.set_line_width(16);c.move_to(x-46,y0);c.line_to(x+46,y0);c.stroke();c.set_line_width(24)
    c.set_line_width(6);c.move_to(-200,y0-10)
    for k in range(41): x=LX0+(LX1-LX0)*k/40;c.line_to(x,ly(x,y0,sag+sway))
    c.line_to(1300,y0-10);c.stroke()
    if not schnee: return
    c.set_source_rgb(.86,.88,1);c.set_line_width(12)
    for x in(LX0,LX1): c.move_to(x-44,y0-12);c.line_to(x+44,y0-12);c.stroke()
def klammer(c,x,y,s=1): c.set_source_rgb(.32,.20,.14);c.rectangle(x-6*s,y-18*s,12*s,44*s);c.fill()
def lpath(c,x0,x1,yt,h,t,wind=1,sag=36,free=0):
    """Umriss des Lakens"""
    n=24;c.move_to(x0,yt(x0))
    for k in range(1,n+1): x=x0+(x1-x0)*k/n;c.line_to(x,yt(x)+10*abs(math.sin(k/n*math.pi*3)))
    for k in range(1,n+1): f=k/n;c.line_to(x1+wind*(34*f*math.sin(t*2.1+f*2)+20*f),yt(x1)+h*f)
    for k in range(n,-1,-1): f=k/n;x=x0+(x1-x0)*f;c.line_to(x+wind*(34*math.sin(t*2.1+2)+20),yt(x)+h+wind*(22*math.sin(f*9-t*3.2)+9*math.sin(f*17+t*4)))
    for k in range(n,0,-1): f=k/n;c.line_to(x0+wind*(34*f*math.sin(t*2.1+f*2)+20*f),yt(x0)+h*f)
    c.close_path()
def laken(c,x0,x1,yt,h,t,wind=1,inner=None,halo=.5,tint=CREAM,pins=True):
    if halo: glow(c,(x0+x1)/2,yt((x0+x1)/2)+h*.5,max(h,x1-x0)*.95,(.95,.96,1),halo)
    lpath(c,x0,x1,yt,h,t,wind);c.set_source_rgb(*tint);c.fill_preserve();c.set_source_rgb(*EDGE);c.set_line_width(5);c.stroke()
    c.save();lpath(c,x0,x1,yt,h,t,wind);c.clip()
    if inner: inner()
    for k in range(1,9): # Falten
        x=x0+(x1-x0)*k/9;o=wind*(30*math.sin(t*2.1+2)+20);c.set_source_rgba(.42,.38,.55,.20);c.set_line_width(10+6*(k%3));c.move_to(x,yt(x));c.curve_to(x-14,yt(x)+h*.35,x+o+14*math.sin(t*2+k),yt(x)+h*.6,x+o+10*math.sin(t*3+k),yt(x)+h+30);c.stroke()
    c.restore()
    if pins:
        for f in(.02,.34,.67,.98): x=x0+(x1-x0)*f;klammer(c,x,yt(x))
def hemd(c,x,y,h,t,halo=.8):
    """Hemd auf der Leine; y = Leine, h = Länge"""
    glow(c,x,y+h*.5,h*.9,(.9,1,.98),halo);c.save();c.translate(x,y);w=math.sin(t*1.7);w2=math.sin(t*1.7-.8);c.scale(h,h);c.transform(C.Matrix(1,0,.03*w,1,0,0))
    def p():
        c.move_to(-.09,.0);c.curve_to(-.05,.055,.05,.055,.09,.0);c.line_to(.17,.02);c.curve_to(.25,.05,.29,.10,.30,.16);c.curve_to(.33+.02*w,.28,.33+.03*w,.38,.34+.05*w2,.49);c.line_to(.235+.05*w2,.50);c.curve_to(.225,.38,.21,.30,.175,.22)
        c.curve_to(.18,.5,.24,.8,.27+.04*w2,1.0)
        for k in range(8): a=.27-.54*(k+.5)/8;b=.27-.54*(k+1)/8;c.curve_to(a+.02+.04*w2,1.03,a-.01+.04*w2,1.03,b+.04*w2,1.0+.008*math.sin(t*3+k))
        c.curve_to(-.24,.8,-.18,.5,-.175,.22);c.curve_to(-.21,.30,-.225,.38,-.235+.05*w2,.50);c.line_to(-.34+.05*w2,.49);c.curve_to(-.33+.03*w,.38,-.33+.02*w,.28,-.30,.16);c.curve_to(-.29,.10,-.25,.05,-.17,.02);c.close_path()
    p();c.set_source_rgb(*EDGE);c.set_line_width(.016);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke();p();c.set_source_rgb(*CREAM);c.fill()
    c.set_source_rgba(.38,.33,.5,.38);c.set_line_width(.006)
    for q in(-.12,-.06,0,.06,.12): c.move_to(q*.9,.30);c.curve_to(q,.5,q*1.5,.8,q*1.9+.04*w2,.98);c.stroke()
    c.set_line_width(.007);c.set_source_rgba(.25,.18,.25,.75);c.move_to(-.095,.012);c.curve_to(-.05,.075,.05,.075,.095,.012);c.stroke();c.move_to(0,.06);c.line_to(0,.24);c.stroke()
    for k in range(9): c.move_to(-.012,.075+k*.018);c.line_to(.012,.083+k*.018);c.stroke() # Naht
    for q in(-1,1): c.move_to(q*.24+.05*w2,.465);c.line_to(q*.335+.05*w2,.458);c.stroke()
    c.restore();klammer(c,x-.14*h,y+4,1.1);klammer(c,x+.14*h,y+4,1.1)
def marthe(c,x,y,h,d=1,arms=((.3,.5),(.1,.3)),lean=0,look=0,col=NB,t=0,lamp=False):
    """Schattenfigur: Kopftuch mit Zipfel, Schultertuch mit Fransen, Schürze"""
    c.save();c.translate(x,y);c.scale(h*d,h);c.set_source_rgb(*col);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);f=.012*math.sin(t*2.4)
    for q in(-.07,.06): c.move_to(q-.045,0);c.curve_to(q-.04,-.05,q+.03,-.05,q+.09,0);c.close_path();c.fill()
    c.move_to(-.06,-.60);c.curve_to(-.15,-.52,-.19,-.25,-.215+f,-.045);c.curve_to(-.1,-.03,.1,-.03,.20+f,-.045);c.curve_to(.17,-.25,.13,-.50,.06,-.60);c.close_path();c.fill()
    c.translate(0,-.58);c.rotate(lean)
    c.move_to(-.03,-.27);c.curve_to(-.10,-.25,-.15,-.10,-.17+f,.08);c.line_to(-.13,.05);c.line_to(-.11+f,.11);c.line_to(-.07,.05);c.line_to(-.03,.08);c.line_to(.06,.03);c.curve_to(.11,-.06,.10,-.22,.05,-.27);c.close_path();c.fill()
    hand=None;c.set_line_width(.052)
    for a,b in arms:
        ex,ey=.02+math.sin(a)*.155,-.205+math.cos(a)*.155;hx,hy=ex+math.sin(b)*.155,ey+math.cos(b)*.155;c.set_line_width(.058);c.move_to(.0,-.205);c.line_to(ex,ey);c.stroke();c.set_line_width(.042);c.move_to(ex,ey);c.line_to(hx,hy);c.stroke();c.arc(hx,hy,.026,0,7);c.fill();hand=hand or c.user_to_device(hx,hy)
    c.set_line_width(.05);c.move_to(0,-.24);c.line_to(.008,-.30);c.stroke();c.save();c.translate(.012,-.345);c.rotate(look)
    c.save();c.scale(.058,.068);c.arc(0,0,1,0,7);c.restore();c.fill();c.move_to(.045,-.035);c.curve_to(.06,-.01,.065,0,.085,.014);c.curve_to(.07,.022,.068,.03,.068,.042);c.curve_to(.066,.062,.04,.07,.0,.066);c.fill()
    c.move_to(.055,-.035);c.curve_to(.04,-.10,-.05,-.105,-.082,-.03);c.curve_to(-.09,.01,-.10,.05,-.155+f,.10);c.curve_to(-.09,.095,-.03,.10,.01,.078);c.curve_to(.02,.04,.03,.0,.055,-.035);c.fill();c.restore()
    c.restore();return c.device_to_user(*hand)
def laterne(c,x,y,s,fl):
    glow(c,x,y+s*.6,s*5,(1,.78,.38),.6*fl);c.set_source_rgb(*NB);c.set_line_width(s*.08);c.arc(x,y+s*.12,s*.16,0,7);c.stroke();c.move_to(x-s*.32,y+s*.42);c.line_to(x,y+s*.2);c.line_to(x+s*.32,y+s*.42);c.fill();c.rectangle(x-s*.27,y+s*.42,s*.54,s*.6);c.fill();c.set_source_rgb(1,.86,.48);c.rectangle(x-s*.19,y+s*.48,s*.15,s*.46);c.fill();c.rectangle(x+s*.04,y+s*.48,s*.15,s*.46);c.fill();c.set_source_rgb(*NB);c.rectangle(x-s*.33,y+s*1.0,s*.66,s*.1);c.fill()
def hofhund(c,x,y,s,head,bark,col=NB):
    """sitzender Hofhund, head 0..1 dreht zum Wald hoch"""
    c.save();c.translate(x,y);c.scale(s,s);c.set_source_rgb(*col);c.set_line_cap(C.LINE_CAP_ROUND)
    c.move_to(-.34,0);c.curve_to(-.42,-.22,-.30,-.42,-.10,-.62);c.curve_to(-.02,-.72,.12,-.74,.18,-.62);c.curve_to(.24,-.45,.20,-.2,.22,-.03);c.line_to(.30,-.03);c.line_to(.30,0);c.close_path();c.fill()
    c.set_line_width(.07);c.move_to(-.30,-.04);c.curve_to(-.5,.0,-.6,-.06,-.66,-.18);c.stroke();c.set_line_width(.16);c.move_to(.06,-.62);c.line_to(.10,-.80);c.stroke()
    c.translate(.10,-.84);c.rotate(-.10-.32*head-.18*bark);c.move_to(-.13,.05);c.curve_to(-.15,-.08,-.08,-.14,.0,-.14);c.curve_to(.08,-.14,.12,-.08,.16,-.06);c.line_to(.34,-.03);c.curve_to(.37,-.01,.36,.03,.33,.035);c.line_to(.14,.04);c.line_to(.10,.12);c.line_to(-.1,.12);c.close_path();c.fill()
    c.save();c.translate(.10,.05);c.rotate(.55*bark);c.move_to(-.05,-.02);c.line_to(.20,-.01);c.line_to(.19,.03);c.line_to(-.02,.07);c.close_path();c.fill();c.restore()
    e=head;c.move_to(-.10,-.08);c.line_to(-.11-.06*(1-e),-.20-.10*e);c.line_to(.02,-.12);c.fill();c.move_to(-.02,-.10);c.line_to(.02-.08*(1-e),-.21-.10*e);c.line_to(.08,-.10);c.fill();c.restore()
def huf(c,x,y,s,rot=0,a=1):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s*.8)
    for dx,col,al in((.06,(.95,.96,1),.8),(0,(.17,.15,.32),1)):
        c.set_source_rgba(*col,al*a);c.set_line_width(.30);c.arc(dx,dx,.42,2.4,7.03);c.stroke()
    c.restore()
def wolken(c,y,t,a,col,sp=60,seed=1):
    r=R0(seed)
    for k in range(11): x=(r.uniform(0,1800)+t*sp*r.uniform(.6,1.4))%1800-360;s=r.uniform(200,420);c.save();c.translate(x,y+r.uniform(-90,90));c.scale(1,.22);g=C.RadialGradient(0,0,0,0,0,s);g.add_color_stop_rgba(0,*col,a);g.add_color_stop_rgba(1,*col,0);c.set_source(g);c.arc(0,0,s,0,7);c.fill();c.restore()
def zug(c,t,x0,y0,s,frau=False,n=5):
    """der ganze Zug, Anführer bei x0, dahinter steigt er an"""
    for k in range(n-1,-1,-1):
        z=s*(1-.10*k);x=x0-k*s*1.12;y=y0-k*s*.36+18*math.sin(t*2+k*1.3);last=k==n-1
        for j in range(2): blit(c,hund(t*13+k*2+j*2.6),230,240,x+s*(.55-.55*j)+20*math.sin(t*3+j+k),y+s*.40+j*s*.12,z/HS*1.25,.10,.95)
        ross(c,'horn' if k==0 else ('frau' if frau else 'leer') if last else 'speer',x,y,z,t*11+k*1.7,.10)
c1=cp
T_B=c1('Sonst')-.2;T_MA=c1('Marthe lacht')-.25;T_MI=c1('Um Mitter')-.25;T_ZU=c1('Hörner')-.2;T_WJ=c1('Die Wilde')-.2;T_LI=c1('Marthe wirft')-.25;T_LP=c1('Das letzte')-.25
T_DA=c1('Und auf dem')-.25;T_WI=c1('Dann ist wie')-.25;T_HE=c1('Nur ist')-.2;T_GR=c1('Es ist ein')-.15;T_WA=c1('Und am Wald')-.35;T_VO=c1('Von der')-.25;T_E=c1('Was hängt')-.2
CUTS=[k[1] for k in SC[:5]]+[T_MA,T_MI,T_ZU,T_WJ,T_LI,T_LP,T_DA,T_WI,T_HE,T_GR,T_WA,T_VO,T_E]
def schatten(c,t,t0,y,s,v=620):
    x=-500+(t-t0)*v
    for k,kind in enumerate(('horn','speer')): blit(c,pferd(kind,t*11+k),HX,HY,x-k*s*1.6,y,s/HS,0,1,(.10,.08,.22,.80))
    for k in range(3): blit(c,hund(t*13+k*2),230,240,x+s*(1.0-k*.8),y+40+20*(k%2),s/HS*.9,0,1,(.10,.08,.22,.75))
def hof(c,t,fl,P,sx,sy,win=(1,.78,.38),y=1080):
    back(c,P,sx,sy,190,fl);sun(c,sx,sy,105,P);wald(c,y,5,17,170,300,(.15,.13,.29));boden(c,y,NS,(.24,.23,.42))
def frame(t):
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s);c.set_line_cap(C.LINE_CAP_ROUND)
    i=next((k for k,(a,b) in enumerate(SC) if t<b),5);a,b=SC[i];fl=1+.018*math.sin(t*7.3)+.014*math.sin(t*12.1+1)
    def v(x,y): return min(1,max(0,(t-x)/(y-x)))
    y0=560
    if i==0 or t>=T_E:
        q=v(0,b) if i==0 else v(T_E,DUR);zoom(c,540,950,1.0+.09*q);hof(c,t,fl,P_RAUH,560,820)
        w=1+1.1*ease(v(T_B-.3,T_B+1.2)) if i==0 else 1;leine(c,y0,1330)
        f=ease(v(T_B+.75,b)) if i==0 else 0;c.save()
        if f>0: c.translate(540+900*f*f,900-900*f);c.rotate(.9*f);c.scale(1-.35*f,1-.35*f);c.translate(-540,-900)
        laken(c,190,890,lambda x:ly(x,y0)+4,700,t*(1+.6*(w-1)),w,lambda:schatten(c,t,-.35 if i==0 else T_E+.5,1130,330),.55,pins=f==0);c.restore()
        if f>0:
            for x in(204,428,660,876): klammer(c,x,ly(x,y0)+10)
        c.identity_matrix();snow(c,t,110,3,.85)
    elif i==1 and t<T_MA:
        q=v(a,T_MA);zoom(c,495,900,1.0+.10*q);back(c,P_RAUH,800,470,190,fl);sun(c,800,470,95,P_RAUH);wald(c,1000,7,15,330,520,(.13,.11,.26));boden(c,1010,(.42,.43,.65),(.3,.3,.5));dorf(c,1140,NB)
        for x in(-10,260,710,960): glow(c,x+40,1090,130,(1,.75,.35),.35*fl)
        boden(c,1130,NS,(.20,.19,.37));tanne(c,60,1650,620,NB,1,1);tanne(c,1040,1700,560,NB,2,1);snow(c,t,150,4,.9)
    elif i==1 and t<T_MI:
        q=v(T_MA,T_MI);zoom(c,480,1000,1.0+.08*q);hof(c,t,fl,P_RAUH,250,470);haus(c,760,1130,330,230,(.10,.085,.2));glow(c,860,1010,260,(1,.75,.35),.35*fl);boden(c,1125,NS,(.22,.21,.40))
        t1=c1('Sie hängt')-.1;g=ease(v(t1,t1+1.3));lach=math.sin(t*13)*.03*(1-g)*v(T_MA+.2,T_MA+.5);leine(c,690,1360)
        # Korb, Laken steigt auf die Leine
        c.set_source_rgb(*NB);c.move_to(690,1400);c.line_to(715,1500);c.line_to(885,1500);c.line_to(910,1400);c.close_path();c.fill()
        if g<.95: c.move_to(700,1402);c.curve_to(720,1350,790,1370,810,1345);c.curve_to(860,1350,890,1370,900,1402);c.close_path();c.set_source_rgb(*CREAM);c.fill()
        if g>.02: c.save();c.rectangle(0,0,W,1420);c.clip();laken(c,470,900,lambda x:ly(x,690)+4+720*(1-g)*(.5+.5*(x-470)/430),460,t,.5,halo=.5*g,pins=g>.98);c.restore()
        marthe(c,330,1500,800,1,((.7+1.75*g,1.0+1.55*g),(.4+1.8*g,.9+1.55*g)),-.06*(1-g)+lach,-.18*(1-g)-.12*g+lach,t=t);snow(c,t,110,5,.85)
    elif i==1:
        q=v(T_MI,b);still=v(c1('Um Mitter')+2.0,c1('Um Mitter')+2.5);e=cap('Um Mitter')[1]-.35;hd=ease(v(e-.4,e+.3));bark=(1-hd)*max(0,math.sin(t*11))*(1 if math.sin(t*2.6)>-.5 else 0)
        zoom(c,560,1000,1.0+.13*q);back(c,P_RAUH,740,560,190,fl);sun(c,740,560,200,P_RAUH);wald(c,1120,9,13,280,470,(.13,.11,.26));boden(c,1120,NS,(.2,.19,.37))
        c.set_source_rgb(*NB);c.rectangle(-40,1110,330,330);c.fill();c.move_to(-90,1130);c.line_to(125,930);c.line_to(345,1130);c.fill();c.set_source_rgb(.84,.86,1);c.move_to(-95,1128);c.line_to(125,905);c.line_to(352,1128);c.line_to(325,1128);c.line_to(125,942);c.line_to(-65,1128);c.fill();c.set_source_rgb(.01,.008,.03);c.arc(125,1290,85,3.14,6.29);c.rectangle(40,1290,170,150);c.fill()
        boden(c,1425,(.42,.43,.64),(.13,.12,.27));hofhund(c,560,1450,560,hd,bark);snow(c,t,110,6,.85)
        if hd<.5 and bark>.3:
            c.set_source_rgba(1,1,1,.16);c.arc(870,930,36+30*bark,0,7);c.fill()
    elif i==2 and t<T_ZU:
        q=v(a,T_ZU);zoom(c,540,1000,1.0+.08*q);back(c,P_HUNT,540,900,230,fl);wolken(c,650,t,.35,(.75,.95,.95),120);n=ease(q)
        glow(c,540,960,300+420*n,(.8,1,.95),.4+.5*n)
        for k in range(9): zz=60+90*n;ross(c,'horn' if k==4 else 'speer',250+k*72+30*math.sin(k*9)+60*q,950-170*n+26*math.sin(k*2.3),zz,t*11+k,.0,n**.5,.0)
        wald(c,1130,3,15,240,400,(.08,.10,.20));wald(c,1330,4,10,380,560,(.04,.05,.12));boden(c,1320,(.24,.33,.46),(.05,.06,.14),30);snow(c,t,90,7,.8)
    elif i==2 and t<T_WJ:
        q=v(T_ZU,T_WJ);zoom(c,540,900,1.02+.02*math.sin(t*2));back(c,P_HUNT,620,560,220,fl);sun(c,620,560,150,P_HUNT);wolken(c,430,t,.35,(.75,.95,.95),260);zug(c,t,330+1500*q,940+130*q,300)
        wolken(c,1080,t,.35,(.7,.9,.92),420,3);r=R0(5)
        for k in range(17): x=(k*100-(t-T_ZU)*190)%1700-300;tanne(c,x,1560,300+200*r.random(),(.04,.05,.12),k)
        c.set_source_rgb(.04,.05,.12);c.rectangle(-300,1540,1800,900);c.fill();snow(c,t,110,8,.8)
    elif i==2 and t<T_LI:
        q=v(T_WJ,T_LI);zoom(c,600,850,1.0+.12*q);back(c,P_HUNT,560,700,300,fl);sun(c,560,700,290,P_HUNT);wolken(c,520,t,.3,(.75,.95,.95),400)
        for k in(1,2): ross(c,'speer',430-k*330,1130-k*120,460,t*11+k*1.7,.04,.55,.2)
        ross(c,'horn',470+50*q,1300,680,t*11,.03,1,.6)
        for k in range(3): blit(c,hund(t*13+k*2.1),230,240,180+k*330+60*q,1390+26*(k%2),1.25,.03)
        wolken(c,1500,t,.55,(.55,.78,.84),600,4);c.identity_matrix();snow(c,t*1.6,130,9,.85)
    elif i==2:
        P=P_HUNT;lp_=t>=T_LP;q=v(T_LI,T_LP) if not lp_ else v(T_LP,b);zoom(c,540,1200,1.0+.07*q);back(c,P,520,560,210,fl);sun(c,520,560,120,P);wald(c,1090,5,15,200,340,(.09,.11,.22));boden(c,1090,(.52,.64,.76),(.14,.18,.31))
        leine(c,690,1330,sway=30*math.sin(t*9)*(1-(q if lp_ else 0)))
        if not lp_:
            fa=ease(v(T_LI+.15,T_LI+.75));g=ease(v(T_LI+.8,T_LP));c.save()
            if g>0: c.translate(700+700*g,900-600*g);c.rotate(.8*g);c.translate(-700,-900)
            laken(c,470,900,lambda x:ly(x,690)+4,460,t*2,1.8,halo=.4,pins=g==0);c.restore()
            for k in range(3): ross(c,'speer',-250+k*-520+1750*q,860+30*math.sin(k*3),400,t*11+k*1.7,.05,1,.4)
            if fa<1: c.save();c.translate(360,1500+100*fa);c.rotate(1.25*fa);marthe(c,0,0,760*(1-.25*fa),1,((1.2+fa,1.5+fa),(.8+fa,1.3+fa)),.1+.2*fa,.2,t=t);c.restore()
            else: liegt(c,470,1620,620,t)
        else:
            x=-420+1000*ease(v(T_LP,T_LP+2.2))+ (1100*ease(v(b-.9,b+.4)));sl=t;ross(c,'leer',x,1330,640,sl*7,-.02,1,.7);liegt(c,520,1620,620,t)
            glow(c,x,1580,420,(.8,1,.97),.25)
        boden(c,1610,(.42,.53,.66),(.10,.13,.24),14);snow(c,t*(1.6 if not lp_ else .8),120,10,.85)
    elif i==3 and t<T_DA:
        q=v(a,T_DA);zoom(c,540,900,1.0+.09*q);back(c,P_DAWN,760,900,200,fl);sun(c,760,900,90,P_DAWN);wald(c,1080,5,17,170,300,(.36,.28,.44));boden(c,1080,(.93,.84,.90),(.42,.38,.58));leine(c,y0+60,1330,(.13,.09,.19),sway=8*math.sin(t*2))
        for x,r_ in((300,.1),(640,-.3)): c.save();c.translate(x,ly(x,y0+60)+6);c.rotate(r_+.15*math.sin(t*2+x));klammer(c,0,0,1.2);c.restore()
        c.save();c.translate(655,ly(655,y0+60)+20);c.rotate(.2*math.sin(t*3));c.move_to(-12,0);c.line_to(26,-2);c.line_to(20,46);c.line_to(8,30);c.line_to(0,64);c.line_to(-14,34);c.close_path();c.set_source_rgb(*CREAM);c.fill();c.restore()
        marthe(c,250,1500,700,1,((.1,.3),(-.05,.15)),0,-.28,(.13,.09,.19),t)
    elif i==3:
        q=v(T_DA,b);zoom(c,560,850,1.0+.09*q);back(c,P_DAWN,250,480,180,fl);sun(c,250,480,85,P_DAWN);wald(c,1000,5,15,170,300,(.36,.28,.44));boden(c,1000,(.9,.80,.87),(.5,.44,.62))
        D_=(.13,.09,.19);c.set_source_rgb(*D_);c.rectangle(170,1180,900,800);c.fill();c.rectangle(790,470,120,330);c.fill();c.set_source_rgb(.97,.92,.97);c.rectangle(775,452,150,34);c.fill()
        wolken(c,360,t,.0,(1,1,1));r=R0(2)
        for k in range(7): f=((t*.12+k/7)%1);c.set_source_rgba(.95,.88,.92,.35*(1-f));c.arc(850+90*f+18*math.sin(f*7+t),440-300*f,22+60*f,0,7);c.fill()
        g=C.LinearGradient(0,680,0,1240);g.add_color_stop_rgb(0,.99,.93,.96);g.add_color_stop_rgb(1,.72,.68,.86);c.set_source(g);c.move_to(300,690);c.curve_to(500,672,800,676,1300,684);c.line_to(1300,1240);c.curve_to(900,1262,400,1240,40,1258);c.curve_to(60,1160,220,860,300,690);c.fill()
        c.set_source_rgba(.45,.38,.6,.5);c.set_line_width(4);c.move_to(60,1235);c.curve_to(400,1215,900,1238,1300,1218);c.stroke()
        for x in range(90,1100,74): L=30+44*r.random();c.move_to(x-9,1244);c.line_to(x+9,1244);c.line_to(x,1244+L);c.set_source_rgb(.88,.88,.98);c.fill()
        for x in(330,700): c.set_source_rgb(1,.80,.45);c.rectangle(x,1330,170,200);c.fill();c.set_source_rgb(*D_);c.set_line_width(12);c.move_to(x+85,1330);c.rel_line_to(0,200);c.move_to(x,1430);c.rel_line_to(170,0);c.stroke()
        n=10
        for k in range(n):
            f=k/(n-1);al=ease(v(T_DA+.25+k*.17,T_DA+.45+k*.17));x=190+560*f+(26 if k%2 else -26);y=1170-430*f+(18 if k%2 else -10)
            if al>0: huf(c,x,y,62-16*f,.75,al)
        c.set_source_rgba(.17,.15,.32,1)
    elif i==4 and t<T_WI:
        q=v(a,T_WI);k=min(2,int(q*3));PS=(((.98,1,.78),(.60,.74,.42),(.20,.34,.20)),((1,.92,.62),(.90,.66,.28),(.42,.26,.12)),((1,.78,.50),(.70,.36,.22),(.22,.10,.14)))[k];FC=((.22,.36,.16),(.48,.34,.12),(.34,.16,.12))[k];TC=((.28,.42,.22),(.42,.40,.16),(.46,.20,.12))[k];f=q*3-k
        zoom(c,540,900,1.0+.09*q);sx=(260,540,800)[k];back(c,PS,sx,480,200,fl);sun(c,sx,480,105,PS);wald(c,1080,5,17,170,300,TC);grass(c,1090,k+1,120,30,90,FC,.05*math.sin(t*2));DK=tuple(x*.28 for x in FC);leine(c,y0+60,1330,DK,sway=8*math.sin(t*2),schnee=0);grass(c,1700,7,46,120,280,DK,.05*math.sin(t*2),11)
        r=R0(k)
        if k==2:
            for j in range(26): x=(r.uniform(0,1200)+t*120)%1200-60;y=(r.uniform(0,1500)+t*210)%1500;c.save();c.translate(x,y);c.rotate(t*3+j);c.scale(15,7);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(.62,.22,.10);c.fill()
        elif k==0:
            for j in range(5): x=140+j*190+q*260;y=760-60*(j%3)+20*math.sin(t*3+j);w=22*math.sin(t*12+j);c.set_source_rgb(*DK);c.set_line_width(7);c.move_to(x-34,y-w);c.curve_to(x-14,y-10,x-6,y,x,y+4);c.curve_to(x+6,y,x+14,y-10,x+34,y-w);c.stroke()
        if .0<f<.12 and k: c.set_source_rgba(1,.97,.9,.6*(1-f/.12));c.paint()
    elif i==4 and t<T_HE:
        q=v(T_WI,T_HE);zoom(c,620,850,1.0+.22*ease(q));hof(c,t,fl,P_RAUH,230,460);leine(c,690,1330)
        t1=c1('Und das Laken')-.1;g=ease(v(t1,t1+.6))
        # aus der Ferne sieht es noch wie ein Laken aus
        if g>0: c.push_group();laken(c,560,800,lambda x:ly(x,690)+4,430,t,.35,halo=.6,pins=False);klammer(c,570,730);klammer(c,790,725);c.pop_group_to_source();c.paint_with_alpha(g)
        hx,hy=marthe(c,250,1500,760,1,((.95,1.35),(-.05,.1)),.02,-.05,t=t);laterne(c,hx,hy,70,fl);snow(c,t,130,11,.85)
    elif i==4 and t<T_GR:
        q=v(T_HE,T_GR);zoom(c,540,900,1.02+.12*ease(q));back(c,P_HUNT,540,850,260,fl);wald(c,1180,5,13,260,420,(.09,.11,.22));boden(c,1180,(.5,.62,.75),(.13,.17,.3));leine(c,470,1500,(.04,.04,.10));hemd(c,540,512,730,t);snow(c,t,110,12,.85)
    elif i==4 and t<T_WA:
        q=v(T_GR,T_WA);zoom(c,540,1000,1.0+.08*q);back(c,P_HUNT,560,700,230,fl);sun(c,560,560,120,P_HUNT);wald(c,1090,5,15,200,340,(.09,.11,.22));boden(c,1090,(.5,.62,.75),(.13,.17,.3));leine(c,620,1400,(.04,.04,.10))
        hemd(c,740,ly(740,620)+4,700,t);hx,hy=marthe(c,300,1445,860,1,((.75+.1*math.sin(t),1.25),(-.05,.1)),-.04*ease(q*2),-.05,(.045,.045,.10),t);laterne(c,hx,hy,70,fl);snow(c,t,110,13,.85)
    elif i==4:
        q=v(T_WA,b);zoom(c,560,1000,1.0+.16*ease(q));back(c,P_HUNT,560,760,260,fl);sun(c,560,620,140,P_HUNT);wald(c,1120,6,17,420,640,(.09,.11,.22),0,(330,800));wolken(c,1090,t,.3,(.7,.9,.92),30);boden(c,1130,(.5,.62,.75),(.10,.13,.25))
        glow(c,560,930,520,(.8,1,.97),.6);blit(c,steh(),HX,HY,540,1270,.98)
        for k in range(4): f=(t*.35+k/4)%1;c.set_source_rgba(.9,1,1,.35*(1-f));c.arc(540+440+90*f,1270-460-10*f+8*k%9,8+34*f,0,7);c.fill()
        tanne(c,60,1640,900,(.035,.04,.10),1,0);tanne(c,1050,1660,860,(.035,.04,.10),2,0);boden(c,1600,(.20,.26,.40),(.05,.06,.14));snow(c,t,150,14,.9)
    elif t<T_VO:
        q=v(a,T_VO);zoom(c,560,850,1.0+.10*q);back(c,P_HUNT,560,700,300,fl);sun(c,560,700,290,P_HUNT);wolken(c,480,t,.3,(.75,.95,.95),400)
        for k in(1,2): ross(c,'speer',560+k*400,1060-k*110,460,t*11+k*1.7,.03,.6,.2)
        ross(c,'frau',450+70*q,1290,690,t*9,.03,1,.7);wolken(c,1500,t,.55,(.55,.78,.84),600,4);c.identity_matrix();snow(c,t*1.4,130,9,.85)
    else:
        q=v(T_VO,T_E);zoom(c,495,900,1.10-.08*q);back(c,P_HUNT,540,620,230,fl);sun(c,540,620,120,P_HUNT);wolken(c,430,t,.3,(.75,.95,.95),200);wald(c,1000,7,15,330,480,(.09,.11,.22));boden(c,1010,(.36,.45,.60),(.3,.35,.5));dorf(c,1140,(.04,.04,.10));boden(c,1130,(.5,.62,.75),(.10,.13,.25))
        zug(c,t,500+700*q,560+40*q,170,True);snow(c,t,130,15,.85)
    c.identity_matrix();c.set_source_surface(OV,0,0);c.paint()
    if i==0: text(c,'Verbotene Sagen',300,104,'Grenze Gotisch');text(c,'Nr. 4  ·  Die Wilde Jagd',370,50)
    if t>T_E+.5: text(c,'Die Wilde Jagd',340,112,'Grenze Gotisch',ease((t-T_E-.5)/.6))
    for x,y,s_ in chunks:
        if x<=t<y: text(c,s_,1420,82 if len(s_)<24 else 74,sw=13)
    for q in CUTS:
        d=abs(t-q)
        if d<.12: c.set_source_rgba(.02,.02,.05,.8*(1-d/.12));c.paint()
    s.flush();return s
def liegt(c,x,y,L,t,col=NB):
    """Marthe liegt mit dem Gesicht im Schnee, Hände über dem Kopf"""
    c.save();c.translate(x,y);b=.006*math.sin(t*6);c.scale(L,L);c.set_source_rgb(*col);c.set_line_cap(C.LINE_CAP_ROUND)
    c.move_to(-.55,.02);c.curve_to(-.55,-.10,-.45,-.17,-.30,-.18-b);c.curve_to(-.10,-.20-b,.0,-.13,.10,-.16-b);c.curve_to(.20,-.18-b,.27,-.14,.30,-.05);c.line_to(.32,.02);c.close_path();c.fill()
    c.move_to(.24,.02);c.curve_to(.22,-.12,.33,-.17,.41,-.13);c.curve_to(.48,-.10,.48,.0,.46,.02);c.close_path();c.fill()
    c.set_line_width(.055);c.move_to(.20,-.10);c.line_to(.36,-.19);c.line_to(.46,-.10);c.stroke()
    c.set_line_width(.06);c.move_to(-.53,-.01);c.line_to(-.64,-.03);c.stroke();c.move_to(-.70,.02);c.line_to(-.68,-.08);c.line_to(-.62,-.06);c.line_to(-.60,.02);c.fill();c.restore()
exec(src[src.index('def rgb'):])
