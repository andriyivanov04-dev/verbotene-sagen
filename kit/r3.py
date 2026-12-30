# Folge 3: Der Schlangenkönig. Holt Bausteine aus r.py und r2.py, bringt Schlangen, Pferd, Reiter, Mauer, Schloss und Schnee mit.
r2=open('r2.py').read();exec(r2[:r2.index('# ---------- Regal')])
P_WIESE=((1,.95,.66),(.74,.72,.28),(.15,.27,.10))
P_JAGD=((1,.74,.40),(.76,.30,.16),(.18,.06,.09))
P_GOLD=((1,.86,.50),(.62,.36,.20),(.12,.07,.12))
P_SNOW=((.90,.95,1),(.40,.50,.68),(.07,.10,.21))
GOLD=(1,.80,.22);SNOW=(.62,.71,.84)
def cp(s): return cap(s)[0]
def bez(p,n=16):
    """glatte Kurve durch Punkte (Catmull-Rom)"""
    p=[p[0]]+list(p)+[p[-1]];o=[]
    for i in range(1,len(p)-2):
        a,b,cc,d=map(np.array,p[i-1:i+3])
        for k in range(n):
            t=k/n;o.append(.5*((2*b)+(-a+cc)*t+(2*a-5*b+4*cc-d)*t*t+(-a+3*b-3*cc+d)*t**3))
    o.append(np.array(p[-2],float));return np.array(o,float)
def ribbon(c,q,w):
    d=np.gradient(q,axis=0);d/=np.maximum(1e-6,np.hypot(d[:,0],d[:,1]))[:,None];nx=np.stack([-d[:,1],d[:,0]],1);w=np.asarray(w)[:,None]
    A=q+nx*w;B=(q-nx*w)[::-1];c.move_to(*A[0])
    for x in A[1:]: c.line_to(*x)
    for x in B: c.line_to(*x)
    c.close_path()
def crown(c,x,y,s,rot=0,gl=.6):
    if gl: glow(c,x,y-s*.3,s*2.2,(1,.85,.35),gl)
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s,s)
    c.move_to(-.42,0);c.line_to(-.56,-.58);c.line_to(-.28,-.30);c.line_to(0,-.78);c.line_to(.28,-.30);c.line_to(.56,-.58);c.line_to(.42,0);c.curve_to(.2,.09,-.2,.09,-.42,0);c.close_path()
    c.set_source_rgb(*GOLD);c.fill_preserve();c.set_source_rgb(.30,.16,.03);c.set_line_width(.055);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke()
    for px,py in((-.56,-.60),(0,-.80),(.56,-.60)): c.arc(px,py,.085,0,7);c.set_source_rgb(1,.95,.7);c.fill_preserve();c.set_source_rgb(.30,.16,.03);c.set_line_width(.035);c.stroke()
    c.set_source_rgba(.45,.24,.04,.8);c.set_line_width(.04);c.move_to(-.44,-.13);c.curve_to(-.2,-.04,.2,-.04,.44,-.13);c.stroke();c.restore()
UP=[(-.10,-.06),(.20,-.17),(.10,-.36),(-.13,-.52),(-.07,-.74),(.06,-.84)]
DOWN=[(-.10,-.06),(.16,-.17),(.02,-.36),(.04,-.56),(.28,-.58),(.45,-.36)]
def king(c,x,y,h,t,d=1,bow=0,crowned=True,halo=.7,eye=1):
    """Schlangenkönig: ausgeschnittenes Licht"""
    glow(c,x,y-h*.5,h*.85,(1,.98,.84),halo);c.save();c.translate(x,y);c.scale(h*d,h);c.set_line_join(C.LINE_JOIN_ROUND)
    # Schwanz und Ringe
    q=bez([(-.30,-.03),(-.48,-.05),(-.60,-.01),(-.72,-.05),(-.80,-.12+.015*math.sin(t*3))]);w=np.linspace(.05,.004,len(q))
    ribbon(c,q,w+.008);c.set_source_rgb(*EDGE);c.fill();ribbon(c,q,w);c.set_source_rgb(*CREAM);c.fill()
    for k,(rx,yy) in enumerate(((.40,-.045),(.33,-.115),(.25,-.18))):
        c.save();c.translate(0,yy);c.scale(rx,.075);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(*CREAM);c.fill_preserve();c.set_source_rgb(*EDGE);c.set_line_width(.010);c.stroke()
        c.set_source_rgba(.45,.32,.16,.45);c.set_line_width(.005)
        for j in range(-6,7): a=j/7;c.move_to(rx*a,yy+.072*math.sqrt(1-a*a));c.line_to(rx*a*.94+.012,yy+.072*math.sqrt(1-a*a)-.045);c.stroke()
    sw=.018*math.sin(t*1.6);P=[(a+(e-a)*bow+sw*(i/5)*(1-bow),b+(f-b)*bow) for i,((a,b),(e,f)) in enumerate(zip(UP,DOWN))]
    q=bez(P);n=len(q);w=np.interp(np.arange(n)/n,[0,.4,.8,1],[.085,.075,.056,.050])
    ribbon(c,q,w+.009);c.set_source_rgb(*EDGE);c.fill();ribbon(c,q,w);c.set_source_rgb(*CREAM);c.fill()
    dd=np.gradient(q,axis=0);dd/=np.hypot(dd[:,0],dd[:,1])[:,None]
    c.set_source_rgba(.45,.32,.16,.42);c.set_line_width(.005)
    for i in range(5,n-4,3):
        nx,ny=-dd[i][1],dd[i][0];a=q[i]+np.array([nx,ny])*w[i]*.85;b=q[i]-np.array([nx,ny])*w[i]*.85;m=q[i]+dd[i]*.028;c.move_to(*a);c.curve_to(*m,*m,*b);c.stroke()
    # Kopf
    hx,hy=q[-1];an=.10+bow*.95;c.translate(hx,hy);c.rotate(an)
    f=math.sin(t*2.3)
    if f>.2:
        l=.09*min(1,(f-.2)*3);c.set_source_rgb(.55,.10,.08);c.set_line_width(.009);c.move_to(.15,.02);c.line_to(.15+l,.03);c.line_to(.19+l,.012);c.move_to(.15+l,.03);c.line_to(.185+l,.055);c.stroke()
    def head():
        c.move_to(-.07,-.05);c.curve_to(-.04,-.10,.03,-.105,.08,-.07);c.curve_to(.13,-.045,.18,-.02,.18,.008);c.curve_to(.17,.045,.08,.062,.0,.06);c.curve_to(-.04,.06,-.07,.05,-.07,.04);c.close_path()
    head();c.set_source_rgb(*EDGE);c.set_line_width(.018);c.stroke();head();c.set_source_rgb(*CREAM);c.fill()
    c.set_source_rgba(.3,.2,.1,.8);c.set_line_width(.006);c.move_to(.178,.015);c.curve_to(.12,.030,.07,.028,.02,.016);c.stroke()
    c.save();c.translate(.055,-.028);c.scale(.030,.024);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(.05,.05,.04);c.fill()
    if eye: c.arc(.060,-.030,.0095,0,7);c.set_source_rgb(1,.80,.25);c.fill()
    if crowned: crown(c,-.012,-.082,.165,-.18,.35)
    c.restore()
def snake(c,x,y,L,t,col,d=1,ph=0,w=9,eye=(1,.85,.4),lift=0):
    """schwarze Schlange, kriecht in Richtung d, Kopf bei x"""
    q=np.array([(x-d*L*(1-f),y+L*.055*math.sin(f*11-t*7+ph)*(1.05-f*.7)-lift*max(0,f-.72)**1.0*L*1.6) for f in np.linspace(0,1,46)]);ww=w*np.interp(np.linspace(0,1,46),[0,.35,.85,.93,1],[.1,.9,.8,1.25,.45]);ribbon(c,q,ww);c.set_source_rgb(*col);c.fill()
    if eye: c.arc(q[-3][0],q[-3][1]-w*.35,w*.26,0,7);c.set_source_rgb(*eye);c.fill()
def cloth(c,x,y,w,t=0,a=1):
    """weißes Tuch im Gras"""
    glow(c,x,y,w*.75,(1,1,.92),.5*a);c.move_to(x-w*.5,y+w*.02);c.curve_to(x-w*.44,y-w*.05,x-w*.40,y-w*.09,x-w*.34,y-w*.12);c.curve_to(x-w*.1,y-w*.10,x+w*.1,y-w*.14,x+w*.36,y-w*.115);c.curve_to(x+w*.42,y-w*.06,x+w*.48,y-w*.03,x+w*.52,y+w*.03)
    c.curve_to(x+w*.3,y+w*.10,x+w*.12,y+w*.06,x,y+w*.10);c.curve_to(x-w*.2,y+w*.07,x-w*.34,y+w*.10,x-w*.5,y+w*.02);c.close_path();c.set_source_rgb(*CREAM);c.fill_preserve();c.set_source_rgb(*EDGE);c.set_line_width(4);c.stroke()
    c.set_source_rgba(.5,.4,.25,.4);c.set_line_width(3)
    for k in(-.28,-.08,.14,.33): c.move_to(x+k*w,y+w*.055);c.curve_to(x+k*w*.95,y+w*.0,x+k*w*.85,y-w*.04,x+k*w*.75,y-w*.09);c.stroke()
def rider(c,x,y,h,d=1,arms=((.3,.5),(.1,.3)),lean=0,t=0,legs=True,col=INK,wind=0,hat=True,look=0):
    """Reiter: Schlapphut mit Feder, Umhang, Stiefel"""
    c.save();c.translate(x,y);c.scale(h*d,h);c.set_source_rgb(*col);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND)
    if legs:
        for q in(-1,1):
            c.set_line_width(.075);c.move_to(q*.035,-.48);c.line_to(q*.075,-.24);c.line_to(q*.075,-.03);c.stroke();c.set_line_width(.095);c.move_to(q*.075,-.23);c.line_to(q*.075,-.05);c.stroke();c.move_to(q*.075-.05,0);c.line_to(q*.075-.04,-.05);c.line_to(q*.075+.06,-.05);c.curve_to(q*.075+.11,-.04,q*.075+.12,-.01,q*.075+.12,0);c.close_path();c.fill()
    c.translate(0,-.46);c.rotate(lean)
    f=.02*math.sin(t*5)
    if wind: # Umhang flattert
        c.move_to(.03,-.36);c.curve_to(-.15,-.36,-.3,-.30+f,-.46,-.34+2*f);c.curve_to(-.42,-.24,-.5,-.18-f,-.52,-.08+3*f);c.curve_to(-.36,-.10,-.2,-.02+f,-.05,-.02);c.close_path();c.fill()
    else:
        c.move_to(-.02,-.37);c.curve_to(-.12,-.33,-.17,-.1,-.19,.22+f);c.curve_to(-.12,.25,-.05,.22,.02,.24);c.line_to(.05,-.3);c.close_path();c.fill()
    c.move_to(-.075,.06);c.curve_to(-.085,-.1,-.12,-.25,-.09,-.33);c.curve_to(-.05,-.375,.05,-.375,.08,-.33);c.curve_to(.115,-.24,.08,-.1,.085,.06);c.close_path();c.fill()
    c.set_line_width(.055);c.move_to(0,-.34);c.line_to(.008,-.41);c.stroke();hand=None;c.set_line_width(.05)
    for a,b in arms:
        ex,ey=.02+math.sin(a)*.17,-.30+math.cos(a)*.17;hx,hy=ex+math.sin(b)*.17,ey+math.cos(b)*.17;c.move_to(.01,-.30);c.line_to(ex,ey);c.line_to(hx,hy);c.stroke();c.arc(hx,hy,.032,0,7);c.fill();hand=hand or c.user_to_device(hx,hy)
    c.save();c.translate(.01,-.45);c.rotate(look);c.save();c.scale(.055,.066);c.arc(0,0,1,0,7);c.restore();c.fill()
    c.move_to(.04,-.04);c.curve_to(.055,-.01,.06,0,.080,.012);c.curve_to(.068,.022,.062,.03,.066,.045);c.curve_to(.07,.075,.04,.085,.01,.065);c.close_path();c.fill()
    if hat:
        c.move_to(-.17,-.005);c.curve_to(-.12,-.05,-.08,-.045,-.07,-.05);c.curve_to(-.075,-.13,-.05,-.155,0,-.145);c.curve_to(.05,-.15,.07,-.12,.065,-.05);c.curve_to(.1,-.05,.13,-.055,.17,-.075);c.curve_to(.14,-.02,.05,-.015,0,-.015);c.curve_to(-.06,-.01,-.12,.01,-.17,-.005);c.close_path();c.fill()
        c.move_to(-.05,-.07);c.curve_to(-.14,-.16,-.22,-.20+f,-.30,-.17+f);c.curve_to(-.22,-.13,-.14,-.08,-.05,-.05);c.close_path();c.fill()
    c.restore();c.restore();return c.device_to_user(*hand)
def horse(c,x,y,s,ph=0,run=1,rot=0,col=INK,pose=None):
    """Pferd nach rechts, (x,y)=Boden unter dem Bauch"""
    c.save();c.translate(x,y);c.scale(s,s);c.translate(0,-.62);c.rotate(rot);c.translate(0,.62);c.set_source_rgb(*col);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND)
    def leg(hx,hy,a,b,hind):
        kx,ky=hx+math.sin(a)*.26,hy+math.cos(a)*.26;fx,fy=kx+math.sin(b)*.27,ky+math.cos(b)*.27
        c.set_line_width(.105 if hind else .085);c.move_to(hx,hy);c.line_to((hx+kx)/2,(hy+ky)/2);c.stroke();c.set_line_width(.062);c.move_to((hx+kx)/2,(hy+ky)/2);c.line_to(kx,ky);c.stroke();c.set_line_width(.040);c.line_to(kx,ky);c.move_to(kx,ky);c.line_to(fx,fy);c.stroke()
        c.save();c.translate(fx,fy);c.rotate(-b*.8);c.move_to(-.028,-.01);c.line_to(.025,-.01);c.line_to(.055,.045);c.line_to(-.03,.045);c.close_path();c.fill();c.restore()
    if pose=='jump': L=[(-.34,-.55,-.75,-1.05,1),(-.30,-.55,-.60,-.95,1),(.30,-.52,1.15,-.15,0),(.33,-.52,1.35,.15,0)]
    elif run:
        L=[]
        for hx,o,hind in((-.36,0,1),(-.31,.7,1),(.29,2.7,0),(.33,3.4,0)):
            a=.72*math.sin(ph+o);k=max(0,math.cos(ph+o));L.append((hx,-.54,a,a-(1.25*k+.15) if not hind else a-(.9*k)-.15+.1,hind))
    else: L=[(-.36,-.54,.10,-.12,1),(-.30,-.54,-.02,-.10,1),(.29,-.54,.02,0,0),(.34,-.54,.12,.0,0)]
    for l in L: leg(*l)
    # Rumpf, Hals, Kopf
    c.move_to(-.46,-.62);c.curve_to(-.47,-.78,-.34,-.82,-.20,-.78);c.curve_to(-.05,-.74,.08,-.74,.20,-.80);c.curve_to(.33,-.90,.42,-1.06,.52,-1.13);c.curve_to(.55,-1.16,.555,-1.20,.575,-1.23);c.curve_to(.595,-1.19,.60,-1.16,.615,-1.13);c.curve_to(.68,-1.06,.75,-.97,.80,-.90);c.curve_to(.83,-.85,.79,-.81,.75,-.825);c.curve_to(.68,-.87,.62,-.90,.57,-.92);c.curve_to(.52,-.80,.49,-.66,.40,-.52);c.curve_to(.30,-.44,.10,-.42,-.08,-.44);c.curve_to(-.22,-.46,-.42,-.42,-.46,-.62);c.close_path();c.fill()
    f=.03*math.sin(ph*1.0)
    for k in range(6): # Mähne
        a=k/5;mx,my=.55-.30*a,-1.13+.32*a;c.move_to(mx+.03,my);c.curve_to(mx-.06,my-.06+f,mx-.13,my-.03,mx-.19,my+.02+f);c.curve_to(mx-.12,my+.05,mx-.05,my+.06,mx+.0,my+.08);c.close_path();c.fill()
    b=1 if run or pose else .35 # Schweif
    c.move_to(-.43,-.74);c.curve_to(-.55,-.80,-.62-.1*b,-.74+f,-.52-.42*b,-.60+.18*(1-b)+f*2);c.curve_to(-.55-.25*b,-.58+.2*(1-b),-.58,-.60,-.44,-.62);c.close_path();c.fill()
    c.restore()
def riding(c,x,y,s,ph,t,rot=0,pose=None,look=0):
    bob=.03*s*math.sin(ph) if not pose else 0;horse(c,x,y+bob,s,ph,1,rot,pose=pose)
    c.save();c.translate(x,y+bob-s*.62);c.rotate(rot);c.translate(-.02*s,-.12*s)
    c.set_source_rgb(*INK);c.set_line_width(s*.10);c.move_to(0,-.03*s);c.line_to(.14*s,.13*s);c.line_to(.07*s,.32*s);c.stroke();c.set_line_width(s*.07);c.line_to(.07*s,.32*s);c.move_to(.07*s,.32*s);c.line_to(.16*s,.33*s);c.stroke()
    hx,hy=rider(c,0,.46*.95*s+.0*s,.95*s,1,((-1.9+.1*math.sin(ph),-2.5),(1.2,1.5)),.30,t*2,False,wind=1,look=look)
    # Beute: Tuch als Bündel mit Krone
    r=s*.13;c.save();c.translate(hx,hy);w=.1*math.sin(ph)
    glow(c,-r*1.2,-r*.6,s*.38,(1,.9,.5),.45);c.move_to(-r*.2,-r*.6);c.curve_to(-r*1.8,-r*1.0+w*r,-r*2.6,-r*.1,-r*3.6,r*.3+3*w*r);c.curve_to(-r*2.6,r*.7,-r*1.6,r*1.0,-r*.2,r*.8);c.curve_to(r*.8,r*.7,r*.7,-r*.5,-r*.2,-r*.6);c.close_path();c.set_source_rgb(*CREAM);c.fill_preserve();c.set_source_rgb(*EDGE);c.set_line_width(4);c.stroke()
    crown(c,0,-r*.35,r*1.7,-.25,.4);c.restore();c.restore()
def grass(c,y,seed,n,hmin,hmax,col,sw,lw=5,x0=-150,x1=W+150):
    r=R0(seed);c.set_source_rgb(*col);c.rectangle(-300,y-4,W+600,900);c.fill()
    for i in range(int(330/lw)*2): # dichter Saum, damit keine harte Kante bleibt
        x=r.uniform(x0,x1);L=r.uniform(.15,.55)*hmin+lw*2;b=r.uniform(-.4,.4)*L+sw*L;w=lw*1.5;c.move_to(x-w,y);c.curve_to(x-w,y-L*.5,x+b*.5,y-L*.85,x+b,y-L);c.curve_to(x+b*.5+w,y-L*.8,x+w,y-L*.5,x+w,y);c.fill()
    for i in range(n):
        x=r.uniform(x0,x1);L=r.uniform(hmin,hmax);b=r.uniform(-.22,.22)*L+sw*L;w=lw*r.uniform(.6,1.3);c.move_to(x-w,y);c.curve_to(x-w,y-L*.5,x+b*.5,y-L*.85,x+b,y-L);c.curve_to(x+b*.5+w,y-L*.8,x+w,y-L*.5,x+w,y);c.fill()
        if i%6==0: c.arc(x+b,y-L,lw*1.5,0,7);c.fill()
def meadow(c,P,t,fl,sx=760,sy=480):
    back(c,P,sx,sy,190,fl);sun(c,sx,sy,120,P);f=mix(((.42,.46,.16),(.30,.34,.12),(.2,.24,.08)),((.42,.46,.16),(.30,.34,.12),(.2,.24,.08)),0)
    for k,(x,h) in enumerate(((-10,560),(120,430),(250,350),(840,330),(960,440),(1090,580))): tree(c,x,1060,h,f[0] if P is P_WIESE else (.44,.17,.10),k+20)
    ground(c,1045,(.34,.38,.13) if P is P_WIESE else (.32,.12,.08))
def wall(c,x,y,w,h,col,line,seed=3):
    c.set_source_rgb(*col);c.rectangle(x,y-h,w,h);c.fill();r=R0(seed);c.set_source_rgb(*line);c.set_line_width(4);bh=52;yy=y-h;j=0
    while yy<y-4:
        xx=x-(j%2)*48
        while xx<x+w:
            bw=96
            a,b=max(x+4,xx+4),min(x+w-4,xx+bw-4)
            if b>a+6 and r.random()<.75: c.rectangle(a,yy+4,b-a,min(bh,y-yy)-8);c.stroke()
            xx+=bw
        yy+=bh;j+=1
def castle(c,x,y,s,col,win,rise=1):
    c.save();c.rectangle(-400,-400,2000,y+400);c.clip();c.translate(x,y+s*1.25*(1-rise));c.scale(s,s);c.set_source_rgb(*col)
    c.rectangle(-.42,-.52,.84,.52);c.fill();c.move_to(-.46,-.51);c.line_to(-.34,-.72);c.line_to(.34,-.72);c.line_to(.46,-.51);c.fill()
    for q,h,w in((-.46,.80,.20),(.46,.80,.20),(.02,1.02,.17)):
        c.rectangle(q-w/2,-h,w,h);c.fill();c.move_to(q-w*.66,-h+.004);c.curve_to(q-w*.45,-h-.10,q-w*.1,-h-.16,q,-h-.34);c.curve_to(q+w*.1,-h-.16,q+w*.45,-h-.10,q+w*.66,-h+.004);c.fill()
    c.set_source_rgb(*win)
    for q in(-.26,-.13,.17,.29):
        for yy in(-.42,-.22): c.rectangle(q-.026,yy,.052,.10);c.fill();c.arc(q,yy,.026,3.14,6.29);c.fill()
    for q,yy in((-.46,-.64),(.46,-.64),(.02,-.86),(-.46,-.4),(.46,-.4)): c.rectangle(q-.02,yy,.04,.08);c.fill();c.arc(q,yy,.02,3.14,6.29);c.fill()
    c.restore()
def snow(c,t,n,seed=1,al=.9,smin=3,smax=9):
    r=R0(seed)
    for k in range(n):
        s=r.uniform(smin,smax);v=60+s*22;x=(r.uniform(0,1200)+28*math.sin(t*.9+k))%1200-60;y=(r.uniform(0,2000)+t*v)%2000-40;c.set_source_rgba(.95,.98,1,al*r.uniform(.5,1));c.arc(x,y,s,0,7);c.fill()
T2=cp('Es könnte')-.2;T_K=cp('Mittags')-.25;T_W=cp('In ihrer')-.25;T_GR=cp('Der Reiter greift')-.2;T_RUN=cp('Er reitet')-.25;T_WALL=cp('Dann eine')-.25;T_STILL=cp('Und es ist')-.25
T_IN=cp('Und nie')-.2;T_YARD=cp('Am Morgen')-.3;T_DOOR=cp('Hinein')-.25;T_END=cp('In der Lausitz')-.2
CUTS=[k[1] for k in SC[:5]]+[T2,T_K,T_W,T_GR,T_RUN,T_WALL,T_IN,T_YARD,T_DOOR,T_END]
TR=bez([(250,1760),(420,1650),(690,1580),(600,1470),(400,1390),(470,1290),(610,1225),(560,1150),(512,1100),(540,1035)],20)
def hall(c,t,fl,P,empty=0):
    """Saal im Schloss"""
    back(c,P,540,700,260,fl);c.set_source_rgba(.10,.05,.06,.35);c.set_line_width(4)
    for x in range(-60,1240,150): c.move_to(x,200);c.line_to(x,1290);c.stroke()
    # Spitzbogenfenster
    for x in(215,865):
        c.save();c.move_to(x-105,860);c.line_to(x-105,540);c.curve_to(x-105,430,x-30,370,x,330);c.curve_to(x+30,370,x+105,430,x+105,540);c.line_to(x+105,860);c.close_path();p=c.copy_path();c.clip();back(c,P_SNOW if empty else P_DUSK,x,560,60,1)
        if empty: snow(c,t,70,5,.9,2,5)
        c.restore();c.append_path(p);c.set_source_rgb(*INK);c.set_line_width(20);c.stroke();c.set_line_width(9);c.move_to(x,330);c.line_to(x,860);c.move_to(x-105,560);c.line_to(x+105,560);c.move_to(x-105,710);c.line_to(x+105,710);c.stroke()
    c.set_source_rgb(.06,.035,.04);c.rectangle(-200,-200,1500,430);c.fill()
    for x in range(-100,1300,200): c.move_to(x,228);c.line_to(x+200,228);c.curve_to(x+170,300,x+30,300,x,228);c.fill()
    c.set_source_rgb(.06,.035,.04);c.rectangle(-200,1290,1500,900);c.fill()
    # Säule mit Kissen
    c.set_source_rgb(*INK);c.rectangle(475,1010,130,330);c.fill();c.rectangle(445,985,190,34);c.fill();c.rectangle(440,1320,200,40);c.fill()
    c.move_to(455,985);c.curve_to(430,940,480,930,540,945);c.curve_to(600,930,650,940,625,985);c.close_path();c.set_source_rgb(.34,.08,.10);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(5);c.stroke()
def frame(t):
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s);c.set_line_cap(C.LINE_CAP_ROUND)
    i=next((k for k,(a,b) in enumerate(SC) if t<b),5);a,b=SC[i];u=(t-a)/(b-a);fl=1+.018*math.sin(t*7.3)+.014*math.sin(t*12.1+1);sw=.05*math.sin(t*1.4)
    def v(x,y): return min(1,max(0,(t-x)/(y-x)))
    DG=(.10,.13,.045);BK=(.035,.045,.02)
    if i==0:
        P=P_WIESE;q=v(0,b);zoom(c,560,1050,1.02+.13*q);meadow(c,P,t,fl);grass(c,1140,1,130,40,110,(.24,.29,.09),sw)
        bow=ease(v(T2+.5,T2+1.7));up=ease(v(.0,1.1)) # taucht hinter dem Tuch auf
        for k in range(6): snake(c,(-60+k*46+t*26),1160+k*17,250,t,BK,1,k,8,lift=.5) if k%2 else snake(c,(1140-k*46-t*26),1165+k*15,250,t,BK,-1,k,8,lift=.5)
        drop=ease(v(T2+1.5,T2+1.8));king(c,370,1255+90*(1-up),760,t,1,bow,drop<.02,.75)
        cloth(c,700,1290,560,t)
        if drop>=.02: crown(c,735,1285,150,.02,.8)
        grass(c,1500,5,60,60,170,DG,sw,8);grass(c,1790,4,46,140,330,BK,sw,12)
    elif i==1 and t<T_K:
        P=P_WIESE;q=v(a,T_K);zoom(c,560,1050,1.0+.10*q);meadow(c,P,t,fl,700,470);grass(c,1130,1,130,40,100,(.24,.29,.09),sw);horse(c,850,1185,330,0,0,col=(.13,.13,.05))
        c.set_source_rgb(.13,.13,.05);c.set_line_width(4);d=ease(v(cp('Er breitet')-.2,cp('Er breitet')+1.0))
        hx,hy=rider(c,300,1400,820,1,((1.45-.5*d,1.75-.95*d),(1.15-.4*d,1.5-.8*d)),.05+.16*d,t,look=.1+.15*d)
        # Tuch fällt aus den Händen ins Gras
        if d<.98:
            y0=hy;y1=1000+380*d;c.move_to(hx-10,y0);c.curve_to(hx+120,y0-20+30*math.sin(t*4),hx+230,y0+30+90*d,hx+330,y0+40+(1330-y0-40)*d);c.curve_to(hx+310,y1-60,hx+260+20*math.sin(t*3),y1,hx+250,y1);c.curve_to(hx+150,y1+30,hx+60,y1-20,hx-10,y1-10+20*math.sin(t*3));c.close_path();c.set_source_rgb(*CREAM);c.fill_preserve();c.set_source_rgb(*EDGE);c.set_line_width(4);c.stroke()
        else: cloth(c,740,1370,470,t)
        grass(c,1530,5,60,60,150,DG,sw,8);grass(c,1800,4,46,140,300,BK,sw,12)
    elif i==1 and t<T_W:
        P=P_WIESE;q=v(T_K,T_W);zoom(c,540,1100,1.0+.12*q);meadow(c,P,t,fl,540,430);grass(c,1110,1,130,40,100,(.24,.29,.09),sw);r=R0(4);cloth(c,540,1235,360,t)
        for k in range(44):
            y=1120+(k/44)**1.3*560;d=1 if k%2 else -1;L=150+(y-1100)*.75;x=540-d*(720-(520+r.uniform(-90,90))*ease(q*1.1+r.uniform(-.15,.1)))
            snake(c,x,y,L,t+r.random()*3,(.05+.05*(1-k/44),.06+.05*(1-k/44),.025),d,k,7+(y-1100)*.022,lift=.35*(k%3==0))
        grass(c,1830,4,40,120,280,BK,sw,12)
    elif i==1:
        P=P_WIESE;q=v(T_W,b);zoom(c,540,1000,1.0+.14*q);meadow(c,P,t,fl,560,560);grass(c,1130,1,130,40,100,(.24,.29,.09),sw);king(c,520,1320,900,t,1,0,True,.85)
        for k in range(16): d=1 if k%2 else -1;snake(c,540-d*(230+60*(k%4)+14*math.sin(t+k)),1290+k*24,300,t*.5,BK,d,k,11,lift=.6*(k%3==0))
        grass(c,1810,4,46,120,290,BK,sw,12)
    elif i==2 and t<T_RUN:
        P=P_WIESE;g=ease(v(T_GR+.25,T_GR+.85));pull=ease(v(T_GR+.95,T_RUN));z=1.0+.10*v(a,T_GR) if t<T_GR else 1.10+.05*v(T_GR,T_RUN);zoom(c,680,1150,z);meadow(c,P,t,fl,420,470);grass(c,1130,1,130,40,100,(.24,.29,.09),sw)
        bow=ease(v(a,a+1.1))*(1-ease(v(a+1.7,a+2.5)));dr=v(a+1.0,a+1.3);gone=t>T_GR+.8
        king(c,330,1290,760,t,1,bow if not gone else 0,dr<.5,.7)
        x,y=690+330*pull,1320-170*pull
        cloth(c,x,y,500*(1-.45*pull),t)
        if dr>=.5: crown(c,x+10,y-5,150,.02+.3*pull,.8)
        if t>=T_GR:
            hx,hy=(1240-440*g,1000+240*g) if pull<=0 else (x+110,y-50);c.set_source_rgb(*INK);c.set_line_width(92);c.move_to(1400,820);c.line_to(hx+70,hy-40);c.stroke();c.set_line_width(120);c.move_to(1400,820);c.line_to(hx+190,hy-120);c.stroke();c.set_line_width(26)
            for k in range(4): c.move_to(hx+60,hy-60+k*18);c.curve_to(hx+10,hy-50+k*20,hx-30,hy-20+k*20,hx-38+k*8,hy+12+k*12);c.stroke()
        grass(c,1560,5,60,60,160,DG,sw,8);grass(c,1800,4,46,140,300,BK,sw,12)
    elif i==2 and t<T_WALL:
        P=P_JAGD;tt=t-T_RUN;zoom(c,540,1000,1.02+.03*math.sin(t*3));back(c,P,760,520,190,fl);sun(c,760,520,125,P);r=R0(3)
        for k in range(12): x=(r.uniform(0,1700)-tt*170)%1700-300;tree(c,x,1070,r.uniform(280,520),(.44,.17,.10),k+20)
        ground(c,1055,(.32,.12,.08))
        for k in range(16): x=(r.uniform(0,1700)-tt*520)%1700-300;c.save();c.translate(x,0);grass_t(c,1120,k,(.24,.085,.06));c.restore()
        c.set_source_rgb(.17,.06,.05);c.rectangle(-300,1110,1800,900);c.fill()
        riding(c,575+25*math.sin(tt*1.2),1330,540,tt*11,t,.03*math.sin(tt*11),look=-.1)
        # die Wiese bewegt sich
        w=ease(v(cp('Hinter ihm')-.5,cp('Hinter ihm')+1.6))
        for k in range(46):
            y=1190+k*11;x=-330+w*(560+90*math.sin(k*2.4)+40*math.sin(t*3+k))+k*2;L=330+k*4;snake(c,x,y+10*math.sin(t*9+k),L,t*1.6,(.05,.02,.025),1,k*1.3,12+k*.16,(1,.72,.25),lift=.5*(k%3==0))
        for k in range(12): x=(r.uniform(0,1700)-tt*1500)%1700-300;c.save();c.translate(x,0);grass_t(c,1790,k+30,(.045,.018,.02),3.0);c.restore()
        c.set_source_rgb(.045,.018,.02);c.rectangle(-300,1760,1800,400);c.fill()
    elif i==2:
        P=P_JAGD;q=v(T_WALL,T_STILL);j=v(cp('Dann eine')+.95,cp('Dann eine')+2.75);zoom(c,560,1000,1.0+.08*v(T_WALL,b));back(c,P,560,560,210,fl);sun(c,560,560,150,P)
        for k,(x,h) in enumerate(((0,520),(130,380),(930,400),(1070,560))): tree(c,x,1090,h,(.44,.17,.10),k+20)
        ground(c,1080,(.28,.10,.07));c.set_source_rgb(.17,.06,.05);c.rectangle(-300,1290,1800,900);c.fill()
        x=-420+1900*(.25*v(T_WALL,cp('Dann eine')+.95)+.75*j);jh=4*j*(1-j)
        if x<1500: riding(c,x,1330-470*jh,430,t*11,t,-.42*math.cos(math.pi*j)*(1 if 0<j<1 else 0),'jump' if .02<j<.98 else None)
        wall(c,500,1340,1300,330,(.12,.045,.04),(.30,.12,.08));c.set_source_rgb(.09,.035,.035);c.rectangle(480,995,1400,30);c.fill()
        w=ease(v(cp('Dann eine')+.6,T_STILL+.4));st=1-ease(v(T_STILL,T_STILL+.5))
        for k in range(40):
            y=1215+k*14;xx=-330+w*(850-abs(20-k)*3-90*((k*.618)%1));snake(c,min(xx,484),y,340,(t if st>0 else 0)*1.4*st+k,(.05,.02,.025),1,k*1.3,12+k*.14,(1,.72,.25),lift=.9*(k%3==0))
    elif i==3 and t<T_IN:
        P=P_GOLD;q=v(a,T_IN);zoom(c,540,1000,1.0+.10*q);back(c,P,540,700,230,fl);sun(c,800,480,95,P);ground(c,1090,(.30,.16,.12));r_=ease(v(a+.2,cp('Die Krone')+2.6));castle(c,540,1120,620,(.17,.085,.09),(1,.86,.42),r_)
        glow(c,540,1080,500,(1,.8,.35),.35*r_);h=360*ease(v(cp('Die Mauern')-.2,cp('Die Mauern')+1.6))
        if h>4:
            wall(c,-200,1330,1500,h,(.085,.045,.05),(.24,.13,.11))
            c.set_source_rgb(.085,.045,.05)
            for x in range(-190,1300,120): c.rectangle(x,1330-h-44,70,46);c.fill()
        c.set_source_rgb(.05,.03,.035);c.rectangle(-300,1326,1800,900);c.fill()
    elif i==3:
        q=v(T_IN,b);zoom(c,560,950,1.0+.10*q);hall(c,t,fl,P_GOLD);crown(c,540,955,165,0,.9);rider(c,240,1560,820,1,((1.0,1.75+.05*math.sin(t*2)),(.1,.3)),.05,t,look=.04)
        c.set_source_rgb(*INK);c.rectangle(850,1090,18,250);c.fill();c.arc(859,1080,13,0,7);c.fill();glow(c,859,1035,260,(1,.8,.4),.6*fl);c.move_to(845,1070);c.curve_to(840,1035,858,1020,859,990+8*math.sin(t*9));c.curve_to(862,1020,878,1035,873,1070);c.close_path();c.set_source_rgb(1,.93,.62);c.fill()
    elif i==4 and t<T_YARD:
        q=v(a,T_YARD);zoom(c,540,1000,1.0+.08*q);back(c,P_SNOW,300,480,120,1);sun(c,300,480,85,P_SNOW);w=ease(q*1.3);ground(c,1090,tuple(.12+(x-.12)*w for x in SNOW));castle(c,600,1125,620,(.08,.10,.18),(1,.83,.45))
        wall(c,-200,1330,1500,300,(.05,.06,.12),(.13,.16,.27));c.set_source_rgb(.05,.06,.12)
        for x in range(-190,1300,120):
            c.rectangle(x,986,70,48);c.fill();c.set_source_rgba(.88,.93,1,w);c.rectangle(x-3,986-16*w,76,17*w);c.fill();c.set_source_rgba(.75,.83,.94,w);c.rectangle(x+70,1030-9*w,50,10*w);c.fill();c.set_source_rgb(.05,.06,.12)
        c.set_source_rgb(*[.05+(x*.55-.05)*w for x in SNOW]);c.rectangle(-300,1326,1800,900);c.fill();snow(c,t,190,2)
    elif i==4:
        if t<T_DOOR: q=v(T_YARD,T_DOOR);zoom(c,540,1060,1.0+.12*q)
        else: q=v(T_DOOR,b);zoom(c,540,1010,2.15+.75*ease(q))
        c.set_source_rgb(.10,.13,.23);c.paint();wall(c,-200,1090,1500,1300,(.13,.17,.29),(.22,.28,.43),5)
        for x in(170,910): c.rectangle(x-55,600,110,190);c.set_source_rgb(.05,.07,.13);c.fill();c.arc(x,600,55,3.14,6.29);c.fill();c.set_source_rgb(.80,.88,.97);c.rectangle(x-72,784,144,16);c.fill()
        g=C.LinearGradient(0,1030,0,1900);g.add_color_stop_rgb(0,.50,.59,.75);g.add_color_stop_rgb(.35,*SNOW);g.add_color_stop_rgb(1,.36,.45,.62);c.set_source(g);c.move_to(-300,1050);c.curve_to(200,1030,800,1045,1400,1036);c.line_to(1400,2200);c.line_to(-300,2200);c.fill()
        # Tür mit Spalt
        def arch(x0,x1,y0,y1): c.move_to(x0,y1);c.line_to(x0,y0);c.curve_to(x0,y0-70,(x0+x1)/2-30,y0-110,(x0+x1)/2,y0-130);c.curve_to((x0+x1)/2+30,y0-110,x1,y0-70,x1,y0);c.line_to(x1,y1);c.close_path()
        arch(425,655,790,1046);c.set_source_rgb(.30,.37,.53);c.fill();arch(450,630,800,1046);c.set_source_rgb(.008,.01,.02);c.fill()
        c.save();arch(450,630,800,1046);c.clip();c.set_source_rgb(.085,.07,.09);c.move_to(630,600);c.line_to(566,640);c.line_to(566,1066);c.line_to(630,1046);c.fill();c.set_source_rgb(.17,.15,.19);c.set_line_width(4)
        for x in(582,598,614): c.move_to(x,640);c.line_to(x,1060);c.stroke()
        c.restore();c.set_source_rgb(.88,.94,1);c.rectangle(418,1040,60,10);c.fill()
        if t>T_DOOR:
            e=ease(v(cp('Aber nicht')+.45,cp('Aber nicht')+1.1))
            if e>0:
                if math.sin(t*2.2)<.97:
                    for x in(493,519): glow(c,x,915,16,(1,.8,.3),.7*e);c.save();c.translate(x,915);c.scale(4.6,3.4);c.arc(0,0,1,0,7);c.restore();c.set_source_rgba(1,.86,.40,e);c.fill()
                c.push_group();crown(c,506,889,40,0,.5);c.pop_group_to_source();c.paint_with_alpha(e*.9)
        # Spur
        n=len(TR);f=ease(v(cp('Und eine')-.1,cp('Und eine')+2.5)) if t<T_DOOR else 1;m=int(n*f)
        if m>4:
            Q=TR[:m];wd=np.interp(Q[:,1],[1035,1300,1760],[7,17,40]);ribbon(c,Q+np.array([0,1])*wd[:,None]*.35,wd*1.25);c.set_source_rgba(.92,.96,1,.9);c.fill();ribbon(c,Q,wd);c.set_source_rgb(.23,.30,.47);c.fill();ribbon(c,Q-np.array([0,1])*wd[:,None]*.3,wd*.55);c.set_source_rgb(.15,.20,.35);c.fill()
        # Mauer vorn
        c.save();c.set_source_rgb(.035,.045,.09);c.rectangle(-300,1745,1800,500);c.fill()
        for x in range(-190,1300,190): c.rectangle(x,1690,115,60);c.fill();c.set_source_rgb(.86,.92,1);c.rectangle(x-4,1676,123,18);c.fill();c.set_source_rgb(.035,.045,.09)
        c.restore();c.identity_matrix();snow(c,t,60,2,.7)
    elif t<T_END:
        q=v(a,T_END);zoom(c,540,1000,1.04+.10*q);hall(c,t,fl,P_SNOW,1)
        glow(c,540,1330,420,(.8,.9,1),.35);c.save();c.translate(815,1306);c.rotate(.10) # der Hut liegt am Boden
        c.set_source_rgb(.015,.015,.025);c.scale(900,900);c.move_to(-.17,-.005);c.curve_to(-.12,-.05,-.08,-.045,-.07,-.05);c.curve_to(-.075,-.13,-.05,-.155,0,-.145);c.curve_to(.05,-.15,.07,-.12,.065,-.05);c.curve_to(.1,-.05,.13,-.055,.17,-.075);c.curve_to(.14,-.0,.05,.01,0,.01);c.curve_to(-.06,.01,-.12,.01,-.17,-.005);c.close_path();c.fill_preserve();c.set_source_rgba(.7,.8,1,.5);c.set_line_width(.004);c.stroke();c.move_to(-.05,-.07);c.curve_to(-.14,-.16,-.22,-.20,-.30,-.17);c.curve_to(-.22,-.13,-.14,-.08,-.05,-.05);c.set_source_rgb(.015,.015,.025);c.fill();c.restore()
        # Schleifspur aus Schnee
        q2=bez([(1150,1560),(880,1530),(700,1620),(520,1610),(380,1540),(250,1590),(-80,1550)]);ribbon(c,q2,np.full(len(q2),13));c.set_source_rgba(.80,.88,1,.75);c.fill()
    else:
        q=v(T_END,DUR);zoom(c,540,1000,1.0+.14*q);back(c,P_SNOW,560,700,200,fl);sun(c,560,700,150,P_SNOW)
        for k,(x,h) in enumerate(((0,600),(130,450),(255,340),(850,350),(970,470),(1090,620))): tree(c,x,1085,h,(.16,.21,.34),k+20)
        ground(c,1075,(.52,.61,.77));king(c,520,1330,820,t,1,0,True,.6)
        g=C.LinearGradient(0,1300,0,1900);g.add_color_stop_rgb(0,.42,.51,.69);g.add_color_stop_rgb(1,.10,.14,.26);c.set_source(g);c.move_to(-300,1345);c.curve_to(200,1290,700,1350,1400,1310);c.line_to(1400,2200);c.line_to(-300,2200);c.fill()
        r=R0(9);c.set_source_rgb(.05,.07,.14)
        for k in range(38): x=r.uniform(-80,1160);L=r.uniform(120,300);b_=r.uniform(-.2,.2)*L+sw*L;c.set_line_width(r.uniform(5,10));c.move_to(x,1960);c.curve_to(x,1960-L*.6,x+b_*.4,1900-L,x+b_,1860-L);c.stroke()
        snow(c,t,150,7,.85)
    c.identity_matrix();c.set_source_surface(OV,0,0);c.paint()
    if t<SC[0][1]: text(c,'Verbotene Sagen',300,104,'Grenze Gotisch');text(c,'Nr. 3  ·  Der Schlangenkönig',370,50)
    if t>T_END+.6: text(c,'Der Schlangenkönig',340,104,'Grenze Gotisch',ease((t-T_END-.6)/.6))
    for x,y,s_ in chunks:
        if x<=t<y: text(c,s_,1420,82 if len(s_)<24 else 74,sw=13)
    for q in CUTS:
        d=abs(t-q)
        if d<.12: c.set_source_rgba(.02,.03,.03,.8*(1-d/.12));c.paint()
    s.flush();return s
def grass_t(c,y,seed,col,k=1.0):
    r=R0(seed);c.set_source_rgb(*col)
    for i in range(9): x=r.uniform(-60,60)*k;L=r.uniform(40,90)*k;b=-.45*L;w=5*k;c.move_to(x-w,y);c.curve_to(x-w,y-L*.5,x+b*.5,y-L*.85,x+b,y-L);c.curve_to(x+b*.5+w,y-L*.8,x+w,y-L*.5,x+w,y);c.fill()
exec(src[src.index('def rgb'):])
