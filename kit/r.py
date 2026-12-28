import cairocffi as C,numpy as np,json,math,random,subprocess,sys,os
W,H=1080,1920;FPS=30;T=json.load(open('t.json'));CAP=T['caps'];SC=T['scenes'];DUR=T['dur']
def cap(s): return next(c for c in CAP if c[2].startswith(s))
STILL=cap('Dann wird')[0];BELL=cap('Vom Dorf')[1];ONE=cap('Da schl')[1];EVE=cap('Am Abend')[0]-.2;LAST=cap('In der Lausitz')[0]-.2;RAISE=cap('Die Frau hebt')[0]
INK=(.055,.035,.03)
def ease(x): x=min(1,max(0,x));return x*x*(3-2*x)
def flax(seed,w,h,n,hmin,hmax,lw):
    r=random.Random(seed);s=C.ImageSurface(C.FORMAT_A8,w,h);c=C.Context(s);c.set_line_cap(C.LINE_CAP_ROUND)
    for i in range(n):
        x=r.uniform(0,w);L=r.uniform(hmin,hmax);b=r.uniform(-.12,.12)*L;tx,ty=x+b,h-L
        c.set_line_width(lw*r.uniform(.7,1.2));c.move_to(x,h);c.curve_to(x,h-L*.5,x+b*.4,h-L*.8,tx,ty);c.stroke()
        for k in range(5):
            f=r.uniform(.3,.88);px=x+b*f*f;py=h-L*f;d=r.choice((-1,1));l=lw*r.uniform(5,9)
            c.move_to(px,py);c.curve_to(px+d*l*.4,py-l*.2,px+d*l*.7,py-l*.8,px+d*l*.8,py-l*1.2);c.curve_to(px+d*l*.4,py-l*.8,px+d*l*.1,py-l*.5,px,py);c.fill()
        q=lw*r.uniform(1.7,2.5)
        if r.random()<.55:
            for a in range(5):
                an=a*1.2566+b;c.save();c.translate(tx+math.cos(an)*q,ty+math.sin(an)*q*.7);c.arc(0,0,q*.85,0,7);c.restore();c.fill()
        else: c.arc(tx,ty,q*1.1,0,7);c.fill()
    g=C.LinearGradient(0,h-hmin*.75,0,h);g.add_color_stop_rgba(0,0,0,0,0);g.add_color_stop_rgba(.5,0,0,0,1);c.set_source(g);c.paint()
    return s
FAR=flax(1,1500,260,900,70,150,2.2);MID=flax(2,1600,520,420,190,360,4.2);NEAR=flax(3,1700,900,170,420,760,8)
rs=np.random.RandomState(4)
def over():
    s=C.ImageSurface(C.FORMAT_ARGB32,W,H);n=rs.normal(0,1,(H//2,W//2))
    import cv2
    n=cv2.resize(n.astype(np.float32),(W,H));f=cv2.resize(rs.normal(0,1,(60,34)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)
    yy,xx=np.mgrid[0:H,0:W];d=np.hypot((xx-W/2)/(W*.75),(yy-H*.45)/(H*.62))
    a=np.clip(.05+n*.035+f*.035+np.clip(d-.55,0,1)**1.4*1.1,0,.85)
    arr=np.zeros((H,W,4),np.uint8);arr[...,3]=(a*255).astype(np.uint8)
    return C.ImageSurface.create_for_data(bytearray(arr.tobytes()),C.FORMAT_ARGB32,W,H,W*4)
OV=over()
PAL={'noon':((.99,.90,.62),(.93,.62,.22),(.50,.22,.07)),'cold':((.98,.92,.76),(.80,.62,.38),(.34,.20,.12)),'dusk':((.93,.50,.24),(.30,.25,.36),(.05,.07,.15))}
def mix(a,b,t): return tuple(tuple(x+(y-x)*t for x,y in zip(p,q)) for p,q in zip(a,b))
def back(c,p,sx,sy,r,fl):
    g=C.RadialGradient(sx,sy,r*.3,sx,sy,1500)
    for o,k in((0,p[0]),(.32,p[1]),(1,p[2])): g.add_color_stop_rgb(o,*[v*fl for v in k])
    c.set_source(g);c.paint()
def sun(c,sx,sy,r,p):
    c.set_source_rgba(*[min(1,v*1.06) for v in p[0]],.95);c.arc(sx,sy,r,0,7);c.fill()
def layer(c,s,y,col,sway,dx,al=1):
    w,h=s.get_width(),s.get_height();c.save();c.translate(W/2+dx,y);c.transform(C.Matrix(1,0,-sway,1,0,0));c.set_source_rgba(*col,al);c.mask_surface(s,-w/2,-h);c.restore()
def ground(c,y,col):
    c.set_source_rgb(*col);c.move_to(-200,H+200);c.line_to(-200,y);c.curve_to(300,y-14,700,y+12,W+200,y-4);c.line_to(W+200,H+200);c.fill()
def sickle(c,s,col=INK):
    c.save();c.scale(s,s);c.set_source_rgb(*col)
    c.set_line_width(.035);c.set_line_cap(C.LINE_CAP_ROUND);c.move_to(0,.1);c.line_to(0,-.03);c.stroke()
    c.move_to(-.012,-.03);c.curve_to(-.16,-.14,-.14,-.42,.12,-.44);c.curve_to(.22,-.44,.29,-.37,.31,-.28);c.curve_to(.25,-.37,.17,-.39,.11,-.375);c.curve_to(-.06,-.35,-.09,-.16,.018,-.03);c.close_path();c.fill();c.restore()
def lady(c,x,y,h,arm=.25,fl=1,hollow=True):
    g=C.RadialGradient(x,y-h*.6,h*.05,x,y-h*.6,h*.75);g.add_color_stop_rgba(0,1,.97,.86,.75*fl);g.add_color_stop_rgba(1,1,.93,.75,0);c.set_source(g);c.arc(x,y-h*.6,h*.75,0,7);c.fill()
    c.save();c.translate(x,y);c.scale(h,h)
    # dunkler Papierrand, damit das Licht sich abhebt
    def body():
        c.move_to(-.20,.02);c.curve_to(-.17,-.2,-.10,-.42,-.052,-.565);c.curve_to(-.06,-.63,-.085,-.70,-.09,-.755)
        c.curve_to(-.08,-.785,-.04,-.795,-.028,-.81);c.line_to(-.028,-.84);c.line_to(.028,-.84);c.line_to(.028,-.81)
        c.curve_to(.04,-.795,.08,-.785,.09,-.755);c.curve_to(.085,-.70,.06,-.63,.052,-.565);c.curve_to(.10,-.42,.18,-.2,.22,.02);c.close_path()
    def haube():
        c.move_to(0,-1.0);c.curve_to(.05,-1.0,.08,-.985,.115,-.955);c.curve_to(.15,-.93,.175,-.885,.19,-.835)
        c.curve_to(.15,-.85,.10,-.855,.066,-.835);c.curve_to(.05,-.80,.02,-.785,0,-.785);c.curve_to(-.02,-.785,-.05,-.80,-.066,-.835)
        c.curve_to(-.10,-.855,-.15,-.85,-.19,-.835);c.curve_to(-.175,-.885,-.15,-.93,-.115,-.955);c.curve_to(-.08,-.985,-.05,-1.0,0,-1.0);c.close_path()
    def armp(col,lw):
        c.set_source_rgb(*col);c.set_line_width(lw);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND)
        ex,ey=-.07-math.sin(arm)*.17,-.74+math.cos(arm)*.17;a2=arm*1.25;hx,hy=ex-math.sin(a2)*.17,ey+math.cos(a2)*.17
        c.move_to(-.055,-.74);c.line_to(ex,ey);c.line_to(hx,hy);c.stroke();return hx,hy,a2
    body();c.set_source_rgb(.25,.13,.07);c.set_line_width(.012);c.stroke();haube();c.stroke();armp((.25,.13,.07),.056)
    body();c.set_source_rgb(1,.975,.89);c.fill();hx,hy,a2=armp((1,.975,.89),.042)
    c.set_source_rgba(.45,.28,.16,.5);c.set_line_width(.005)
    for k in(-.09,-.045,0,.05,.1): c.move_to(k*.5,-.6);c.curve_to(k*.6,-.4,k*.9,-.2,k*1.35,-.01);c.stroke()
    c.move_to(-.053,-.565);c.curve_to(-.02,-.55,.02,-.55,.053,-.565);c.stroke()
    haube();c.set_source_rgb(.25,.13,.07);c.set_line_width(.008);c.stroke_preserve();c.set_source_rgb(1,.975,.89);c.fill()
    c.set_source_rgba(.45,.28,.16,.5);c.set_line_width(.004)
    for q in(-1,1):
        for e in(.17,.13,.09): c.move_to(q*.045,-.93);c.curve_to(q*e*.6,-.93,q*e*.9,-.90,q*e,-.853);c.stroke()
    if hollow:
        c.save();c.translate(0,-.875);c.scale(.040,.062);g=C.RadialGradient(0,0,.2,0,0,1);g.add_color_stop_rgba(0,.08,.04,.03,1);g.add_color_stop_rgba(.75,.08,.04,.03,.95);g.add_color_stop_rgba(1,.08,.04,.03,0);c.set_source(g);c.arc(0,0,1,0,7);c.fill();c.restore()
    c.translate(hx,hy);c.rotate(-.55+a2*.3);sickle(c,.62);c.restore()
def hanna(c,x,y,h,lean=0,d=1,arms=((.3,.5),(.1,.3)),look=0,col=INK):
    c.save();c.translate(x,y);c.scale(h*d,h);c.set_source_rgb(*col);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND)
    c.move_to(-.21,.02);c.curve_to(-.17,-.2,-.09,-.42,-.066,-.56);c.line_to(.062,-.56);c.curve_to(.09,-.42,.15,-.2,.17,.02);c.close_path();c.fill()
    c.translate(0,-.55);c.rotate(lean)
    c.move_to(-.068,.03);c.curve_to(-.085,-.1,-.09,-.2,-.06,-.27);c.curve_to(-.03,-.3,.03,-.3,.055,-.265);c.curve_to(.09,-.2,.075,-.1,.066,.03);c.close_path();c.fill()
    c.set_line_width(.05);c.move_to(0,-.27);c.line_to(.008,-.33);c.stroke()
    c.save();c.translate(.01,-.375);c.rotate(look)
    c.move_to(.045,-.045);c.curve_to(.05,-.02,.055,-.01,.078,.008);c.curve_to(.07,.018,.06,.016,.062,.03);c.curve_to(.062,.05,.03,.062,.005,.06);c.line_to(-.03,.05);c.line_to(-.04,-.05);c.close_path();c.fill()
    c.move_to(.05,-.045);c.curve_to(.03,-.09,-.04,-.09,-.07,-.04);c.curve_to(-.085,-.0,-.085,.04,-.12,.085);c.curve_to(-.075,.09,-.03,.085,.012,.062);c.curve_to(.02,.03,.025,-.01,.05,-.045);c.close_path();c.fill();c.restore()
    c.set_line_width(.042)
    for a,b in arms:
        ex,ey=.02+math.sin(a)*.16,-.235+math.cos(a)*.16;c.move_to(.01,-.235);c.line_to(ex,ey);c.line_to(ex+math.sin(b)*.15,ey+math.cos(b)*.15);c.stroke()
    c.restore()
def village(c,y,col):
    c.set_source_rgb(*col)
    for x,w,h in((120,90,46),(190,70,60),(330,100,42),(410,60,54)): c.move_to(x,y);c.line_to(x,y-h*.55);c.line_to(x+w/2,y-h);c.line_to(x+w,y-h*.55);c.line_to(x+w,y);c.fill()
    c.rectangle(268,y-120,38,120);c.fill();c.move_to(260,y-118);c.line_to(287,y-205);c.line_to(314,y-118);c.fill()
def tree(c,x,y,s,col):
    r=random.Random(9);c.set_source_rgb(*col);c.set_line_width(s*.07);c.move_to(x,y);c.curve_to(x-8,y-s*.3,x+8,y-s*.4,x,y-s*.6);c.stroke()
    for i in range(46):
        a=r.uniform(0,6.28);q=r.random()**.5;c.arc(x+math.cos(a)*q*s*.42,y-s*.78+math.sin(a)*q*s*.32,s*r.uniform(.07,.13),0,7);c.fill()
def field(c,p,sway,z=0,near=True,hy=1080):
    a=tuple(v*.55 for v in p[2]);ground(c,hy,a)
def topdown():
    s=C.ImageSurface(C.FORMAT_ARGB32,1500,2400);c=C.Context(s);r=random.Random(5)
    c.set_source_rgb(.10,.13,.24);c.paint();cx,cy,R=750,1010,300
    g=C.RadialGradient(cx,cy,40,cx,cy,R);g.add_color_stop_rgb(0,.93,.70,.42);g.add_color_stop_rgb(1,.62,.36,.22);c.set_source(g);c.arc(cx,cy,R,0,7);c.fill();c.set_line_cap(C.LINE_CAP_ROUND)
    for i in range(700):
        a=r.uniform(0,6.28);q=r.random()**.5*R*.97;c.set_source_rgba(.25,.12,.08,.35);c.set_line_width(2.5);px,py=cx+math.cos(a)*q,cy+math.sin(a)*q;c.move_to(px,py);c.line_to(px+r.uniform(-9,9),py+r.uniform(-9,9));c.stroke()
    pts=sorted([(r.uniform(-20,1520),r.uniform(-20,2440)) for _ in range(9500)],key=lambda t:t[1])
    for x,y in pts:
        d=math.hypot(x-cx,y-cy)
        if d<R+6: continue
        k=max(0,1-(d-R)/260);L=r.uniform(26,58);b=r.uniform(-12,12);v=r.uniform(.6,1.1)
        c.set_source_rgb((.07+.30*k)*v,(.09+.13*k)*v,(.19+.02*k)*v);c.set_line_width(3.4)
        if d<R+75:
            ux,uy=(x-cx)/d,(y-cy)/d;c.move_to(x,y);c.line_to(x+ux*L*.8,y+uy*L*.8);c.stroke();continue
        c.move_to(x,y);c.curve_to(x,y-L*.5,x+b,y-L*.7,x+b,y-L);c.stroke()
        if r.random()<.45: c.set_source_rgb((.26+.4*k)*v,(.33+.12*k)*v,(.62-.15*k)*v);c.arc(x+b,y-L,r.uniform(4,7),0,7);c.fill()
    c.translate(cx-40,cy+95);c.rotate(.5);sickle(c,440);return s
TOP=None
chunks=[]
for a,b,s in CAP:
    import re
    out=[]
    for part in re.findall(r'[^.?]+[.?]',s):
        ws=part.split();m=math.ceil(len(part.strip())/25);best=ws
        if m>1:
            import itertools
            cand=[[' '.join(ws[i:j]) for i,j in zip((0,)+k,k+(len(ws),))] for k in itertools.combinations(range(1,len(ws)),m-1)]
            out+=min(cand,key=lambda q:max(map(len,q))-.1*sum(x[-1]==',' for x in q)*30)
        else: out.append(' '.join(ws))
    n=sum(map(len,out));t=a
    for o in out: d=(b-a)*len(o)/n;chunks.append([t,t+d,o]);t+=d
for i in range(len(chunks)-1):
    if chunks[i+1][0]-chunks[i][1]<.6: chunks[i][1]=chunks[i+1][0]
    else: chunks[i][1]+=.35
chunks[-1][1]=DUR
def text(c,s,y,size,face='Grenze',al=1,col=(1,.95,.82),sw=11):
    c.select_font_face(face,C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(size);w=c.text_extents(s)
    c.move_to(500-w[2]/2-w[0]+20,y);c.text_path(s);c.set_source_rgba(.04,.025,.02,.9*al);c.set_line_width(sw);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke_preserve();c.set_source_rgba(*col,al);c.fill()
def frame(t):
    global TOP
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s);c.set_line_cap(C.LINE_CAP_ROUND)
    i=next((k for k,(a,b) in enumerate(SC) if t<b),4);a,b=SC[i];u=(t-a)/(b-a)
    fl=1+.018*math.sin(t*7.3)+.014*math.sin(t*12.1+1);sw=.035*math.sin(t*1.5)+.012*math.sin(t*3.7)
    if STILL<=t<SC[1][1]: sw*=max(0,1-(t-STILL)*2.5)
    if i in(2,3): sw*=.18
    P=PAL['noon']
    if i==0:
        z=1+.16*ease(u) if t<cap('Denn')[0] else 2.3+.25*(t-cap('Denn')[0])/2.4
        c.translate(W/2,960);c.scale(z,z);c.translate(-W/2,-960)
        back(c,P,540,560,210,fl);sun(c,540,560,200,P);ground(c,1010,(.42,.2,.08));lady(c,540,1035,150,.12,.9)
        layer(c,FAR,1130,(.34,.15,.06),sw*.5,0);ground(c,1105,(.24,.1,.045));layer(c,MID,1420,(.15,.065,.035),sw,-30*u);layer(c,NEAR,1990,INK,sw*1.2,-60*u)
    elif i==1:
        q=ease((t-STILL+.3)/1.2) if t<SC[1][1] else 1;P=mix(PAL['noon'],PAL['cold'],q);z=1.02+.13*u
        c.translate(W/2,1000);c.scale(z,z);c.translate(-W/2,-1000)
        back(c,P,700,480,170,fl);sun(c,700,480,150,P);village(c,1020,(.5,.27,.12));ground(c,1015,(.42,.2,.08))
        tree(c,930,1060,330,(.30,.13,.06))
        for k,xx in enumerate((850,900,985)): hanna(c,xx,1072,92,-.1,(-1,1,-1)[k],((.5,1.2),),0,(.30,.13,.06))
        layer(c,FAR,1150,(.32,.14,.06),sw*.5,20);ground(c,1125,(.24,.1,.045))
        up=ease((t-BELL)/.7);w=math.sin(t*2.6)*(1-up);hanna(c,400,1500,640,.75*(1-up)+.12*w*(1-up)-.03*up,1,((.35*(1-up)+.12+.2*w,.1+.25*(1-up)+.3*w),(-.1+.25*(1-up)-.2*w,.15)),-.28*up)
        layer(c,MID,1450,(.13,.055,.03),sw,-20*u);layer(c,NEAR,2010,INK,sw*1.2,-70*u)
    elif i==2:
        P=PAL['cold'];back(c,P,540,520,260,fl);sun(c,540,520,240,P);ground(c,1020,(.36,.2,.12))
        t0=cap('Und mit')[0];n=6;x=(t-t0)/(b-t0)*n;st=0 if x<0 else min(n,math.floor(x)+ease((x%1)*3.2));k=st/n
        hh=210*(1.0+.25*u)*(5.4**k);yy=1040+430*k
        if k<.45: lady(c,540,yy,hh,.12+.1*k,1)
        layer(c,FAR,1140,(.29,.15,.08),sw,0);ground(c,1115,(.21,.1,.055))
        if k>=.45: lady(c,540+8*math.sin(x*3.14),yy,hh,.12+.1*k,1);ground(c,1330,(.11,.05,.032))
        layer(c,MID,1450,(.12,.055,.035),sw,0);layer(c,NEAR,2010,INK,sw,0)
    elif i==3:
        P=mix(PAL['cold'],((.98,.80,.55),(.70,.32,.14),(.20,.07,.05)),ease(u*1.1));z=1+.10*u;c.translate(480,1000);c.scale(z,z);c.translate(-480,-1000)
        back(c,P,640,600,260,fl);ground(c,1080,(.33,.16,.09));layer(c,FAR,1190,(.27,.13,.07),sw,0);ground(c,1165,(.19,.09,.05))
        r=ease((t-RAISE)/1.5);lady(c,730,1560,1280,.18+1.6*r,1)
        tr=math.sin(t*17)*.012*u;ta=math.sin(t*4)*.25*(1-r);ground(c,1400,(.10,.045,.028));hanna(c,250,1540,660,-.07-.12*r+tr,1,((1.5+ta+.5*r,2.0+ta+.4*r),(1.1-ta,1.7-ta)),-.42)
        t1=cap('Hanna erz')[0]
        if t>t1 and t<RAISE+.6:
            rr=random.Random(3)
            for k in range(26):
                tt=(t-t1-k*.34)
                if 0<tt<4.2:
                    fx=305+tt*62+20*math.sin(tt*2+k);fy=1010-tt*88+rr.uniform(-30,30);al=min(1,tt*3)*min(1,(4.2-tt))
                    c.set_source_rgba(.16,.18,.42,al)
                    for m in range(5): an=m*1.2566+tt+k;c.arc(fx+math.cos(an)*8,fy+math.sin(an)*8,7,0,7);c.fill()
                else: rr.uniform(0,1)
        layer(c,MID,1490,(.11,.05,.03),sw,0);layer(c,NEAR,2030,INK,sw,-20*u)
    elif t<EVE:
        back(c,P,600,520,210,fl);sun(c,600,520,190,P);village(c,1020,(.5,.27,.12));ground(c,1015,(.42,.2,.08));layer(c,FAR,1150,(.32,.14,.06),sw,0);ground(c,1125,(.24,.1,.045))
        hanna(c,300,1510,560,-.02,1,((.15,.25),(-.05,.1)),0);layer(c,MID,1450,(.13,.055,.03),sw,0);layer(c,NEAR,2010,INK,sw*1.2,0)
    elif t<LAST:
        TOP=TOP or topdown();v=(t-EVE)/(LAST-EVE);z=.86+.34*ease(v);c.save();c.translate(540,850);c.rotate(-.12+.1*v);c.scale(z,z);c.set_source_surface(TOP,-750,-1010);c.paint();c.restore()
    else:
        P=PAL['dusk'];v=(t-LAST)/(DUR-LAST);z=1+.16*v;c.translate(W/2,960);c.scale(z,z);c.translate(-W/2,-960)
        back(c,P,540,960,240,fl);ground(c,1010,(.13,.11,.17));lady(c,540,1035,150+30*v,.12,1)
        layer(c,FAR,1130,(.10,.085,.14),sw*.5,0);ground(c,1105,(.07,.06,.105));layer(c,MID,1420,(.045,.04,.07),sw,-20*v);layer(c,NEAR,1990,(.02,.02,.035),sw*1.2,-40*v)
    c.identity_matrix();c.set_source_surface(OV,0,0);c.paint()
    if t<cap('Denn')[0]+9 and i==0: text(c,'Verbotene Sagen',330,104,'Grenze Gotisch');text(c,'Nr. 1  ·  Die Mittagsfrau',400,50)
    if t>LAST+.6: al=ease((t-LAST-.6)/.6);text(c,'Die Mittagsfrau',340,112,'Grenze Gotisch',al)
    for x,y,s_ in chunks:
        if x<=t<y: text(c,s_,1420,82 if len(s_)<24 else 74,sw=13)
    # Schnitte weich
    for q in[k[1] for k in SC[:4]]+[EVE,LAST]:
        d=abs(t-q)
        if d<.12: c.set_source_rgba(.04,.02,.02,.8*(1-d/.12));c.paint()
    s.flush();return s
def rgb(s):
    A=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4);return A[...,2::-1]
if __name__=='__main__':
    if sys.argv[1]=='s':
        import cv2
        ts=list(map(float,sys.argv[2:]));im=[cv2.resize(rgb(frame(t))[...,::-1],(432,768),interpolation=cv2.INTER_AREA) for t in ts]
        while len(im)%5: im.append(im[0]*0)
        cv2.imwrite('s.jpg',np.vstack([np.hstack(im[k:k+5]) for k in range(0,len(im),5)]))
    else:
        k,n=int(sys.argv[2]),int(sys.argv[3]);N=int(DUR*FPS);a,b=N*k//n,N*(k+1)//n
        p=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 19 -preset veryfast -pix_fmt yuv420p p{k}.tmp.mp4',shell=True,stdin=subprocess.PIPE)
        for f in range(a,b): p.stdin.write(np.ascontiguousarray(rgb(frame(f/FPS))).tobytes())
        p.stdin.close();assert p.wait()==0;os.rename(f'p{k}.tmp.mp4',f'p{k}.mp4')
