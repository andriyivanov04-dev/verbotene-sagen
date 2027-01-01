# Geräusche Frau Mittag 1: Büro, Tippen, Uhr, Glocke, Stille, kleine Pointen-Töne
s=open('a2.py').read();exec(s[:s.index('S1,S2')])
s4=open('a4.py').read();exec(s4[s4.index('def ns'):s4.index('# Wind')])
SH={x[0]:x[1:] for x in T['shots']};A=lambda k:SH[k][0];B=lambda k:SH[k][1]
def pizz(f,a,l=.5):
    q=np.arange(int(l*sr))/sr;return a*(np.sin(6.283*f*q)+.5*np.sin(6.283*2*f*q)*np.exp(-q*8)+.25*np.sin(6.283*3*f*q)*np.exp(-q*14))*np.exp(-q*9)*np.minimum(1,q*600)
def klick(a,k=5,l=.03): x=ns(l,k);return a*x*np.exp(-np.arange(len(x))/sr*160)*3
def satz(w): return cap(w)
N0=A('zwoelf')
# Büro: Lüftung und fernes Gemurmel, bei zwölf weg
m+=.05*lp(R.randn(N),90)*env([(0,1),(N0,1),(N0+.05,.15),(D,.15)])
x=.02
while x<N0-.05: add(x,klick(R.uniform(.05,.12)));x+=R.choice((.07,.09,.11,.13,.3),p=(.3,.25,.2,.15,.1))
for x in np.arange(.0,N0,1.0): add(x,klick(.10,3,.02))
# leise Bass-Zupfer, damit sofort Stimmung da ist
for k,f in enumerate((110,0,131,0,110,0,98,104)):
    if f and .05+k*.42<N0: add(.05+k*.42,pizz(f,.10))
add(A('start')+.42*(N0-A('start')),pizz(330,.05));add(A('start')+.80*(N0-A('start')),pizz(311,.08)) # sie ist näher
# Zwölf
add(N0,bell(.20,4));add(N0+1.0,bell(.12,3.5))
dr=sum(np.sin(6.283*f*t+p)*g for f,p,g in((49,0,1),(49.6,1,.9),(73.5,2,.5),(103.8,1,.13)))
f0,f1=SH['feld'];m+=.045*dr*env([(0,0),(N0,0),(N0+.3,1.2),(f0-.02,.7),(f0,.1),(f1,.1),(f1+.1,.7),(A('still')-.05,.8),(A('still'),.1),(A('gut'),.5),(D-.6,1.1),(D,0)])
x=ns(.5,20);add(N0+.80,.22*x*np.hanning(len(x))*2)
# Laptop klappt zu
add(B('wand')-.64,klick(.5,14,.12));add(B('wand')-.64,pizz(82,.25,.3))
# Rückblende: Wind, Grillen
g0=np.clip((t-f0)*8,0,1)*np.clip((f1-t)*8,0,1)
m+=.11*lp(R.randn(N),60)*(1+.5*np.sin(t*2))*g0+.016*np.sin(6.283*4300*t)*np.clip(np.sin(6.283*31*t),0,1)*g0
add(f0+.5,ping(1760,.06,1.2)) # Sichel
# Pointen
e=satz('Jetzt mach ich')[1];add(e+.12,pizz(196,.16));add(e+.34,pizz(147,.18))
for k in range(5): add(satz('Jetzt mach ich')[0]+.35+k*.09,klick(.10,18,.08))
add(satz('Erzähl mir')[1]-.9,ping(1568,.07,1.6))
add(satz('Vom was')[1]+.05,pizz(233,.12))
a=A('still');
for x in np.arange(a+.1,B('still'),.5): add(x,klick(.22,3,.025)) # nur die Uhr tickt
e=satz('Na gut')[1];add(e+.05,pizz(220,.12));add(e+.25,pizz(262,.12))
for x in np.arange(A('ende'),D-.2,.5): add(x,klick(.16,3,.025))
e=satz('Du hast noch')[1]
for k,f in enumerate((110,131,156,147)): add(e+.1+k*.28,pizz(f,.17))
add(e+1.25,bell(.06,2.2))
ve=lp(abs(v),int(.35*sr));ve/=ve.max();m=np.tanh(m*.8)*(1-.5*np.clip(ve*2.5,0,1))
db=lambda i:20*np.log10(np.sqrt(((v*.85)[i]**2).mean())/np.sqrt((m[i]**2).mean()))
pt=[(0,1)]
for a_,b_,s_ in C:
    i=slice(int(a_*sr),int(b_*sr));g=min(1,10**((db(i)-12)/20));print(round(db(i),1),'dB',s_);pt+=[(max(pt[-1][0],a_-.1),1),(a_,g),(b_,g),(b_+.12,1)]
m*=env(pt)
z=s[s.index('echo=np.zeros'):];z=z[:z.index('i=slice')]+z[z.index("w=wave.open('mix"):];exec(z)
