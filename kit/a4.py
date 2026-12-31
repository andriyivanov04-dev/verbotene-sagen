# Geräusche Folge 4: Frost, Glocke, Hofhund, Jagdhorn, Galopp in der Luft, Stille, Jahreszeiten, Hemd
s=open('a2.py').read();exec(s[:s.index('S1,S2')])
S1,S2,S3,S4,S5=[x[0] for x in SC[1:]]
cs=lambda x:cap(x)[0]
TB=cs('Sonst');MI=cs('Um Mitter');ZU=cs('Hörner');WJ=cs('Die Wilde');LI=cs('Marthe wirft');LP=cs('Das letzte');KR=cs('Es hat');DA=cs('Und auf dem');WI=cs('Dann ist wie')-.25;HE=cs('Nur ist')-.2;GR=cs('Es ist ein');WA=cs('Und am Wald')-.35;VO=cs('Von der')-.25;E=cs('Was hängt')-.2
def ns(l,k=0):
    x=R.randn(int(l*sr));return lp(x,k) if k else x
def ping(f,a,l=2.2):
    q=np.arange(int(l*sr))/sr;return a*np.minimum(1,q*200)*(np.sin(6.283*f*q)+.5*np.sin(6.283*f*2.76*q)*np.exp(-q*2)+.25*np.sin(6.283*f*5.4*q)*np.exp(-q*5))*np.exp(-q*2.2)
def bell(a,l=3.6):
    q=np.arange(int(l*sr))/sr;return a*np.minimum(1,q*300)*sum(g*np.sin(6.283*196*r*q)*np.exp(-q*d) for r,g,d in((.5,.6,.7),(1,1,1.0),(1.19,.6,1.3),(1.5,.4,1.6),(2,.7,1.9),(2.74,.3,3),(4.1,.2,5)))
def hoof(a,f=74):
    q=np.arange(int(.16*sr))/sr;return a*(np.sin(6.283*(f*q+.9*(1-np.exp(-q*50))))*np.exp(-q*30)+.35*lp(R.randn(len(q)),14)*np.exp(-q*45)*2)
def horn(f,l,a):
    q=np.arange(int(l*sr))/sr;ff=f*(1-.09*np.exp(-q*9)+.004*np.sin(6.283*5*q));p=6.283*np.cumsum(ff)/sr;e=np.minimum(1,q*7)*np.clip((l-q)*2.2,0,1);return a*e*sum(np.sin(p*k)*g*(.5+.5*e)**k for k,g in((1,1),(2,.75),(3,.5),(4,.3),(5,.18),(6,.1)))
def bark(a,f=330):
    q=np.arange(int(.2*sr))/sr;p=6.283*np.cumsum(f*(1+.7*np.exp(-((q-.05)/.04)**2)))/sr;x=np.sign(np.sin(p))*.35+np.sin(p)*.6+.5*lp(R.randn(len(q)),7)*2;return a*lp(x,18)*np.sin(np.pi*np.clip(q/.2,0,1))**.7
def bay(a,f):
    l=R.uniform(.5,.8);q=np.arange(int(l*sr))/sr;p=6.283*np.cumsum(f*(1+.22*np.sin(np.pi*q/l)))/sr;return a*(np.sin(p)+.5*np.sin(2*p)+.25*np.sin(3*p))*np.sin(np.pi*q/l)
def flap(at,n,a):
    for k in range(n): x=ns(.17,14);add(at+k*.19+R.uniform(0,.04),a*x*np.hanning(len(x))*2)
def galopp(a,b,g):
    x=a
    while x<b:
        u=np.sin(np.pi*np.clip((x-a)/(b-a),0,1))**.6
        for d_,h in((0,.26),(.11,.20),(.22,.32)): add(x+d_,hoof(g*h*u,R.uniform(62,90)))
        x+=6.283/11
# Wind
wi=lp(R.randn(N),70)*(1+.5*np.sin(t*.8)+.35*np.sin(t*1.9))
hz=lp(R.randn(N),220)*2.2*(1+.6*np.sin(t*2.3))
m+=.13*wi*env([(0,1),(TB+.4,2.2),(S1,.6),(MI,.6),(S2-.9,.15),(S2,.8),(ZU,1.7),(LI,2.1),(LP,1.2),(KR,.35),(S3,.4),(S4,.5),(WI,.9),(HE,.6),(WA,.7),(S5,1.9),(VO,1.1),(E,.9),(D,1)])
m+=.10*hz*env([(0,.5),(S1,.1),(S2,.5),(ZU,1.3),(LP,1),(KR,.2),(S3,0),(S5-.2,.1),(S5,1.2),(VO,.5),(E,.4),(D,.3)])
dr=sum(np.sin(6.283*f*t+p)*g for f,p,g in((49,0,1),(49.6,1,.9),(73.5,2,.5),(98.4,0,.3),(103.8,1,.13)))
m+=.05*dr*env([(0,1),(4,1),(S1,.3),(MI,.4),(S2-.8,1.4),(ZU,1.4),(LI,1.8),(KR-.2,2.2),(KR+.1,.5),(S3,.3),(DA,.9),(S4,.2),(WI,.6),(HE,1.5),(GR,1.7),(WA-.1,2.2),(WA,.8),(S5-.2,2.2),(S5,1.2),(VO,.7),(E,.8),(D-1,1.1),(D,0)])
galopp(.05,2.7,.75);flap(.1,9,.05);flap(TB+.2,9,.16)
x=ns(1.1,24);add(TB+1.0,.4*x*np.hanning(len(x))*2)
# Lichter im Dorf, Laken, Hund, Glocke
add(S1+.2,ping(784,.035));flap(cs('Sie hängt')+.6,6,.10)
for k in range(3): add(cs('Marthe lacht')+.0+k*.0,ping(1,0,.1))
e=cap('Um Mitter')[1]-.45;x=MI-.1
while x<e: 
    add(x,bark(.20));x+=R.choice((.30,.34,.62))
for k in range(2): add(MI-.1+k*1.9,bell(.085))
add(e+.55,bell(.11))
# Jagd
add(S2+.15,horn(110,2.0,.075));add(ZU-.1,horn(147,1.3,.11));add(ZU+1.2,horn(110,1.6,.10));add(WJ-.2,horn(147,2.1,.15));add(WJ-.2,horn(98,2.1,.10))
galopp(ZU-.4,LP-.1,1.1);galopp(ZU-.2,LP-.3,.8)
for k in range(14): add(ZU+.4+k*.36+R.uniform(0,.15),bay(R.uniform(.018,.04),R.uniform(380,620)))
flap(LI-.1,8,.18)
x=ns(.5,16);add(LI+.7,.3*x*np.hanning(len(x))*2)
for k in range(5): add(LP+.1+k*.62,hoof(.42,58));add(LP+.24+k*.62,hoof(.30,64)) # langsames, schweres letztes Pferd
def schnaub(a):
    l=.75;q=np.arange(int(l*sr))/sr;return a*ns(l,9)*(1+.7*np.sin(6.283*26*q))*np.sin(np.pi*(q/l)**.6)**2*2
add(KR+1.5,schnaub(.16))
# Morgen
add(S3+.1,ping(587,.035,3))
for k in range(10): add(DA+.0+.25+k*.17,hoof(.10,110))
add(DA+1.95,ping(440,.045,3))
for k,f in enumerate((659,587,494)): add(S4+.05+k*.92,ping(f,.05,2.4))
for k in range(7): # Vögel im Frühling
    q=np.arange(int(.09*sr))/sr;add(S4+.1+k*.13,.018*np.sin(6.283*(2900*q+5200*q*q*(1 if k%2 else -1)))*np.hanning(len(q)))
# wieder Silvester
add(WI,bell(.06));flap(cs('Und das Laken'),4,.06)
for k in range(12): # Herzschlag
    z=HE+.1+k*.72
    if z<WA-.2: add(z,hoof(.16+.012*k,46));add(z+.19,hoof(.10+.01*k,42))
add(HE,ping(311,.05,3));add(GR+1.0,ping(294,.055,3));add(WA+.9,schnaub(.15));add(cap('Und am Wald')[1]+.1,horn(98,1.7,.10))
add(S5-.1,horn(147,1.8,.09));galopp(S5-.3,VO+.8,1.0);galopp(VO,E,.35)
for k in range(5): add(VO+k*.45,bay(.012,R.uniform(380,600)))
flap(E+.2,10,.06);galopp(E+.6,D-.2,.55);add(D-1.9,horn(98,1.6,.05))
ve=lp(abs(v),int(.35*sr));ve/=ve.max();m=np.tanh(m*.8)*(1-.5*np.clip(ve*2.5,0,1))
# jeder Satz mindestens 10 dB über den Geräuschen
db=lambda i:20*np.log10(np.sqrt(((v*.85)[i]**2).mean())/np.sqrt((m[i]**2).mean()))
pt=[(0,1)]
for a_,b_,s_ in C:
    g=min(1,10**((db(slice(int(a_*sr),int(b_*sr)))-10)/20));pt+=[(max(pt[-1][0],a_-.18),1),(a_,g),(b_,g),(b_+.2,1)]
m*=env(pt)
exec(s[s.index('echo=np.zeros'):])
for a_,b_,s_ in C:
    i=slice(int(a_*sr),int(b_*sr));print(round(20*np.log10(np.sqrt(((v*.85)[i]**2).mean())/np.sqrt((m[i]**2).mean())),1),'dB',s_)
