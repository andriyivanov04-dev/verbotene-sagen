# Frau Mittag, Teil 1: "Du machst keine Mittagspause"
import sys
exec(open('mittag.py').read())
ZEILEN=[
('start','J',"Mittagspause? Keine Zeit. Ich mach das nur noch schnell fertig.",.30),
('zwoelf',None,'',1.9),
('wand','F',"Zwischen zwölf und eins wird nicht gearbeitet.",.45),
('wer','J',"Äh. Wer sind Sie denn?",.30),
('ich','F',"Ich bin die Mittagsfrau.",.35),
('feld','F',"Früher hab ich die Leute vom Feld geholt.",.30),
('heute','J',"Und heute?",.45),
('gross','F',"Jetzt mach ich Büro.",1.1),
('flachs','F',"Erzähl mir eine Stunde lang vom Flachs. Sonst nehm ich dich mit.",.45),
('excel','J',"Vom was? Ich kann nur Excel!|Vom was? Ich kann nur Eksel!",.25),
('still',None,'',1.7),
('gut','F',"Na gut. Dann erzähl mir von Excel.|Na gut. Dann erzähl mir von Eksel.",.35),
('ende','F',"Du hast noch neunundfünfzig Minuten.",.2)]
if sys.argv[1]=='tts': sprich(ZEILEN,nach=1.9);sys.exit()
JX,JY=400,1190
def raum(c,t,P,fl,h,m,sek,draussen=0,warm=1):
    """Büro: Wand, Fenster, Uhr, Pflanze"""
    W1=(.62,.36,.20) if warm else (.17,.27,.31);W2=(.30,.15,.11) if warm else (.045,.085,.12)
    g=C.RadialGradient(440,760,80,440,800,1150);g.add_color_stop_rgb(0,*[v*fl for v in W1]);g.add_color_stop_rgb(1,*W2);c.set_source(g);c.paint()
    def feld(hz):
        if draussen>0:
            hh,x,y={1:(95,640,hz+26),2:(210,640,hz+75),3:(560,655,hz+340)}[draussen];frau(c,x,y,hh,t,.15,lid=.3)
    fenster(c,110,470,770,1010,P,fl,feld);uhr(c,930,620,92,h,m,sek)
def tisch(c,t,auf=1,licht=1,welk=0,dampf=1,warm=1,nah=False):
    T1=(.20,.10,.075) if warm else (.06,.07,.10)
    c.set_source_rgb(*T1);c.rectangle(-300,JY-8,1700,900);c.fill();c.set_source_rgb(*[v*1.7 for v in T1]);c.rectangle(-300,JY-8,1700,12);c.fill()
    laptop(c,JX,JY+38,400,auf,licht)
    # Zettel auf dem Tisch
    for x,y,r_,w in((860,1330,.14,210),(250,1560,-.10,250),(700,1640,.06,230)):
        c.save();c.translate(x,y);c.rotate(r_);c.set_source_rgba(1,.96,.86,.50 if warm else .22);c.rectangle(-w/2,-w*.34,w,w*.68);c.fill();c.set_source_rgba(.1,.07,.1,.35);c.set_line_width(5)
        for k in range(4): c.move_to(-w*.4,-w*.2+k*w*.13);c.line_to(w*(.4-.16*(k%2)),-w*.2+k*w*.13);c.stroke()
        c.restore()
    # Tasse
    x,y=150,JY+44;c.set_source_rgb(.72,.24,.14);c.rectangle(x-40,y-84,80,84);c.fill();c.set_line_width(12);c.arc(x-46,y-44,22,1.4,4.9);c.stroke()
    if dampf:
        for k in range(3): c.set_source_rgba(1,.96,.88,.35);c.set_line_width(7);xx=x-20+k*20;c.move_to(xx,y-96);c.curve_to(xx+14*math.sin(t*3+k),y-122,xx-14*math.sin(t*3+k),y-140,xx+10*math.sin(t*2+k),y-168);c.stroke()
    # Brotdose, unberührt
    x=640;c.set_source_rgb(.30,.42,.30) if warm else c.set_source_rgb(.14,.24,.24);c.rectangle(x,y-62,150,62);c.fill();c.set_source_rgba(1,.95,.82,.85);c.rectangle(x+24,y-44,102,26);c.fill();c.select_font_face('Grenze',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(24);c.set_source_rgb(.1,.07,.07);c.move_to(x+46,y-23);c.show_text('Jonas')
    pflanze(c,985,JY+20,210,welk,t)
def szene(c,t,shot,q,a,b):
    fl=1+.012*math.sin(t*7.3);mj,mf=laut(t,'J'),laut(t,'F')
    def v(x,y): return min(1,max(0,(t-x)/(y-x)))
    if shot=='start': # sie kommt draußen immer näher, er merkt nichts
        d=1 if q<.42 else 2 if q<.80 else 3;zoom(c,420,900,1.0+.10*q);raum(c,t,P_TAG,fl,11,59,(30+t*6)%60 if t<5 else 59,d)
        jonas(c,JX,JY,470,t,.25*math.sin(t*5),.75,.30,mj,.3 if q<.3 else -.5,tipp=1);tisch(c,t)
    elif shot=='zwoelf':
        if q<.42: c.translate(-390,330);zoom(c,930,620,2.7+.5*q);raum(c,t,P_ZWOELF,fl,12,0,0,0,0)
        else:
            k=v(a+(b-a)*.42,b);zoom(c,480,900,1.1);raum(c,t,P_ZWOELF,fl,12,0,0,0,0);frau(c,815,1560+60*(1-ease(k*3)),960,t,.2,-.9,.35,.35)
            jonas(c,JX,JY,470,t,.9*ease((k-.55)*5),.75-.8*ease((k-.55)*5),.30-.25*ease((k-.55)*5),0,ease((k-.55)*5),tipp=0);tisch(c,t,1,1,ease(k*2),0,0)
    elif shot in('wand','flachs','gut'):
        zoom(c,600,900,1.10+.07*q);raum(c,t,P_ZWOELF,fl,12,0 if shot!='gut' else 1,0,0,0);arm=.2+(.9*ease(v(b-1.7,b-.9)) if shot=='flachs' else 0)
        frau(c,800,1560,960,t,arm,-.9,.2,.38 if shot!='gut' else .15,mf,neig=-.015)
        auf=1 if shot!='wand' else 1-ease(v(b-.75,b-.60))
        jonas(c,JX,JY,470,t,.9,-.35,.05,mj,1 if shot!='gut' else .4,tipp=0,schweiss=1 if shot=='flachs' else 0);tisch(c,t,auf if shot=='wand' else 0,auf if shot=='wand' else 0,1,0,0)
    elif shot in('wer','heute','excel'):
        z={'wer':1.75,'heute':1.9,'excel':2.0}[shot];zoom(c,JX+120,860,z+.10*q);c.translate(60,70);raum(c,t,P_ZWOELF,fl,12,0,0,0,0)
        jonas(c,JX,JY,470,t,.9,-.35,.0,mj,1,tipp=0,neig=.05*math.sin(t*2),schweiss=shot=='excel')
        tisch(c,t,0,0,1,0,0)
    elif shot in('ich','still'):
        g=C.RadialGradient(540,800,60,540,800,1150);g.add_color_stop_rgb(0,.30,.44,.46);g.add_color_stop_rgb(1,.04,.08,.12);c.set_source(g);c.paint();uhr(c,930,420,80,12,0,(t*6)%60 if shot=='still' else 0)
        bx=-.9 if shot=='ich' else (-.9 if q<.35 else .9 if q<.62 else 0);by=.25 if shot=='ich' else (-.5 if .35<=q<.62 else .1);frau(c,540,2560+20*q,1960-20*q,t,.2,bx if shot=='still' else -.3,by,.38 if shot=='ich' else .48,mf)
    elif shot=='feld': # Rückblende: früher auf dem Feld
        P=((1,.84,.48),(.88,.46,.18),(.34,.13,.07));zoom(c,600,1000,1.02+.10*q);meadow(c,P,t,fl,300,500);c.set_source_rgb(.36,.17,.06);grass(c,1120,3,150,60,150,(.50,.27,.09),.05*math.sin(t*1.5),5)
        frau(c,700,1500,820,t,1.25,-.8,.2,.3,mf);x=330-260*ease(q);hanna(c,x,1500,400,-.30,-1,((2.3+.3*math.sin(t*16),2.7),(1.3+.5*math.sin(t*16),2.1)),-.1,INK)
        grass(c,1560,5,90,90,230,(.16,.065,.035),.05*math.sin(t*1.5),8);grass(c,1800,8,60,160,330,INK,.05*math.sin(t*1.5),12)
        c.set_source_rgba(1,.9,.6,.10);c.paint()
    elif shot=='gross': # Großraumbüro: alle ducken sich
        z=1.22-.20*ease(q*1.6);zoom(c,540,980,z);g=C.LinearGradient(0,0,0,1920);g.add_color_stop_rgb(0,.10,.17,.21);g.add_color_stop_rgb(.45,.32,.45,.47);g.add_color_stop_rgb(1,.05,.08,.12);c.set_source(g);c.paint()
        for x in range(-100,1300,240): c.set_source_rgba(.95,1,.95,.75);c.rectangle(x,300,150,20);c.fill();glow(c,x+75,320,170,(.9,1,.95),.25)
        c.set_source_rgb(*CREAM);uhr(c,540,470,62,12,0)
        for r_ in range(4):
            yy=760+r_*205;s_=.55+.22*r_
            if r_==2: frau(c,540,1330,820,t,.35,.9*math.sin(t*1.8),.3,.34,mf)
            for k in range(-4,5):
                x=540+k*300*s_+(150*s_ if r_%2 else 0)
                if r_ in(1,2) and abs(x-540)<150: continue
                duck=ease(v(a+.35+.07*abs(k),a+.75+.07*abs(k)));hx=x;hy=yy-150*s_+62*s_*duck
                c.set_source_rgb(.05+.02*(3-r_),.06+.03*(3-r_),.09+.03*(3-r_));c.arc(hx,hy,36*s_,0,7);c.set_source_rgb(*[v*(.50+.13*r_) for v in (.72,.70,.62)]);c.fill();c.set_source_rgb(.05+.02*(3-r_),.06+.03*(3-r_),.09+.03*(3-r_));c.arc(hx,hy-6*s_,39*s_,3.25,6.17);c.curve_to(hx+20*s_,hy-28*s_,hx-20*s_,hy-28*s_,hx-38*s_,hy-10*s_);c.fill();c.move_to(hx-62*s_,yy+20);c.curve_to(hx-60*s_,hy+40*s_,hx+60*s_,hy+40*s_,hx+62*s_,yy+20);c.fill()
                for q_ in(-1,1): auge(c,hx+q_*14*s_,hy-10*s_,11*s_,max(-1,min(1,(540-hx)/300)),.1,0)
                laptop(c,x,yy+8,150*s_,1,.7,(.05+.02*(3-r_),.06+.03*(3-r_),.09+.03*(3-r_)));c.set_source_rgb(.055+.02*(3-r_),.06+.03*(3-r_),.085+.03*(3-r_));c.rectangle(x-122*s_,yy+8,244*s_,26*s_);c.fill();c.rectangle(x-112*s_,yy+8,14*s_,150*s_);c.rectangle(x+98*s_,yy+8,14*s_,150*s_);c.fill()
    elif shot=='ende':
        z=1.0+.05*q;zoom(c,540,900,z);raum(c,t,P_ZWOELF,fl,12,1,(t*6)%60,0,0);frau(c,800,1560,960,t,.2,-.9,.2,.30,mf);jonas(c,JX,JY,470,t,.2*math.sin(t*6),-.2,.0,0,1,tipp=0,schweiss=1);tisch(c,t,0,0,1,0,0)
def frame(t):
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s);c.set_line_cap(C.LINE_CAP_ROUND)
    n=next((k for k,x in enumerate(SHOTS) if t<x[2]),len(SHOTS)-1);shot,a,b=SHOTS[n];c.save();szene(c,t,shot,(t-a)/(b-a),a,b);c.restore();c.identity_matrix();c.set_source_surface(OV,0,0);c.paint()
    if n==0 or shot=='zwoelf': pov(c,'POV: Du machst','keine Mittagspause.')
    elif shot=='ende' and t>b-1.9: pov(c,'Frau Mittag','Teil 2 kommt morgen',al=ease((t-b+1.9)/.3))
    else: text(c,'Frau Mittag  ·  Teil 1',230,50)
    untertitel(c,t);s.flush();return s
exec(src[src.index('def rgb'):])
