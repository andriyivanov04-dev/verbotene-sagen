# Serie "Frau Mittag": gemeinsame Bausteine (Stimmen, Figuren, Büro, Untertitel). Eine Folge = eNN.py mit ZEILEN + szene(c,t,shot,q).
import wave,json,numpy as np,glob,re,sys
VO={'J':('voice',1.02,.95),'F':('voice-kerstin-low',1.16,1.0)} # Jonas, Frau Mittag: Ordner, Tempo, Lautstärke
def lade(d):
    """Piper-Stimme laden; fehlt das Zeichen für ç (ich-Laut), wird es richtig zusammengesetzt"""
    from piper import PiperVoice
    g=glob.glob(d+'/*.onnx')[0];v=PiperVoice.load(g,config_path=g+'.json')
    if '\u0327' not in v.config.phoneme_id_map:
        o=v.phonemize
        def ph(s):
            R=[]
            for z in o(s):
                q=[]
                for p in z:
                    if p=='\u0327' and q and q[-1]=='c': q[-1]='ç'
                    else: q.append(p)
                R.append(q)
            return R
        v.phonemize=ph
    return v
_asr=None
def verstanden(x,sr,soll):
    """Spracherkennung: wie gut versteht man den Satz (0..1)? Zahlwörter können als Ziffern kommen"""
    global _asr;import difflib
    if _asr is None:
        import sherpa_onnx;_asr=sherpa_onnx.OfflineRecognizer.from_whisper(encoder='asr/small-encoder.int8.onnx',decoder='asr/small-decoder.int8.onnx',tokens='asr/small-tokens.txt',language='de',num_threads=2)
    y=np.interp(np.arange(int(len(x)*16000/sr))/16000,np.arange(len(x))/sr,x/abs(x).max()*.9).astype(np.float32);z=np.zeros(5000,np.float32);st=_asr.create_stream();st.accept_waveform(16000,np.concatenate([z,y,z]));_asr.decode_stream(st);h=st.result.text
    def n(q):
        q=q.lower()
        for a,b in(('59','neunundfünfzig'),('12','zwölf'),(' 1 ',' eins '),('hab ','habe '),('mach ','mache '),('nehm ','nehme ')): q=q.replace(a,b)
        return re.sub('[^a-zäöüß]','',q)
    return difflib.SequenceMatcher(None,n(soll),n(h)).ratio(),h
def sprich(Z,vor=.12,nach=1.2):
    """Z = [(shot, wer, text, pause danach)]; wer=None: stumme Einstellung, Länge = pause"""
    from piper import SynthesisConfig
    V={};sr=22050;out=[np.zeros(int(vor*sr),np.float32)];t=vor;caps=[];shots=[]
    for shot,wer,s,p in Z:
        a0=t
        if wer:
            s,aus=(s.split('|')+[s])[:2] # 'Anzeige|Aussprache'
            d,ls,lau=VO[wer]
            if d not in V: V[d]=lade(d)
            v=V[d];r=v.config.sample_rate;best=None
            for k in range(6):
                x=np.concatenate([c.audio_float_array for c in v.synthesize(aus,SynthesisConfig(length_scale=ls,noise_scale=.35+.08*k))]).astype(np.float32);g,h=verstanden(x,r,s)
                if best is None or g>best[0]+.01: best=(g,h,x)
            a=best[2];print(f'{best[0]:.2f}',s,'=>',best[1])
            if r!=sr: a=np.interp(np.arange(int(len(a)*sr/r))/sr,np.arange(len(a))/r,a).astype(np.float32)
            k=np.where(abs(a)>.02)[0];a=a[max(0,k[0]-400):k[-1]+1200];a=a/np.sqrt((a**2).mean())*.13*lau;a=np.tanh(a*1.1)
            caps.append([t,t+len(a)/sr,s,wer]);out.append(a);t+=len(a)/sr
        out.append(np.zeros(int(p*sr),np.float32));t+=p
        if shots and shots[-1][0]==shot: shots[-1][2]=t
        else: shots.append([shot,a0,t])
    out.append(np.zeros(int(nach*sr),np.float32));t+=nach;shots[-1][2]=t;shots[0][1]=0
    a=np.concatenate(out);a=a/abs(a).max()*.9;w=wave.open('voice.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((a*32767).astype('<i2').tobytes());w.close()
    json.dump(dict(caps=[c[:3] for c in caps],wer=[c[3] for c in caps],scenes=[x[1:] for x in shots],shots=shots,dur=t,sr=sr),open('t.json','w'))
    for c in caps: print(round(c[0],1),c[3],c[2])
    print('Länge',round(t,1))
if len(sys.argv)>1 and sys.argv[1]!='tts':
    r4=open('r4.py').read();exec(r4[:r4.index("c1=cp")])
    exec(src[src.index('def sickle'):src.index('def village')])
    SHOTS=T['shots'];WER=T['wer']
    _w=wave.open('voice.wav');_v=np.abs(np.frombuffer(_w.readframes(1<<30),'<i2')/32768.);_h=_w.getframerate()//30;AMP=np.array([_v[k:k+_h].mean() for k in range(0,len(_v),_h)])/.12
    def laut(t,wer):
        """Mundöffnung 0..1 für die Figur, die gerade spricht"""
        for (a,b,_),w in zip(CAP,WER):
            if w==wer and a<=t<b: return float(min(1,AMP[min(len(AMP)-1,int(t*30))]))
        return 0.
    P_TAG=((1,.90,.60),(.95,.66,.28),(.46,.24,.12))      # Büro am Vormittag
    P_ZWOELF=((.93,.97,.90),(.42,.58,.58),(.07,.13,.19)) # zwölf Uhr, ihre Stunde
    JCOL=(.085,.06,.07);HAUT=(.90,.70,.50)
    def auge(c,x,y,r,bx,by,lid=0,col=CREAM,lidcol=(.18,.13,.14)):
        """helles Auge mit Pupille, lid 0 offen .. 1 zu"""
        c.save();c.arc(x,y,r,0,7);c.clip();c.set_source_rgb(*col);c.paint();c.arc(x+bx*r*.45,y+by*r*.45,r*.36,0,7);c.set_source_rgb(.05,.04,.06);c.fill();c.rectangle(x-r,y-r,2*r,2*r*lid);c.set_source_rgb(*lidcol);c.fill();c.restore()
    def jonas(c,x,y,s,t,bx=0,by=.25,lid=.25,mund=0,braue=0,arme=True,neig=0,schweiss=0,tipp=1):
        """Jonas frontal am Schreibtisch: Wuschelhaar, runde Brille, Krawatte. (x,y)=Tischkante, s=Höhe über dem Tisch"""
        c.save();c.translate(x,y);c.scale(s,s);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgb(*JCOL)
        b=.006*math.sin(t*2.2);c.translate(0,b)
        c.move_to(-.44,.2);c.curve_to(-.46,-.16,-.40,-.34,-.24,-.38);c.curve_to(-.14,-.40,-.09,-.42,-.08,-.48);c.line_to(.08,-.48);c.curve_to(.09,-.42,.14,-.40,.24,-.38);c.curve_to(.40,-.34,.46,-.16,.44,.2);c.close_path();c.fill()
        c.set_source_rgb(*[v*.82 for v in HAUT]);c.move_to(-.075,-.50);c.line_to(.075,-.50);c.line_to(.08,-.41);c.line_to(0,-.29);c.line_to(-.08,-.41);c.close_path();c.fill()
        c.set_source_rgba(1,.95,.82,.9);c.move_to(-.10,-.415);c.line_to(0,-.30);c.line_to(-.055,-.245);c.close_path();c.fill();c.move_to(.10,-.415);c.line_to(0,-.30);c.line_to(.055,-.245);c.close_path();c.fill()
        c.set_source_rgb(.72,.24,.14);c.move_to(-.03,-.305);c.line_to(.03,-.305);c.line_to(.02,-.26);c.line_to(.045,-.04);c.line_to(0,.02);c.line_to(-.045,-.04);c.line_to(-.02,-.26);c.close_path();c.fill()
        c.save();c.translate(0,-.50);c.rotate(neig);c.set_source_rgb(*HAUT)
        c.move_to(-.155,-.20);c.curve_to(-.165,-.02,-.10,.09,0,.095);c.curve_to(.10,.09,.165,-.02,.155,-.20);c.curve_to(.15,-.36,-.15,-.36,-.155,-.20);c.fill_preserve();c.set_source_rgb(*JCOL);c.set_line_width(.010);c.stroke();c.set_source_rgb(*HAUT)
        for q in(-1,1): c.save();c.translate(q*.165,-.135);c.scale(.026,.045);c.arc(0,0,1,0,7);c.restore();c.fill_preserve();c.set_source_rgb(*JCOL);c.set_line_width(.010);c.stroke();c.set_source_rgb(*HAUT)
        c.set_source_rgb(*JCOL);r=R0(12) # Haare
        c.move_to(-.17,-.17)
        for k in range(13):
            a=math.pi*(1-k/12);R_=.215+(.045 if k%2 else -.005)+.012*r.random();c.line_to(math.cos(a)*R_*.86,-.19-math.sin(a)*R_*.92)
        c.line_to(.17,-.17);c.curve_to(.13,-.27,.05,-.24,0,-.27);c.curve_to(-.06,-.23,-.13,-.27,-.17,-.17);c.fill()
        bl=1 if (t%3.7)<.12 else lid
        for q in(-1,1):
            auge(c,q*.068,-.135,.055,bx,by,bl,CREAM,(.78,.57,.40));c.arc(q*.068,-.135,.060,0,7);c.set_source_rgb(.72,.24,.14);c.set_line_width(.013);c.stroke()
            c.set_source_rgb(*JCOL);c.set_line_width(.016);c.move_to(q*.030,-.222-.02*braue+.01*(braue<0));c.line_to(q*.105,-.218-.028*max(0,braue));c.stroke()
        c.set_source_rgb(.72,.24,.14);c.set_line_width(.012);c.move_to(-.012,-.14);c.curve_to(-.006,-.15,.006,-.15,.012,-.14);c.stroke()
        c.save();c.translate(.0,.015);c.scale(.035+.012*mund,.006+.034*mund);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(.34,.10,.09);c.fill()
        if schweiss:
            f=(t*.6)%1;c.move_to(.135,-.27+.16*f);c.curve_to(.165,-.22+.16*f,.155,-.20+.16*f,.135,-.20+.16*f);c.curve_to(.115,-.20+.16*f,.105,-.22+.16*f,.135,-.27+.16*f);c.set_source_rgba(.75,.95,1,.95*schweiss);c.fill()
        c.restore()
        if arme:
            c.set_source_rgb(.055,.04,.05)
            for q in(-1,1):
                d=.012*tipp*math.sin(t*23+q*1.4);c.set_line_width(.12);c.move_to(q*.38,-.18);c.line_to(q*.43,.02);c.stroke();c.set_line_width(.085);c.move_to(q*.43,.02);c.line_to(q*.20,.03+d);c.stroke()
        c.restore()
    def laptop(c,x,y,w,auf=1,licht=1,col=(.11,.10,.14)):
        """Rückseite, auf 1..0 klappt zu"""
        h=w*.62*max(.03,auf)
        if licht*auf>.05: glow(c,x,y-h*.6,w*.95,(.80,.93,1),.38*licht*auf)
        c.set_source_rgb(*col);c.move_to(x-w*.48,y);c.line_to(x-w*.46,y-h+12);c.curve_to(x-w*.46,y-h,x-w*.44,y-h,x-w*.42,y-h);c.line_to(x+w*.42,y-h);c.curve_to(x+w*.44,y-h,x+w*.46,y-h,x+w*.46,y-h+12);c.line_to(x+w*.48,y);c.close_path();c.fill_preserve();c.set_source_rgba(.85,.95,1,.55*licht);c.set_line_width(4);c.stroke()
        if auf>.3: c.save();c.translate(x,y-h*.52);c.scale(1,auf);c.arc(0,0,w*.055,0,7);c.restore();c.set_source_rgba(.9,.95,1,.5);c.fill()
        c.set_source_rgb(*[v*.7 for v in col]);c.rectangle(x-w*.55,y-6,w*1.1,16);c.fill()
    def uhr(c,x,y,r,h,m,s=None,voll=1,col=(.12,.08,.09)):
        c.arc(x,y,r*1.12,0,7);c.set_source_rgb(*col);c.fill();c.arc(x,y,r,0,7);c.set_source_rgb(*CREAM);c.fill();c.set_source_rgb(*col)
        for k in range(12): a=k*math.pi/6;c.set_line_width(r*(.07 if k%3 else .11));c.move_to(x+math.sin(a)*r*.80,y-math.cos(a)*r*.80);c.line_to(x+math.sin(a)*r*.90,y-math.cos(a)*r*.90);c.stroke()
        for a,l,w in(((h+m/60)*math.pi/6,.50,.10),(m*math.pi/30,.74,.07)): c.set_line_width(r*w);c.move_to(x,y);c.line_to(x+math.sin(a)*r*l,y-math.cos(a)*r*l);c.stroke()
        if s is not None: a=s*math.pi/30;c.set_source_rgb(.75,.2,.12);c.set_line_width(r*.03);c.move_to(x-math.sin(a)*r*.15,y+math.cos(a)*r*.15);c.line_to(x+math.sin(a)*r*.82,y-math.cos(a)*r*.82);c.stroke();c.arc(x,y,r*.05,0,7);c.fill()
    def frau(c,x,y,h,t,arm=.2,bx=0,by=0,lid=.38,mund=0,halo=1,schild=False,neig=0):
        """Frau Mittag: ausgeschnittenes Licht, große Haube, trockener Blick. Sichel in der linken Hand"""
        c.save();c.translate(x,y);c.rotate(neig+.006*math.sin(t*1.3));lady(c,0,0,h,arm,halo)
        c.translate(0,-.868*h)
        c.save();c.scale(.047*h,.072*h);c.arc(0,-.08,1,0,7);c.restore();g=C.LinearGradient(0,-.075*h,0,.065*h);g.add_color_stop_rgb(0,.10,.13,.38);g.add_color_stop_rgb(1,.05,.38,.44);c.set_source(g);c.fill_preserve();c.set_source_rgb(*EDGE);c.set_line_width(.005*h);c.stroke()
        r=R0(6)
        for k in range(16):
            an,rr=r.uniform(0,6.28),r.random()**.5;c.arc(math.cos(an)*rr*.038*h,-.006*h+math.sin(an)*rr*.058*h,.0011*h*r.uniform(.7,1.7),0,7);c.set_source_rgba(1,1,.9,.45+.4*math.sin(t*2+k));c.fill()
        bl=1 if (t%4.3)<.13 else (0 if isinstance(lid,tuple) else min(.8,lid+.22*mund))
        for q in(-1,1):
            # lid darf (links, rechts) sein; ab .95 schläft das Auge: heller Lidstrich
            l=lid[(q+1)//2] if isinstance(lid,tuple) else None
            bq=bl if l is None and lid<.95 else (lid if l is None else l)
            auge(c,q*.0195*h,-.004*h,.0145*h,bx,by,min(1,bq),(1,.97,.80),(.06,.17,.36))
            if bq>=.95: c.set_source_rgb(1,.97,.80);c.set_line_width(.0035*h);c.new_path();c.arc(q*.0195*h,-.010*h,.0135*h,.35,2.79);c.stroke()
        if schild:
            c.translate(.052*h,.195*h);c.rotate(.05);c.set_source_rgb(.72,.24,.14);c.rectangle(-.045*h,-.016*h,.09*h,.034*h);c.fill();c.select_font_face('Grenze',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(.022*h);c.set_source_rgb(*CREAM);e=c.text_extents('Fr. Mittag');c.move_to(-e[2]/2,.007*h);c.show_text('Fr. Mittag')
        c.restore()
    def pflanze(c,x,y,s,welk,t,col=(.07,.12,.08)):
        c.set_source_rgb(.10,.06,.06);c.move_to(x-s*.2,y-s*.34);c.line_to(x+s*.2,y-s*.34);c.line_to(x+s*.15,y);c.line_to(x-s*.15,y);c.close_path();c.fill();c.set_source_rgb(*col)
        for k in range(7):
            a=(k-3)*.34;L=s*(.95-.08*abs(k-3));tx=x+math.sin(a)*L*(1+.25*welk);ty=y-s*.34-math.cos(a)*L*(1-1.15*welk)+.0;mx,my=x+math.sin(a)*L*.5,y-s*.34-L*.62*(1-.35*welk);w=s*.07
            c.move_to(x-4,y-s*.32);c.curve_to(mx-w,my,mx-w,my,tx+2*math.sin(t*2+k),ty);c.curve_to(mx+w,my,mx+w,my,x+4,y-s*.32);c.fill()
    def fenster(c,x0,y0,x1,y1,P,fl,feld,rahmen=(.15,.09,.09)):
        """Fenster mit Feld und Mittagssonne; feld() zeichnet draußen"""
        c.save();c.rectangle(x0,y0,x1-x0,y1-y0);c.clip();back(c,P,(x0+x1)/2+90,y0+110,120,fl);sun(c,(x0+x1)/2+90,y0+110,58,P)
        hz=y0+(y1-y0)*.62;c.set_source_rgb(*[a*.62+.05 for a in P[1]]);c.rectangle(x0,hz,x1-x0,y1-hz);c.fill();r=R0(4)
        feld(hz)
        for k in range(190): x=r.uniform(x0,x1);yy=r.uniform(hz+6,y1+30);L=12+(yy-hz)*.22;ku=.35+.25*r.random();c.set_source_rgba(*[a*ku for a in P[1]],1);c.set_line_width(2+L*.05);c.move_to(x,yy);c.line_to(x+r.uniform(-4,4),yy-L);c.stroke()
        c.restore();c.set_source_rgb(*rahmen);c.set_line_width(22);c.rectangle(x0,y0,x1-x0,y1-y0);c.stroke();c.set_line_width(12);c.move_to((x0+x1)/2,y0);c.line_to((x0+x1)/2,y1);c.stroke();c.rectangle(x0-26,y1,x1-x0+52,20);c.fill()
    def pov(c,z1,z2=None,y=250,al=1):
        """großer Satz oben, sofort lesbar"""
        for k,s in enumerate([z for z in(z1,z2) if z]):
            c.select_font_face('Grenze',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(82);e=c.text_extents(s);w=e[2]+56;yy=y+k*104;x=520-w/2
            c.set_source_rgba(1,.975,.89,.97*al);c.rectangle(x,yy-74,w,104);c.fill();c.move_to(520-e[2]/2-e[0],yy+2);c.set_source_rgba(.07,.045,.06,al);c.show_text(s)
    FARBE={'J':(1,.95,.82),'F':(.72,1,.90)}
    def untertitel(c,t,y=1440):
        for x0,x1,s_ in chunks:
            if x0<=t<x1:
                w=next((w for (a,b,_),w in zip(CAP[::-1],WER[::-1]) if t>=a-.01),WER[0]);text(c,s_,y,86 if len(s_)<22 else 74,sw=15,col=FARBE[w])
