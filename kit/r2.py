import re
src=open('r.py').read()
# gemeinsame Bausteine aus Folge 1 holen (ohne deren Szenen)
g=src[:src.index('STILL=')]+src[src.index('INK='):src.index('def flax')]+src[src.index('rs=np'):src.index('def layer')]+src[src.index('def ground'):src.index('def sickle')]+src[src.index('chunks=[]'):src.index('def frame')]
exec(g)
R0=random.Random
P_AMB=((.99,.88,.60),(.90,.56,.22),(.42,.19,.08))
P_NIGHT=((.78,.90,.78),(.22,.42,.40),(.03,.09,.12))
P_DEEP=((.62,.86,.72),(.12,.36,.36),(.02,.08,.11))
P_ROOM=((1,.86,.52),(.62,.44,.20),(.10,.14,.12))
P_DUSK=((.95,.55,.30),(.28,.30,.36),(.03,.07,.12))
CREAM=(1,.975,.89);EDGE=(.16,.12,.08)
def glow(c,x,y,r,col,a):
    g=C.RadialGradient(x,y,0,x,y,r);g.add_color_stop_rgba(0,*col,a);g.add_color_stop_rgba(.4,*col,a*.4);g.add_color_stop_rgba(1,*col,0);c.set_source(g);c.arc(x,y,r,0,7);c.fill()
def zoom(c,cx,cy,z): c.translate(cx,cy);c.scale(z,z);c.translate(-cx,-cy)
# ---------- Figuren
def man(c,x,y,h,arm=.15,arm2=.15,t=0,halo=.7,d=1,dy=0,drip=True):
    glow(c,x,y-h*.55,h*.8,(1,.97,.82),halo)
    c.save();c.translate(x,y);c.scale(h*d,h);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND)
    # Stiefel
    c.set_source_rgb(*EDGE)
    for q in(-1,1):
        c.move_to(q*.03,-.14);c.line_to(q*.10,-.14);c.line_to(q*.105,-.03);c.curve_to(q*.12+.05,-.03,q*.12+.05,0,q*.10+.03,0);c.line_to(q*.03,0);c.close_path();c.fill()
    def coat():
        c.move_to(-.055,-.83);c.curve_to(-.12,-.82,-.155,-.79,-.16,-.74);c.curve_to(-.15,-.55,-.17,-.3,-.20,-.10)
        n=9
        for k in range(n):
            x0=-.20+.40*k/n;x1=-.20+.40*(k+1)/n;c.curve_to(x0+.01,-.075-.012*(k%2),x1-.01,-.075-.012*(k%2),x1,-.10)
        c.curve_to(.17,-.3,.15,-.55,.16,-.74);c.curve_to(.155,-.79,.12,-.82,.055,-.83);c.close_path()
    def armline(q,a):
        ex,ey=q*(.145+math.sin(a)*.18),-.74+math.cos(a)*.18;a2=a*1.2;hx,hy=ex+q*math.sin(a2)*.17,ey+math.cos(a2)*.17
        c.move_to(q*.13,-.75);c.line_to(ex,ey);c.line_to(hx,hy);return hx,hy
    coat();c.set_source_rgb(*EDGE);c.set_line_width(.012);c.stroke()
    for q,a in((-1,arm2),(1,arm)):
        armline(q,a);c.set_source_rgb(*EDGE);c.set_line_width(.078);c.stroke()
    coat();c.set_source_rgb(*CREAM);c.fill_preserve()
    g=C.LinearGradient(0,-.42,0,-.08);g.add_color_stop_rgba(0,.10,.45,.45,0);g.add_color_stop_rgba(.55,.10,.45,.45,.30);g.add_color_stop_rgba(1,.03,.28,.33,.85);c.set_source(g);c.fill()
    for q,a in((-1,arm2),(1,arm)):
        hx,hy=armline(q,a);c.set_source_rgb(*CREAM);c.set_line_width(.064);c.stroke()
        c.set_source_rgba(.35,.25,.15,.6);c.set_line_width(.004);c.move_to(q*.115,-.66);c.line_to(q*.105,-.45);c.stroke()
    # Naht, Knöpfe
    c.set_source_rgba(.35,.25,.15,.65);c.set_line_width(.005);c.move_to(0,-.70);c.line_to(0,-.10);c.stroke()
    for k in range(5): c.arc(.022,-.66+.085*k,.0085,0,7);c.fill()
    for k in(-.12,-.07,.07,.12): c.move_to(k*.8,-.42);c.line_to(k*1.25,-.11);c.stroke()
    # Bart aus Wasserpflanzen
    for k in range(9):
        q=(k-4)/4;w=.012*math.sin(t*2+k);L=.17-.07*abs(q)
        c.set_source_rgb(*EDGE);c.set_line_width(.024);c.move_to(q*.05,-.85);c.curve_to(q*.07,-.80,q*.055+w,-.76,q*.06+w,-.85+L);c.stroke()
        c.set_source_rgb(.55,.72,.55);c.set_line_width(.014);c.move_to(q*.05,-.85);c.curve_to(q*.07,-.80,q*.055+w,-.76,q*.06+w,-.85+L);c.stroke()
    # Kopf
    c.save();c.translate(0,-.885);c.scale(.066,.075);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(*CREAM);c.fill_preserve();c.set_source_rgb(*EDGE);c.set_line_width(.007);c.stroke()
    c.save();c.translate(0,-.88);c.scale(.050,.058);g=C.RadialGradient(0,0,.3,0,0,1);g.add_color_stop_rgba(0,.02,.07,.07,1);g.add_color_stop_rgba(.8,.02,.07,.07,.95);g.add_color_stop_rgba(1,.02,.07,.07,0);c.set_source(g);c.arc(0,0,1,0,7);c.fill();c.restore()
    if math.sin(t*1.1)<.985:
        for q in(-1,1): c.arc(q*.019,-.885,.0065,0,7);c.set_source_rgb(.72,1,.80);c.fill()
    # Hut
    def hut():
        c.move_to(-.20,-.925);c.curve_to(-.12,-.955,-.09,-.95,-.085,-.955);c.curve_to(-.085,-1.05,-.06,-1.075,0,-1.07);c.curve_to(.06,-1.075,.085,-1.05,.085,-.955);c.curve_to(.09,-.95,.12,-.955,.20,-.925);c.curve_to(.10,-.905,-.10,-.905,-.20,-.925);c.close_path()
    hut();c.set_source_rgb(*CREAM);c.fill_preserve();c.set_source_rgb(*EDGE);c.set_line_width(.008);c.stroke()
    c.set_source_rgb(*EDGE);c.set_line_width(.016);c.move_to(-.083,-.965);c.curve_to(-.03,-.952,.03,-.952,.083,-.965);c.stroke()
    if drip:
        for k in range(8):
            f=(t*.8+k*.37)%1;xx=-.18+.36*((k*.618)%1);yy=-.09+.09*f*f*1.0
            c.set_source_rgba(.75,1,.95,1-.3*f);c.arc(xx,yy,.0075,0,7);c.fill();c.move_to(xx-.006,yy);c.line_to(xx,yy-.022);c.line_to(xx+.006,yy);c.fill()
    c.restore()
def lena(c,x,y,h,d=1,arms=((.3,.5),(.1,.3)),lean=0,look=0,col=INK,wet=0):
    """Schattenfigur: weiter Rock, Schürzenschleife, Dutt"""
    c.save();c.translate(x,y);c.scale(h*d,h);c.set_source_rgb(*col);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND)
    c.move_to(-.055,-.58);c.curve_to(-.15,-.50,-.22,-.25,-.25,0);c.curve_to(-.1,.02,.1,.02,.24,0);c.curve_to(.20,-.25,.13,-.50,.055,-.58);c.close_path();c.fill_preserve()
    if wet:
        g=C.LinearGradient(0,-.17,0,.0);g.add_color_stop_rgba(0,.5,1,.9,0);g.add_color_stop_rgba(1,.75,1,.93,.95*wet);c.set_source(g);c.fill();c.set_source_rgb(*col)
    else: c.new_path()
    for a in(.5,1.0): c.save();c.translate(-.06,-.56);c.rotate(a);c.scale(.075,.026);c.arc(-1,0,1,0,7);c.restore();c.fill()
    c.set_line_width(.018);c.move_to(-.06,-.56);c.curve_to(-.12,-.5,-.12,-.42,-.16,-.36);c.stroke()
    c.translate(0,-.57);c.rotate(lean)
    c.move_to(-.055,.02);c.curve_to(-.06,-.06,-.08,-.14,-.062,-.21);c.curve_to(-.04,-.24,.03,-.24,.05,-.21);c.curve_to(.085,-.15,.06,-.06,.055,.02);c.close_path();c.fill()
    c.set_line_width(.042);c.move_to(0,-.21);c.line_to(.006,-.27);c.stroke()
    c.save();c.translate(.01,-.315);c.rotate(look)
    c.save();c.scale(.062,.070);c.arc(0,0,1,0,7);c.restore();c.fill()
    c.move_to(.04,-.045);c.curve_to(.06,-.02,.062,-.005,.082,.012);c.curve_to(.072,.02,.066,.02,.066,.03);c.curve_to(.066,.052,.04,.066,.0,.066);c.close_path();c.fill()
    c.arc(-.066,-.045,.036,0,7);c.fill();c.set_line_width(.012);c.move_to(-.03,-.075);c.line_to(-.115,-.03);c.stroke();c.restore()
    c.set_line_width(.040)
    for a,b in arms:
        ex,ey=.02+math.sin(a)*.14,-.185+math.cos(a)*.14;c.move_to(.005,-.185);c.line_to(ex,ey);c.line_to(ex+math.sin(b)*.15,ey+math.cos(b)*.15);c.stroke()
    c.restore()
def folk(c,x,y,h,kind,col,d=1):
    c.save();c.translate(x,y);c.scale(h*d,h);c.set_source_rgb(*col);c.set_line_cap(C.LINE_CAP_ROUND)
    if kind==0: # Bauer mit Kappe
        c.move_to(-.13,-.45);c.curve_to(-.15,-.8,-.08,-.83,0,-.83);c.curve_to(.09,-.83,.14,-.78,.13,-.45);c.close_path();c.fill()
        for q in(-1,1): c.set_line_width(.085);c.move_to(q*.065,-.47);c.line_to(q*.075,-.02);c.stroke()
        c.arc(0,-.90,.066,0,7);c.fill();c.rectangle(-.075,-.965,.16,.035);c.fill();c.arc(0,-.955,.062,3.14,6.29);c.fill()
        c.set_line_width(.05);c.move_to(.1,-.75);c.line_to(.17,-.58);c.line_to(.09,-.47);c.stroke()
    elif kind==1: # Frau mit Haube und Korb
        c.move_to(-.05,-.62);c.curve_to(-.17,-.4,-.21,-.2,-.22,0);c.line_to(.22,0);c.curve_to(.2,-.2,.16,-.4,.05,-.62);c.close_path();c.fill()
        c.move_to(-.08,-.6);c.curve_to(-.1,-.75,-.07,-.82,0,-.82);c.curve_to(.07,-.82,.1,-.75,.07,-.6);c.close_path();c.fill()
        c.move_to(-.13,-.86);c.curve_to(-.11,-1.0,.11,-1.0,.13,-.86);c.line_to(.06,-.83);c.line_to(-.06,-.83);c.close_path();c.fill();c.arc(0,-.87,.06,0,7);c.fill()
        c.set_line_width(.045);c.move_to(.07,-.76);c.line_to(.17,-.60);c.line_to(.25,-.52);c.stroke();c.arc(.26,-.40,.10,0,3.1416);c.close_path();c.fill();c.set_line_width(.014);c.arc(.26,-.41,.095,3.14,6.29);c.stroke()
    else: # gebückter Alter mit Stock
        c.move_to(-.15,0);c.curve_to(-.18,-.4,-.1,-.72,.05,-.74);c.curve_to(.16,-.72,.12,-.4,.13,0);c.close_path();c.fill();c.arc(.13,-.78,.065,0,7);c.fill();c.move_to(.0,-.80);c.curve_to(.06,-.92,.2,-.9,.27,-.80);c.close_path();c.fill()
        c.set_line_width(.022);c.move_to(.3,-.5);c.line_to(.32,0);c.stroke();c.set_line_width(.045);c.move_to(.08,-.62);c.line_to(.3,-.5);c.stroke()
    c.restore()
def house(c,x,y,w,h,col,win=(.95,.65,.28),tw=True):
    c.set_source_rgb(*col);c.rectangle(x,y-h,w,h);c.fill();c.move_to(x-w*.09,y-h+2);c.line_to(x+w/2,y-h-w*.72);c.line_to(x+w*1.09,y-h+2);c.close_path();c.fill()
    # gekreuzte Schlangenköpfe am Giebel (Spreewald)
    c.set_line_width(w*.035);c.move_to(x+w/2+w*.02,y-h-w*.68);c.line_to(x+w/2-w*.12,y-h-w*.86);c.move_to(x+w/2-w*.02,y-h-w*.68);c.line_to(x+w/2+w*.12,y-h-w*.86);c.stroke()
    if win:
        c.set_source_rgb(*win)
        for i in range(2):
            for j in range(max(1,int(h/(w*.55)))):
                xx,yy=x+w*(.17+.40*i),y-h+w*(.12+.5*j);c.rectangle(xx,yy,w*.24,w*.26);c.fill()
                c.save();c.set_source_rgb(*col);c.set_line_width(w*.025);c.move_to(xx+w*.12,yy);c.line_to(xx+w*.12,yy+w*.26);c.move_to(xx,yy+w*.13);c.line_to(xx+w*.24,yy+w*.13);c.stroke();c.restore();c.set_source_rgb(*win)
def town(c,y,col,win):
    for x,w,h in((-40,200,190),(150,170,240),(330,150,170),(690,170,200),(850,210,250)): house(c,x,y,w,h,col,win)
    c.set_source_rgb(*col);c.rectangle(530,y-400,110,400);c.fill();c.move_to(515,y-398);c.curve_to(520,y-460,560,y-470,570,y-520);c.line_to(585,y-640);c.line_to(600,y-520);c.curve_to(610,y-470,650,y-460,655,y-398);c.fill()
    c.set_source_rgb(*win);c.arc(585,y-330,26,0,7);c.fill()
def cobbles(c,y,col,hi):
    c.set_source_rgb(*col);c.rectangle(-300,y,W+600,H);c.fill();r=R0(8);yy=y+14;s=.35
    while yy<H+100:
        xx=-300+r.uniform(0,60)
        while xx<W+300:
            w=90*s*r.uniform(.8,1.2);k=r.uniform(.4,1);c.save();c.translate(xx,yy);c.scale(w*.46,26*s);c.set_source_rgb(*[a+(b-a)*k for a,b in zip(col,hi)]);c.arc(0,0,1,0,7);c.fill();c.restore();xx+=w
        yy+=56*s;s*=1.09
def cache(w,h,fn):
    s=C.ImageSurface(C.FORMAT_ARGB32,w,h);fn(C.Context(s));return s
def puddle(c,x,y,w,a=1):
    w=max(w,.5)
    c.save();c.translate(x,y);c.scale(w,w*.17);c.set_source_rgba(.62,.90,.86,.62*a);c.arc(0,0,1,0,7);c.fill();c.restore()
    c.save();c.translate(x-w*.15,y-w*.03);c.scale(w*.55,w*.05);c.set_source_rgba(1,1,.94,.6*a);c.arc(0,0,1,0,7);c.fill();c.restore()
def sack(c,x,y,s,col,open_=True):
    c.set_source_rgb(*col);c.move_to(x-s*.42,y);c.curve_to(x-s*.55,y-s*.4,x-s*.42,y-s*.8,x-s*.33,y-s*.88);c.line_to(x+s*.33,y-s*.88);c.curve_to(x+s*.42,y-s*.8,x+s*.55,y-s*.4,x+s*.42,y);c.close_path();c.fill()
    if open_:
        c.save();c.translate(x,y-s*.88);c.scale(s*.33,s*.12);c.arc(0,0,1,3.14,6.29);c.restore();c.set_source_rgb(.86,.58,.24);c.fill()
def tree(c,x,y,s,col,seed):
    r=R0(seed);c.set_source_rgb(*col);c.set_line_width(s*.045);c.move_to(x,y);c.curve_to(x-10,y-s*.4,x+12,y-s*.6,x,y-s*.95);c.stroke()
    for i in range(70):
        f=r.random();hw=s*.23*math.sin(math.pi*min(1,.12+f*.9));c.arc(x+r.uniform(-1,1)*hw,y-s*(.25+.75*f),s*r.uniform(.025,.06),0,7);c.fill()
def reeds(c,y,seed,n,hmin,hmax,col,sw,lw=5):
    r=R0(seed);c.set_source_rgb(*col)
    for i in range(n):
        x=r.uniform(-150,W+150);L=r.uniform(hmin,hmax);b=r.uniform(-.12,.12)*L+sw*L;c.set_line_width(lw*r.uniform(.6,1.2));c.move_to(x,y);c.curve_to(x,y-L*.5,x+b*.4,y-L*.8,x+b,y-L);c.stroke()
        if i%3==0: c.save();c.translate(x+b,y-L);c.rotate(b/L);c.set_line_width(lw*2.8);c.move_to(0,0);c.line_to(0,L*.13);c.stroke();c.restore()
        else: # Blatt
            c.move_to(x,y-L*.2);c.curve_to(x+b+lw*5,y-L*.5,x+b+lw*9,y-L*.7,x+b+lw*14,y-L*.62);c.curve_to(x+b+lw*8,y-L*.6,x+lw*5,y-L*.4,x,y-L*.1);c.fill()
def kahn(c,x,y,w,col):
    c.set_source_rgb(*col);c.move_to(x-w*.53,y-w*.085);c.curve_to(x-w*.42,y-w*.02,x-w*.3,y-w*.015,x,y-w*.015);c.curve_to(x+w*.3,y-w*.015,x+w*.42,y-w*.02,x+w*.55,y-w*.10);c.curve_to(x+w*.48,y+w*.03,x+w*.38,y+w*.062,x+w*.28,y+w*.062);c.line_to(x-w*.28,y+w*.062);c.curve_to(x-w*.40,y+w*.055,x-w*.48,y+w*.02,x-w*.53,y-w*.085);c.fill()
def fog(c,y,t,a,col=(.85,.95,.88)):
    r=R0(int(y))
    for k in range(9):
        x=(r.uniform(0,1700)+t*r.uniform(8,26))%1700-300;c.save();c.translate(x,y+r.uniform(-40,40));c.scale(1,.16);g=C.RadialGradient(0,0,0,0,0,380);g.add_color_stop_rgba(0,*col,a);g.add_color_stop_rgba(1,*col,0);c.set_source(g);c.arc(0,0,380,0,7);c.fill();c.restore()
def pot(c,x,y,s,col=INK,name=None,rim=None,nameal=1):
    """umgedrehter Topf, y = Regalbrett"""
    def p():
        c.move_to(x-s*.50,y);c.line_to(x-s*.50,y-s*.10);c.line_to(x-s*.44,y-s*.12);c.curve_to(x-s*.52,y-s*.45,x-s*.42,y-s*.86,x-s*.25,y-s*.92);c.line_to(x+s*.25,y-s*.92);c.curve_to(x+s*.42,y-s*.86,x+s*.52,y-s*.45,x+s*.44,y-s*.12);c.line_to(x+s*.50,y-s*.10);c.line_to(x+s*.50,y);c.close_path()
    p();c.set_source_rgb(*col);c.fill_preserve()
    if rim: c.set_source_rgba(*rim,.55);c.set_line_width(max(1.5,s*.013));c.stroke()
    else: c.new_path()
    c.set_source_rgb(*col);c.set_line_width(s*.055);c.new_path();c.arc(x+s*.455,y-s*.42,s*.095,-1.5,1.5);c.stroke();c.arc(x-s*.455,y-s*.42,s*.095,1.64,4.64);c.stroke()
    if name:
        c.select_font_face('Grenze Gotisch',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(s*.36);e=c.text_extents(name);c.move_to(x-e[2]/2-e[0],y-s*.40);c.set_source_rgba(.80,1,.86,nameal);c.show_text(name)
def soul(c,x,y,s,t,k,a=1):
    glow(c,x,y,s*3.2,(.85,1,.85),.75*a);c.save();c.translate(x,y);w=math.sin(t*2.4+k)*.25
    c.move_to(0,-s);c.curve_to(s*.75,-s*.8,s*.6,s*.3,w*s,s*1.9);c.curve_to(-s*.6,s*.3,-s*.75,-s*.8,0,-s);c.set_source_rgba(1,1,.92,.95*a);c.fill()
    for q in(-1,1): c.save();c.translate(q*s*.2,-s*.32);c.scale(s*.08,s*.12);c.arc(0,0,1,0,7);c.restore();c.set_source_rgba(.08,.18,.16,.9*a);c.fill()
    c.save();c.translate(0,-s*.02);c.scale(s*.08,s*.11);c.arc(0,0,1,0,7);c.restore();c.fill();c.restore()
def fish(c,x,y,s,col,t):
    c.save();c.translate(x,y);c.scale(s,s);c.set_source_rgb(*col);w=.12*math.sin(t*6);c.move_to(1,0);c.curve_to(.5,-.45,-.3,-.35,-.7,0);c.line_to(-1.1,-.35+w);c.line_to(-1.0,w);c.line_to(-1.1,.35+w);c.line_to(-.7,0);c.curve_to(-.3,.35,.5,.45,1,0);c.fill();c.restore()
def bubbles(c,t,n,y0,y1,seed):
    r=R0(seed)
    for k in range(n):
        x=r.uniform(40,1040);p=r.random();s=r.uniform(4,13);f=(t*.13+p)%1;c.set_source_rgba(.8,1,.9,.5);c.set_line_width(2.5);c.arc(x+10*math.sin(t*2+k),y0+(y1-y0)*f,s,0,7);c.stroke()
CB=None
def market(c,t,P,fl):
    global CB
    if CB is None: CB=cache(1500,1100,lambda c:(c.translate(210,-1130),cobbles(c,1140,(.20,.10,.05),(.33,.17,.08))))
    back(c,P,560,560,220,fl);sun(c,760,470,130,P);town(c,1150,(.46,.23,.10),(.96,.70,.34));c.set_source_surface(CB,-210,1130);c.paint()
def wimpel(c,y,t):
    c.set_source_rgb(.24,.11,.05);c.set_line_width(4);c.move_to(-60,y);c.curve_to(300,y+130,780,y+130,1140,y);c.stroke()
    for k in range(13):
        f=(k+.5)/13;x=-60+1200*f;yy=y+390*f*(1-f);w=8*math.sin(t*3+k);c.move_to(x-26,yy);c.line_to(x+26,yy);c.line_to(x+w,yy+60);c.close_path();c.fill()
# ---------- Regal / Stube
POTS=[(x,y) for y in(690,930) for x in(170,340,510,680)]
def room(c,t,fl,warm=1):
    p=P_ROOM;back(c,p,420,760,240,fl)
    # Bohlenwand
    c.set_source_rgba(.12,.08,.04,.35);c.set_line_width(5)
    for x in range(-40,1200,120): c.move_to(x,-50);c.line_to(x,1330);c.stroke()
    # Fenster ins Wasser
    c.save();c.arc(900,560,150,0,7);c.clip();back(c,P_DEEP,900,500,60,1);fish(c,740+(t*60)%380,540+20*math.sin(t),46,(.03,.12,.13),t);fish(c,1120-(t*38)%420,630,-30,(.05,.18,.18),t);bubbles(c,t,14,720,400,5);c.restore()
    c.set_source_rgb(*INK);c.set_line_width(26);c.arc(900,560,150,0,7);c.stroke();c.set_line_width(10);c.move_to(900,410);c.line_to(900,710);c.move_to(750,560);c.line_to(1050,560);c.stroke()
    # Balken, Boden
    c.set_source_rgb(.07,.05,.035);c.rectangle(-100,-50,1300,300);c.fill()
    for x in(60,980): c.move_to(x-30,250);c.line_to(x+30,250);c.line_to(x+30,330);c.line_to(x-30,330);c.fill()
    c.rectangle(-100,1330,1300,700);c.fill();c.set_source_rgba(.6,.42,.2,.25);c.set_line_width(4)
    for k,y in enumerate((1345,1385,1445,1535,1660,1830)): c.move_to(-100,y);c.line_to(1200,y);c.stroke()
    # Laterne
    lx=560+14*math.sin(t*1.1);c.set_source_rgb(*INK);c.set_line_width(5);c.move_to(560,250);c.line_to(lx,330);c.stroke();glow(c,lx,385,330,(1,.88,.5),.6*fl);c.rectangle(lx-34,335,68,92);c.fill();c.set_source_rgb(1,.93,.62);c.rectangle(lx-23,350,46,62);c.fill()
def shelf(c):
    c.set_source_rgb(*INK)
    for y in(690,930): c.rectangle(70,y,710,20);c.fill()
    for x in(76,752): c.rectangle(x,500,22,470);c.fill()
RIM=(1,.86,.5)
def cp(s): return cap(s)[0]
T_CLOSE=cp('Vor allem')-.2;T_TRAIL=cp('Hinter ihm')-.2;T_UNDER=cp('Unter dem Kahn')-.25;T_KNOCK=cap('Da klopft')[1];T_KC=cp('Da klopft')-.2;T_LIFT=cp('Lena hebt')-.25;T_SOUL=cp('Ein Licht')-.2
T_FREE=cp('Lena lässt');T_LAST=cp('Nur der')-.25;T_NAME=cp('Darauf');T_END=cp('In der Lausitz')-.2
CUTS=[k[1] for k in SC[:5]]+[T_CLOSE,T_TRAIL,T_UNDER,T_KC,T_LIFT,T_LAST,T_END]
NAMES=[]
def frame(t):
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s);c.set_line_cap(C.LINE_CAP_ROUND)
    i=next((k for k,(a,b) in enumerate(SC) if t<b),5);a,b=SC[i];u=(t-a)/(b-a);fl=1+.018*math.sin(t*7.3)+.014*math.sin(t*12.1+1)
    def v(x,y): return min(1,max(0,(t-x)/(y-x)))
    if i==0 and t<T_CLOSE:
        zoom(c,560,1000,1.0+.14*v(0,T_CLOSE));market(c,t,P_AMB,fl);wimpel(c,560,t)
        for x,h,k,d in((90,400,0,1),(270,380,1,1),(850,390,2,-1),(1010,410,1,-1)): folk(c,x,1290+4*math.sin(t*1.5+x),h,k,(.26,.12,.06),d)
        puddle(c,560,1345,190*ease(t/3));man(c,560,1345,640,.12,.12,t,.8)
        folk(c,110,1560,660,2,INK,1);folk(c,985,1580,700,0,INK,-1)
    elif i==0:
        q=v(T_CLOSE,b);market(c,t,P_AMB,fl);c.save();puddle(c,540,1290,300+170*q);man(c,540,1290,2500+100*q,.1,.1,t,.5,drip=False)
        for k in range(9):
            f=(t*.9+k*.41)%1;x=130+820*((k*.618)%1);y=1075+215*f*f;c.set_source_rgba(.85,1,.97,1);c.arc(x,y,13,0,7);c.fill();c.move_to(x-11,y-4);c.line_to(x,y-44);c.line_to(x+11,y-4);c.fill()
            if f<.35: c.save();c.translate(x,1290);c.scale(1,.2);c.set_source_rgba(1,1,1,.8*(1-f/.35));c.set_line_width(5);c.arc(0,0,20+f*220,0,7);c.stroke();c.restore()
        c.restore()
    elif i==1 and t<T_TRAIL:
        zoom(c,540,1000,1.02+.10*v(a,T_TRAIL));market(c,t,P_AMB,fl);wimpel(c,520,t);folk(c,480,1215,250,1,(.32,.15,.07));folk(c,590,1220,260,0,(.32,.15,.07),-1)
        m=ease(v(cp('Ein Fremder')-.9,cp('Ein Fremder')+.5));x=1300-500*m;pay=ease(v(cp('Ein Fremder')+.6,cp('Ein Fremder')+1.5))
        puddle(c,x,1465,190*m);man(c,x,1460+6*abs(math.sin(m*9)),900,.12,.12+.62*pay,t,.75)
        if pay>.5:
            for k in range(3):
                f=(t*.9+k/3)%1
                if t<cp('Er handelt')+.6: c.set_source_rgb(1,.93,.55);c.arc(500+12*math.sin(k*2),1200+120*f,13,0,7);c.fill()
        lena(c,240,1500,760,1,((.55+.9*pay,1.2+.5*pay),(.2,.7)),0,-.12*m)
        c.set_source_rgb(*INK);c.rectangle(-150,1310,640,26);c.fill();c.rectangle(-150,1336,620,300);c.fill()
        c.set_source_rgb(.30,.14,.07)
        for k in range(6): c.rectangle(-60+k*92,1345,5,260);c.fill()
        sack(c,60,1312,150,(.12,.06,.035));sack(c,400,1660,300,(.09,.045,.03));sack(c,130,1720,330,INK)
    elif i==1:
        q=v(T_TRAIL,b);market(c,t,P_AMB,fl);wimpel(c,520,t)
        for x,h,k,d in((150,300,1,1),(930,310,0,-1)): folk(c,x,1230,h,k,(.28,.13,.06),d)
        for k in range(11):
            f=k/10;y=1840-560*f**.75;x=540+(1 if k%2 else -1)*(85-55*f)-60*math.sin(f*3);puddle(c,x,y,78-52*f,1)
        hh=430-110*q;man(c,535,1290-35*q,hh,.1+.12*math.sin(t*5),.1-.12*math.sin(t*5),t,.8)
    elif i==2 and t<T_UNDER:
        q=v(a,T_UNDER);zoom(c,540,1000,1.0+.10*q);P=P_NIGHT;back(c,P,700,470,140,1);sun(c,700,470,105,P)
        for k,(x,h) in enumerate(((40,620),(190,500),(330,430),(520,350),(800,410),(930,540),(1060,660))): tree(c,x,1080,h,(.07,.17,.17),k)
        fog(c,1040,t,.35);g=C.LinearGradient(0,1070,0,1900);g.add_color_stop_rgb(0,.30,.48,.44);g.add_color_stop_rgb(.35,.09,.22,.22);g.add_color_stop_rgb(1,.02,.06,.08);c.set_source(g);c.rectangle(-200,1070,1500,1000);c.fill()
        r=R0(6)
        for k in range(60):
            y=1085+r.random()**1.6*620;L=20+(y-1070)*.22;x=700+r.gauss(0,1)*(90+(y-1070)*.25)+12*math.sin(t*1.5+k);c.set_source_rgba(.85,1,.88,.35);c.set_line_width(2+(y-1070)*.008);c.move_to(x-L/2,y);c.line_to(x+L/2,y);c.stroke()
        HU=(.018,.05,.055);bx=500+50*q;by=1290+7*math.sin(t*1.6);po=ease(v(cp('Dann zeigt'),cp('Dann zeigt')+1));st=math.sin(t*1.3)
        glow(c,bx+60,by+230,420,(.7,1,.75),.55*ease(v(cp('Dann zeigt')+.4,T_UNDER)))
        # Stange
        c.set_source_rgb(*INK);c.set_line_width(13);c.move_to(bx-225+30*st,by-640);c.line_to(bx-285-20*st,by+20);c.stroke()
        c.save();c.rectangle(-300,-300,1700,by+300);c.clip();man(c,bx+175,by+215,600,.12+.75*po,.1,t,.65,drip=False);lena(c,bx-190,by+10,560,1,((-.55+.1*st,-.5+2.2),(-.35,-2.6+.1*st)),.05*st,.02);c.restore()
        c.save();c.translate(0,2*by+88);c.scale(1,-1);c.push_group();kahn(c,bx,by,760,HU);c.pop_group_to_source();c.paint_with_alpha(.4);c.restore();kahn(c,bx,by,760,HU)
        fog(c,1290,t*1.5,.30);fog(c,1500,t*1.2+50,.16);reeds(c,1960,2,34,300,640,(.015,.04,.045),.03*math.sin(t*1.2),8)
    elif i==2:
        q=v(T_UNDER,b);zoom(c,540,1100,1.0+.45*ease(q));back(c,P_DEEP,540,1080,120,fl)
        c.set_source_rgba(.75,1,.85,.12)
        for k in range(5): x=120+k*210+20*math.sin(t+k);c.move_to(x,430);c.line_to(x+60,430);c.line_to(x+190,1500);c.line_to(x-60,1500);c.fill()
        c.set_source_rgb(.60,.80,.70);c.rectangle(-200,-200,1500,620);c.fill();c.set_source_rgba(1,1,.92,.8);c.set_line_width(6);c.move_to(-200,420)
        for x in range(-200,1300,20): c.line_to(x,420+7*math.sin(x*.02+t*2))
        c.stroke();kahn(c,540,415,620,(.03,.08,.08))
        bubbles(c,t,34,1300,440,4);hx=(.02,.07,.075);c.set_source_rgb(*hx);c.move_to(-200,2100);c.line_to(-200,1330);c.curve_to(300,1290,800,1290,1300,1340);c.line_to(1300,2100);c.fill()
        glow(c,540,1150,520,(1,.93,.55),.65*fl);house(c,390,1330,300,220,hx,(1,.93,.58));c.set_source_rgb(1,.93,.58);c.rectangle(505,1230,70,100);c.fill()
        fish(c,200+q*140,820,60,(.03,.13,.13),t);fish(c,900-q*150,690,-44,(.05,.18,.18),t)
        r=R0(12);c.set_source_rgb(.015,.05,.055)
        for k in range(36):
            x=r.uniform(-100,1180);L=r.uniform(120,420)*(1 if abs(x-540)>230 else .3);c.set_line_width(r.uniform(9,18));w=26*math.sin(t*1.5+k);c.move_to(x,1520);c.curve_to(x-30,1520-L*.4,x+40+w*.4,1520-L*.7,x+w,1400-L);c.stroke()
        c.rectangle(-200,1500,1500,700);c.fill()
    elif i==3 and t<T_KC or i==4 and t<T_LAST:
        z=1.0+.06*u if i==3 else 1.0+.05*u;zoom(c,480,900,z);room(c,t,fl)
        go=ease(v(cp('Heb keinen')+2.2,cp('Heb keinen')+3.3)) if i==3 else 1
        for k,(x,y) in enumerate(POTS):
            last=k==7;f=ease(v(T_FREE+.02+k*.11,T_FREE+.35+k*.11)) if i==4 and not last else 0
            if i==4 and k==0: f=1
            if f<1: 
                if i==4: glow(c,x,y-60,95,(.85,1,.8),.55*(1-f)*(.7+.3*math.sin(t*4+k)))
            if f>0:
                tt=max(0,t-(T_FREE+.1+k*.11)) if k else t-a+1
                soul(c,x+(540-x)*.25*min(1,tt/2)+30*math.sin(t*1.7+k),y-70-tt*(105+12*(k%4)),34,t,k,min(1,f)*max(0,1-tt/4.2))
        shelf(c)
        for k,(x,y) in enumerate(POTS):
            f=0
            if i==4: f=1 if k==0 else(0 if k==7 else ease(v(T_FREE+k*.11,T_FREE+.3+k*.11)))
            c.save();c.translate(x+62*f,y-48*f*0);c.rotate(-1.75*f);c.translate(-x-0*f,-y);pot(c,x+52*f*1.0,y+0*f,132,rim=RIM) if f<.5 else pot(c,x+20,y-0,132,rim=RIM)
            c.restore() 
        if go<1: man(c,800+420*go,1500,1000,.12,.12+.45*ease(v(cp('Heb keinen')-.2,cp('Heb keinen')+.6))*(1-go),t,.7)
        r=ease(v(T_FREE-.3,T_FREE+.6)) if i==4 else 0;st=ease(v(cp('Auf dem Regal')-.3,cp('Auf dem Regal')+.6))
        lena(c,330,1560,760,1,((.25+2.2*r,.6+2.1*r),(.0+2.5*r,.2+2.4*r)),-.04*r,-.10*st-.25*r)
    elif i==3 and t<T_LIFT:
        q=v(T_KC,T_LIFT);zoom(c,540,1000,1.0+.12*q);back(c,P_ROOM,540,860,220,fl)
        kn=[T_KNOCK+.10,T_KNOCK+.45,T_KNOCK+.80,cap('Von innen')[1]+.25];j=sum(math.exp(-(t-k)*9)*math.sin((t-k)*60) for k in kn if t>k)
        for x,s_ in((40,360),(1040,360)): pot(c,x,1200,s_,(.10,.07,.045),rim=RIM)
        glow(c,540,1195,420,(.85,1,.75),.9*min(1,abs(j)*2+.25*v(T_KNOCK,T_LIFT)));c.save();c.translate(540,1200);c.rotate(.035*j);c.translate(-540,-1200-10*abs(j));pot(c,540,1200,600,rim=(.9,1,.75));c.restore()
        c.set_source_rgb(*INK);c.rectangle(-200,1200,1500,60);c.fill();c.set_source_rgb(.05,.04,.03);c.rectangle(-200,1260,1500,900);c.fill()
    elif i==3:
        q=ease(v(T_LIFT+.3,T_SOUL));zoom(c,540,1000,1.0+.08*v(T_LIFT,b));back(c,P_ROOM,540,860,220,fl)
        for x,s_ in((40,360),(1040,360)): pot(c,x,1200,s_,(.10,.07,.045),rim=RIM)
        so=ease(v(T_SOUL-.1,T_SOUL+2.0));glow(c,480,1160,520,(.9,1,.8),.9*q)
        if so>0: soul(c,400-130*so+30*math.sin(t*1.4),1150-600*so,95,t,0,min(1,so*5))
        c.save();c.translate(790,1200);c.rotate(.62*q);c.translate(-790,-1200);pot(c,540,1200,600,rim=(.9,1,.75));c.restore()
        c.set_source_rgb(*INK);c.rectangle(-200,1200,1500,60);c.fill();c.set_source_rgb(.05,.04,.03);c.rectangle(-200,1260,1500,900);c.fill()
        # Hand
        c.set_source_rgb(*INK);hx,hy=790-540*math.cos(.62*q)+20,1200-540*math.sin(.62*q)-60;c.set_line_width(74);c.move_to(-120,1420);c.line_to(hx-50,hy+15);c.stroke();c.set_line_width(26)
        for k in range(4): c.move_to(hx-55,hy-5+k*20);c.line_to(hx+22,hy-18+k*24);c.stroke()
    elif i==4:
        q=v(T_LAST,b);zoom(c,540,900,1.0+.30*ease(q));P=mix(P_ROOM,P_NIGHT,ease(q*1.4));back(c,P,540,820,230,fl)
        n=ease(v(T_NAME-.1,T_NAME+.9));glow(c,540,860,430,(.7,1,.8),.5*n);pot(c,540,1200,720,name='Lena',rim=(.8,1,.85),nameal=n)
        c.set_source_rgb(*INK);c.rectangle(-300,1200,1700,60);c.fill();c.set_source_rgb(.03,.04,.04);c.rectangle(-300,1260,1700,900);c.fill()
        d=v(b-1.35,b-.1)
        if d>0: # sein Schatten fällt über den Topf
            c.save();x=1500-850*ease(d);c.translate(x,1300);c.scale(1250,1250);c.set_source_rgba(.01,.03,.035,.72);c.move_to(-.17,0);c.curve_to(-.15,-.4,-.17,-.7,-.12,-.76);c.line_to(-.06,-.80);c.line_to(-.2,-.86);c.curve_to(-.1,-.89,-.09,-.88,-.085,-.89);c.curve_to(-.08,-1.0,.08,-1.0,.085,-.89);c.line_to(.2,-.86);c.line_to(.06,-.80);c.curve_to(.17,-.76,.15,-.4,.17,0);c.fill();c.restore()
    elif t<T_END:
        q=v(a,T_END);zoom(c,470,1230,1.0+.38*ease(v(a+1.2,T_END)));back(c,P_AMB,700,620,150,fl)
        for x,w,h in((640,290,270),): house(c,x,1170,w,h,(.36,.18,.09),(1,.85,.45))
        tree(c,90,1170,560,(.36,.18,.09),3);tree(c,1050,1170,430,(.36,.18,.09),4);cc=(.13,.065,.04);ground(c,1160,cc)
        x=400;wy=1305;we=ease(v(cp('Aber der')-.2,cp('Aber der')+1.2))
        for k in range(7): puddle(c,x-90-k*105,wy+18+(k%2)*24,46,1)
        puddle(c,x,wy+8,215*(.6+.4*we));glow(c,x,wy-40,330,(.7,1,.9),.55*we);lena(c,x,wy,800,1,((.2,.35),(-.05,.12)),.05,.30*we,wet=.35+.65*we)
        for k in range(7):
            f=(t*.9+k*.37)%1;xx=x-180+360*((k*.618)%1);yy=wy-8+26*f;c.set_source_rgba(.85,1,.95,1-f);c.arc(xx,yy,7,0,7);c.fill()
    else:
        q=v(T_END,DUR);zoom(c,540,1000,1.0+.13*q);back(c,P_DUSK,540,1010,220,fl)
        for k,(x,h) in enumerate(((20,560),(150,430),(270,330),(820,350),(950,470),(1080,590))): tree(c,x,1085,h,(.07,.10,.13),k)
        g=C.LinearGradient(0,1080,0,1800);g.add_color_stop_rgb(0,.55,.36,.26);g.add_color_stop_rgb(.3,.13,.17,.21);g.add_color_stop_rgb(1,.02,.05,.08);
        dn=ease(v(DUR-2.8,DUR-.2));c.set_source(g);c.rectangle(-200,1080,1500,1100);c.fill()
        c.save();c.rectangle(-200,0,1500,1190);c.clip();man(c,540,1330+230*dn,520,.1,.1,t,.7,drip=False);c.restore()
        for k in range(4):
            f=(t*.25+k/4)%1;c.save();c.translate(540,1190);c.scale(1,.2);c.set_source_rgba(1,.9,.75,.6*(1-f));c.set_line_width(5);c.arc(0,0,90+f*380,0,7);c.stroke();c.restore()
        fog(c,1110,t,.16,(1,.85,.7));reeds(c,1960,7,40,320,680,(.015,.025,.04),.03*math.sin(t*1.2),8)
    c.identity_matrix();c.set_source_surface(OV,0,0);c.paint()
    if t<T_CLOSE: text(c,'Verbotene Sagen',300,104,'Grenze Gotisch');text(c,'Nr. 2  ·  Der Wassermann',370,50)
    if t>T_END+.6: text(c,'Der Wassermann',340,112,'Grenze Gotisch',ease((t-T_END-.6)/.6))
    for x,y,s_ in chunks:
        if x<=t<y: text(c,s_,1420,82 if len(s_)<24 else 74,sw=13)
    for q in CUTS:
        d=abs(t-q)
        if d<.12: c.set_source_rgba(.02,.03,.03,.8*(1-d/.12));c.paint()
    s.flush();return s
exec(src[src.index('def rgb'):])
