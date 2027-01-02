# Frau Mittag, Teil 2: "Du musst eine Stunde über Excel reden"
import sys
exec(open('mittag.py').read())
ZEILEN=[
('start','J',"Also. Das hier ist eine Zelle.",.30),
('werdrin','F',"Und wer sitzt da drin?",.35),
('zahl','J',"Niemand. Nur eine Zahl.",.35),
('getan','F',"Was hat sie getan?",.95),
('sverweis','J',"Und das ist der S-Verweis. Der findet jeden.|Und das ist der Ess-Verweis. Der findet jeden.",.30),
('kraehen','F',"Das haben früher die Krähen gemacht.",.65),
('pivot','J',"Und jetzt kommt die Pivot-Tabelle.|Und jetzt kommt die Piwott-Tabelle.",1.5),
('schlaf',None,'',2.5),
('leise','J',"Schläft die etwa?",.45),
('sieg','J',"Ich hab sie mit Excel besiegt.|Ich hab sie mit Eksel besiegt.",.45),
('pause','J',"Dann mach ich jetzt mal Pause.",.55),
('anruf',None,'',2.0),
('wach','F',"Wer stört meine Pause?",.2)]
if sys.argv[1]=='tts': sprich(ZEILEN,nach=2.0);sys.exit()
JX,JY=285,1190
GR=(.16,.42,.30)
def schrift(c,s,x,y,g,col=INK,al=1,mitte=True):
    c.select_font_face('Grenze',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(g);e=c.text_extents(s);c.move_to(x-(e[2]/2+e[0] if mitte else 0),y);c.set_source_rgba(*col,al);c.show_text(s)
def tabelle(c,x,y,cw,ch,nx,ny,seed=1,wahl=None,start=(0,0),al=1):
    """Tabelle mit Kopfzeile; wahl=(Spalte,Zeile) wird umrandet und bleibt leer. Gibt deren Mitte zurück"""
    c.set_source_rgba(.95,.94,.86,al);c.rectangle(x,y,cw*nx,ch*ny);c.fill();c.set_source_rgba(.60,.72,.64,al);c.rectangle(x,y,cw*nx,ch);c.fill();c.rectangle(x,y,cw*.55,ch*ny);c.fill()
    r=random.Random(seed);X=lambda i:x+cw*.55+(i)*(cw*nx-cw*.55)/(nx-1);d=(cw*nx-cw*.55)/(nx-1)
    for j in range(1,ny): schrift(c,str(j+start[1]),x+cw*.275,y+ch*(j+.68),ch*.48,(.1,.2,.16),al)
    for i in range(nx-1):
        schrift(c,chr(65+(i+start[0])%26),X(i)+d/2,y+ch*.70,ch*.52,(.1,.2,.16),al)
        for j in range(1,ny):
            z=str(r.choice((r.randint(1,9),r.randint(10,99),r.randint(100,999))))
            if (i,j)!=wahl and r.random()<.8: schrift(c,z,X(i)+d/2,y+ch*(j+.68),ch*.50,(.30,.33,.33),al*.8)
    c.set_source_rgba(.35,.45,.40,.55*al);c.set_line_width(2.5)
    for i in range(nx): c.move_to(X(i),y);c.line_to(X(i),y+ch*ny)
    for j in range(ny+1): c.move_to(x,y+ch*j);c.line_to(x+cw*nx,y+ch*j)
    c.stroke()
    if wahl: c.set_source_rgba(.80,.25,.12,al);c.set_line_width(9);c.rectangle(X(wahl[0]),y+ch*wahl[1],d,ch);c.stroke();return X(wahl[0])+d/2,y+ch*(wahl[1]+.5)
def sieben(c,x,y,g,t,bx=0,by=0,traurig=0,col=(.30,.30,.34)):
    """Die Zahl 7 mit Augen: der Häftling"""
    c.save();c.translate(x,y);c.rotate(.03*math.sin(t*2));c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_width(g*.17);c.set_source_rgb(*col)
    c.move_to(-g*.28,-g*.36);c.line_to(g*.28,-g*.36);c.curve_to(g*.12,-g*.10,g*.0,g*.15,-g*.04,g*.45);c.stroke()
    for q in(-1,1): auge(c,q*g*.115,-g*.34,g*.10,bx,by,1 if t%2.9<.12 else .28*traurig,CREAM,col)
    if traurig:
        c.set_line_width(g*.030);c.set_source_rgb(.10,.08,.10)
        for q in(-1,1): c.move_to(q*g*.05,-g*.52);c.line_to(q*g*.20,-g*.47);c.stroke()
    c.restore()
def wand(c,fl,warm=0):
    g=C.RadialGradient(440,700,80,440,800,1150);g.add_color_stop_rgb(0,*[v*fl for v in(.20,.31,.35)]);g.add_color_stop_rgb(1,.045,.085,.12);c.set_source(g);c.paint()
def tisch(c,t,lap=1,welk=1):
    c.set_source_rgb(.06,.07,.10);c.rectangle(-300,JY-8,1700,900);c.fill();c.set_source_rgb(.11,.12,.17);c.rectangle(-300,JY-8,1700,12);c.fill()
    if lap: laptop(c,JX,JY+38,330,1,.8)
    c.set_source_rgb(.72,.24,.14);c.rectangle(520,JY-40,80,84);c.fill();c.set_line_width(12);c.arc(514,JY,22,1.4,4.9);c.stroke()
    for x,y,r_,w in((860,1330,.14,210),(200,1580,-.10,250),(700,1660,.06,230)):
        c.save();c.translate(x,y);c.rotate(r_);c.set_source_rgba(1,.96,.86,.20);c.rectangle(-w/2,-w*.34,w,w*.68);c.fill();c.set_source_rgba(.1,.07,.1,.35);c.set_line_width(5)
        for k in range(4): c.move_to(-w*.4,-w*.2+k*w*.13);c.line_to(w*(.4-.16*(k%2)),-w*.2+k*w*.13);c.stroke()
        c.restore()
def leinwand(c,t,wahl,seed,zelle=True):
    """Beamerbild an der Wand"""
    x,y,w,h=60,425,640,420;glow(c,x+w/2,y+h/2,560,(.85,1,.95),.28);c.set_source_rgb(.10,.08,.10);c.rectangle(x-14,y-14,w+28,h+28);c.fill()
    p=tabelle(c,x,y,w/5,h/6,5,6,seed,wahl)
    if zelle: sieben(c,p[0],p[1],58,t,.6,.2)
    return p
def stab(c,s,px,py,t):
    """Jonas zeigt mit dem Stab auf die Zelle"""
    sx,sy=JX+.36*s,JY-.22*s;hx,hy=sx+95,sy-95;c.set_source_rgb(.055,.04,.05);c.set_line_width(.10*s);c.move_to(sx,sy);c.line_to(sx+60,sy+5);c.line_to(hx,hy);c.stroke()
    c.set_source_rgb(.55,.34,.20);c.set_line_width(9);c.move_to(hx-8,hy+14);c.line_to(px+10,py+30+5*math.sin(t*5));c.stroke();c.arc(hx,hy,20,0,7);c.set_source_rgb(*HAUT);c.fill()
def kraehe(c,x,y,g,t,ph=0,flug=True,d=1):
    c.save();c.translate(x,y);c.scale(d*g,g);c.set_source_rgb(.05,.035,.05)
    c.move_to(.52,-.10);c.curve_to(.30,-.30,.05,-.18,-.10,-.10);c.curve_to(-.35,-.02,-.50,.08,-.66,.20);c.curve_to(-.35,.18,-.05,.20,.15,.06);c.curve_to(.28,0,.34,-.02,.52,-.10);c.fill()
    if flug:
        f=math.sin(t*9+ph)
        for q,k in((1,1.),(-1,.75)): c.move_to(.12,-.12);c.curve_to(.05,-.30*f*k-.1,-.10+q*.1,-.75*f*k,-.35+q*.28,-.95*f*k);c.curve_to(-.30+q*.1,-.45*f*k,-.32,-.15*f*k,-.20,.02);c.close_path();c.fill()
    else:
        c.set_line_width(.04);c.move_to(-.02,.1);c.line_to(0,.30);c.move_to(.08,.08);c.line_to(.10,.30);c.stroke()
    c.arc(.29,-.13,.035,0,7);c.set_source_rgb(1,.85,.45);c.fill();c.restore()
def zzz(c,x,y,t,a):
    for k in range(3):
        f=((t-a)*.45+k/3)%1
        if t-a>k*.7: schrift(c,'Z',x+90*f+18*math.sin(f*7),y-230*f,50+60*f,(1,.95,.82),math.sin(math.pi*f))
def brotszene(c,t,a,b,anruf):
    """Nah am Tisch: Brotdose, Hand, Telefon; sie schläft im Hintergrund"""
    wand(c,1);frau(c,760,1480,900,t,.15,0,0,1.0,0,.8,neig=-.10);zzz(c,560,640,t,a) if not anruf else None
    c.set_source_rgb(.075,.085,.12);c.rectangle(-200,1010,1500,1200);c.fill();c.set_source_rgb(.15,.16,.21);c.rectangle(-200,1010,1500,14);c.fill()
    k=ease((t-a)/(b-a)*1.5) if not anruf else 1;auf=ease((t-a-.9)/.6) if not anruf else 1
    # Dose
    x,y=330,1290;c.set_source_rgb(.10,.19,.18);c.rectangle(x-210,y-130,420,150);c.fill()
    if auf>.02: # Stulle schaut heraus
        c.set_source_rgb(.74,.50,.27);c.move_to(x-150,y-128);c.curve_to(x-150,y-128-95*auf,x+150,y-128-95*auf,x+150,y-128);c.close_path();c.fill();c.set_source_rgb(.93,.80,.55);c.rectangle(x-142,y-150*auf-130*(1-auf),284,22*auf);c.fill();c.set_source_rgb(.45,.62,.28);c.rectangle(x-150,y-134,300,9);c.fill()
    c.set_source_rgb(.17,.31,.29);c.rectangle(x-218,y-125,436,150);c.fill();c.set_source_rgba(1,.95,.82,.9);c.rectangle(x-95,y-80,190,62);c.fill();schrift(c,'Jonas',x,y-32,50)
    c.save();c.translate(x-218,y-128);c.rotate(-1.25*auf);c.set_source_rgb(.22,.40,.37);c.rectangle(0,-30,436,34);c.fill();c.restore()
    # Telefon
    ring=anruf and ((t-a)%1.0)<.62;w=9*math.sin(t*70) if ring else 0;c.save();c.translate(800+w,1190);c.rotate(-.06+(.02*math.sin(t*60) if ring else 0))
    if anruf: glow(c,0,0,430,(1,.75,.45),.55 if ring else .3)
    c.set_source_rgb(.03,.03,.05);c.rectangle(-180,-105,360,210);c.fill();c.set_source_rgb(*((.93,.90,.78) if anruf else (.09,.11,.15)));c.rectangle(-162,-88,324,176);c.fill()
    if anruf: schrift(c,'Chef',0,10,96,(.72,.18,.10));schrift(c,'ruft an …',0,62,42)
    c.restore()
    # Hand von rechts unten; zuckt beim Klingeln zurück
    zu=ease((t-a)/.25) if anruf else 0;hx=1150-690*k+420*zu;hy=1420-210*k+150*zu;
    for lw,cc in((134,(.42,.40,.42)),(122,(.15,.11,.14))): c.set_source_rgb(*cc);c.set_line_width(lw);c.move_to(1250,1250+hy-hx+50);c.line_to(hx+125,hy+125);c.stroke()
    c.set_source_rgb(*CREAM);c.set_line_width(112);c.set_line_cap(C.LINE_CAP_BUTT);c.move_to(hx+105,hy+105);c.line_to(hx+78,hy+78);c.stroke();c.set_line_cap(C.LINE_CAP_ROUND)
    c.set_source_rgb(*HAUT);c.arc(hx+40,hy+40,58,0,7);c.fill();c.set_line_width(27)
    for q in range(4): c.move_to(hx+20+q*18,hy+20-q*6);c.line_to(hx-48+q*26,hy-22-q*9);c.stroke()
    c.move_to(hx+10,hy+62);c.line_to(hx-40,hy+48);c.stroke()
def szene(c,t,shot,q,a,b):
    fl=1+.012*math.sin(t*7.3);mj,mf=laut(t,'J'),laut(t,'F')
    if shot in('start','werdrin','sverweis'):
        sv=shot=='sverweis';zoom(c,520 if shot!='werdrin' else 690,860,(1.0 if shot=='start' else 1.18 if shot=='werdrin' else 1.0)+.07*q)
        wand(c,fl);uhr(c,935,500,72,12,2 if sv else 1,(t*6)%60);p=leinwand(c,t,(1,2) if not sv else (2,1+int(t*6)%5),1 if not sv else 5,not sv)
        frau(c,835,1560,900,t,.2,-.9,-.5,.30 if not sv else .52,mf,neig=-.01)
        jonas(c,JX,JY,400,t,.8 if mj<.1 else .3,-.5,.0,mj,1,tipp=0,schweiss=1);stab(c,400,p[0],p[1],t);tisch(c,t)
    elif shot in('zahl','getan'): # in der Tabelle: die Zelle ist eine Zelle
        z=1.0+.10*q if shot=='zahl' else 1.12+.10*q
        zoom(c,540,900,z);tabelle(c,-696.6,-400,557.3,520,5,6,9,(1,2),(1,0))
        c.set_source_rgb(.95,.94,.86);c.rectangle(236,126,608,508);c.fill()
        x0,y0,w,h=230,640,620,520;c.set_source_rgb(.11,.17,.21);c.rectangle(x0,y0,w,h);c.fill();g=C.LinearGradient(x0,y0,x0+w,y0+h);g.add_color_stop_rgba(0,.85,1,.95,.30);g.add_color_stop_rgba(.7,.85,1,.95,0);c.set_source(g);c.rectangle(x0,y0,w,h);c.fill()
        c.set_source_rgb(.07,.10,.13);c.rectangle(x0,y0+h-70,w,70);c.fill()
        for k in range(7): c.set_source_rgba(.9,.95,.85,.45);c.set_line_width(6);c.move_to(x0+70+k*18,y0+70);c.line_to(x0+66+k*18+(0 if k!=4 else -80),y0+120-(0 if k!=4 else -4) if k!=4 else y0+84);c.stroke()
        bl=(-.8 if q<.4 else .8) if shot=='zahl' else (0 if q<.62 else .9)
        sieben(c,540,y0+305,300,t,bl,.1 if shot=='zahl' else -.2,1,(.90,.86,.72))
        for k in range(5): xx=x0+44+k*(w-88)/4;c.set_source_rgb(.03,.04,.06);c.set_line_width(20);c.move_to(xx,y0);c.line_to(xx,y0+h);c.stroke();c.set_source_rgba(.6,.75,.75,.35);c.set_line_width(4);c.move_to(xx-5,y0+8);c.line_to(xx-5,y0+h-8);c.stroke()
        c.set_source_rgb(.80,.25,.12);c.set_line_width(20);c.rectangle(x0,y0,w,h);c.stroke()
        if shot=='getan': # sie schaut von rechts herein
            e=ease((t-a)/.5);frau(c,1010-40*e+160*(1-e),2150,1560,t,.2,-.9,-.1,.34,mf,0)
    elif shot=='kraehen': # früher: Krähen über dem Feld
        P=((1,.84,.48),(.88,.46,.18),(.34,.13,.07));zoom(c,560,900,1.02+.10*q);meadow(c,P,t,fl,300,500);c.set_source_rgb(.36,.17,.06);grass(c,1120,3,150,60,150,(.50,.27,.09),.05*math.sin(t*1.5),5)
        frau(c,560,1540,860,t,1.25,-.5+.5*math.sin(t*2),-.5,.30,mf)
        r=R0(8)
        for k in range(9): an=t*.55+k*.70;kraehe(c,560+(330+22*(k%4))*math.cos(an),690+(k%3)*36+190*math.sin(an),95+34*(k%3),t,k*1.3,True,1 if math.sin(an)<0 else -1)
        grass(c,1560,5,90,90,230,(.16,.065,.035),.05*math.sin(t*1.5),8);grass(c,1800,8,60,160,330,INK,.05*math.sin(t*1.5),12)
    elif shot=='pivot': # Sog aus Tabellen, Jonas redet und redet
        g=C.RadialGradient(540,860,30,540,860,1100);g.add_color_stop_rgb(0,.04,.07,.10);g.add_color_stop_rgb(1,.16,.30,.30);c.set_source(g);c.paint()
        N=7;f=(t-a)*.55
        for k in range(N):
            d=(k+f%1)/N;s=.05*1.95**(d*N);al=min(1,d*3)*(1 if d<.85 else (1-d)/.15)
            c.save();c.translate(540,860);c.rotate(.28*(k-int(f))-.25*(f%1)*0+.25*t);c.scale(s,s)
            for an in range(4): c.save();c.rotate(an*math.pi/2);tabelle(c,-420,-620,140,62,6,4,40+(k-int(f))%9+an,None,(k%5,10*k%90),al);c.restore()
            c.restore()
        glow(c,540,900,420,(.1,.16,.2),.5);e=1+.06*math.sin(t*3);c.save();c.translate(540,1120);c.scale(e,e);jonas(c,0,0,430,t,.2*math.sin(t*4),0,0,max(mj,.55*abs(math.sin(t*9)) if t>b-1.5 else 0),.6,True,.10*math.sin(t*2.3),0,1);c.restore()
        g=C.LinearGradient(0,1060,0,1260);g.add_color_stop_rgba(0,.05,.08,.11,0);g.add_color_stop_rgba(1,.05,.08,.11,1);c.set_source(g);c.rectangle(0,1060,1080,900);c.fill()
    elif shot=='schlaf': # die Augen fallen zu, 12:03
        g=C.RadialGradient(540,800,60,540,800,1150);g.add_color_stop_rgb(0,.30,.44,.46);g.add_color_stop_rgb(1,.04,.08,.12);c.set_source(g);c.paint();uhr(c,540,470,96,12,3,(t*6)%60)
        x=(t-a);l=.45+.3*ease(x/.45)-.2*ease((x-.5)/.2)+.45*ease((x-.85)/.45);n=ease((x-1.2)/.7)
        frau(c,540,2640+30*n,1900,t,.2,0,.5,1. if l>=.95 else l,0,1,neig=-.085*n)
        if x>1.3: zzz(c,690,760,t,a+1.3)
    elif shot in('leise','sieg'):
        nah=shot=='leise';zoom(c,JX+(190 if nah else 260),930,(1.30 if nah else 1.06)+.06*q);wand(c,fl);uhr(c,935,500,72,12,3,(t*6)%60);leinwand(c,t,(2,3),5,False)
        frau(c,835,1560,900,t,.15,0,0,1.,0,neig=-.10);zzz(c,640,620,t,a-3)
        y=JY;jonas(c,JX,y,400,t,.95 if nah else 0,-.2 if nah else 0,0 if nah else .15,mj,1 if nah else .3,True,.10 if nah else 0,0,0)
        if shot=='sieg' and q>.25: # Siegerfaust
            e=ease((q-.25)*6);c.set_source_rgb(.055,.04,.05);c.set_line_width(42);c.move_to(JX-150,JY-60);c.line_to(JX-205,JY-90-60*e);c.line_to(JX-190,JY-130-170*e);c.stroke();c.set_source_rgb(*HAUT);c.arc(JX-190,JY-150-170*e,34,0,7);c.fill()
        tisch(c,t,1)
    elif shot=='pause': zoom(c,500,1100,1.0+.06*q);brotszene(c,t,a,b,False)
    elif shot=='anruf': zoom(c,700,1130,1.06+.20*ease(q));brotszene(c,t,a,b,True)
    elif shot=='wach':
        g=C.RadialGradient(540,800,60,540,800,1150);g.add_color_stop_rgb(0,.34,.48,.48);g.add_color_stop_rgb(1,.03,.06,.10);c.set_source(g);c.paint()
        x=t-a+.0;o=ease(x/.16);o2=ease((x-.45)/.2);h=2900+90*q;frau(c,540,860+.868*h,h,t,.2,0 if x<1.6 else .8*ease((x-1.6)*4),.1,(1-.72*o if o<1 else .28,1-.72*o2 if o2>.02 else 1.),mf,1,neig=-.05*(1-o2))
def frame(t):
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s);c.set_line_cap(C.LINE_CAP_ROUND)
    n=next((k for k,x in enumerate(SHOTS) if t<x[2]),len(SHOTS)-1);shot,a,b=SHOTS[n];c.save();szene(c,t,shot,(t-a)/(b-a),a,b);c.restore();c.identity_matrix();c.set_source_surface(OV,0,0);c.paint()
    if n<2: pov(c,'POV: Du musst eine','Stunde über Excel reden.')
    elif shot=='wach' and t>b-1.9: pov(c,'Frau Mittag','Teil 3 kommt morgen',al=ease((t-b+1.9)/.3))
    elif shot=='schlaf': pov(c,'Drei Minuten später …')
    else: text(c,'Frau Mittag  ·  Teil 2',230,50)
    untertitel(c,t);s.flush();return s
exec(src[src.index('def rgb'):])
