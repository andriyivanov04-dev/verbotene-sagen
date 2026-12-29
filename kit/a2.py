import numpy as np,wave,json
T=json.load(open('t.json'));C=T['caps'];SC=T['scenes'];cap=lambda s:next(c for c in C if c[2].startswith(s))
sr=44100;D=T['dur'];N=int(D*sr);t=np.arange(N)/sr;R=np.random.RandomState(2)
w=wave.open('voice.wav');v=np.frombuffer(w.readframes(1<<30),'<i2')/32768;v=np.interp(t*w.getframerate(),np.arange(len(v)),v)
def lp(x,k): return np.convolve(x,np.hanning(k)/np.hanning(k).sum(),'same')
def env(p): return np.interp(t,[a for a,_ in p],[b for _,b in p])
m=np.zeros(N)
def add(at,s):
    i=int(at*sr);s=s[:max(0,N-i)];m[i:i+len(s)]+=s
S1,S2,S3,S4,S5=[x[0] for x in SC[1:]]
und=cap('Unter dem Kahn')[0]-.25;kn=cap('Da klopft')[1];end=cap('In der Lausitz')[0]-.2
# Markt: Stimmengewirr als gefiltertes Rauschen, keine Wörter
mur=np.zeros(N)
for k in range(7):
    f=R.uniform(140,420);e=np.clip(lp(R.randn(N//441+1),23),0,None);e/=e.max();mur+=np.interp(t,np.arange(len(e))/100,e)*lp(R.randn(N),int(sr/f/2))*1.0
m+=.10*mur*env([(0,1),(S2-.6,1),(S2,0),(D,0)])
# Wasser/Wind
wat=lp(R.randn(N),40)*(1+.5*np.sin(t*1.7)+.35*np.sin(t*2.9))
m+=.10*wat*env([(0,0),(S2-.1,0),(S2+.3,1),(und,1),(und+.3,.25),(S3,.15),(S5-.1,.12),(S5,.25),(end,.3),(end+.4,1),(D,1)])
dr=sum(np.sin(6.283*f*t+p)*g for f,p,g in((49,0,1),(49.6,1,.9),(73.5,2,.5),(98.4,0,.3),(103.8,1,.13)))
m+=.05*dr*env([(0,.9),(4,.6),(S1,.3),(S2,.7),(und,1.5),(S3,.9),(kn-.3,1.2),(kn,.15),(kn+2.3,.3),(S4,.4),(cap('Nur der')[0],1.1),(S5-.6,2.1),(S5-.05,2.3),(S5,.35),(end,.8),(D-1,1.1),(D,0)])
def drop(f,a):
    q=np.arange(int(.22*sr))/sr;return a*np.sin(6.283*(f*q+f*2.2*q*q))*np.exp(-q*26)*np.minimum(1,q*900)
x=.3
while x<S1-.3: add(x,drop(R.uniform(650,1150),.10 if x>4.4 else .055));x+=R.uniform(.22,.5) if x>4.4 else R.uniform(.5,.9)
for k in range(9): add(cap('Hinter ihm')[0]+k*.33,drop(R.uniform(450,700),.06))
for x in np.arange(S5+.4,end,.62): add(x,drop(R.uniform(700,1100),.07))
# Stange im Wasser, Blasen
for x in(S2+1.0,S2+4.2):
    q=np.arange(int(1.1*sr))/sr;add(x,.12*lp(R.randn(len(q)),26)*np.sin(np.pi*q/1.1)**2*2)
for k in range(26): add(und+.1+R.uniform(0,2.4),drop(R.uniform(250,600),.045))
# Klopfen auf Ton
def knock(a):
    q=np.arange(int(.35*sr))/sr;return a*(np.sin(6.283*172*q)*np.exp(-q*24)+.5*np.sin(6.283*431*q)*np.exp(-q*38)+.25*R.randn(len(q))*np.exp(-q*150))
for x,a in((kn+.10,.5),(kn+.45,.5),(kn+.80,.62),(cap('Von innen')[1]+.25,.6)): add(x,knock(a))
# Seelen: leise Glasklänge
def glass(f,a,l=2.6):
    q=np.arange(int(l*sr))/sr;return a*np.minimum(1,q*60)*(np.sin(6.283*f*q)+.4*np.sin(6.283*f*2.01*q)*np.exp(-q)+.2*np.sin(6.283*f*3.9*q)*np.exp(-q*3))*np.exp(-q*1.7)
so=cap('Ein Licht')[0]
add(so-.1,glass(587,.055));add(so+.5,glass(880,.04))
fr=cap('Lena lässt')[0]
for k,f in enumerate((587,698,880,1047,1175,1397)): add(fr+.13+k*.13,glass(f,.035))
q=np.arange(int(.5*sr))/sr;add(cap('Lena hebt')[0]+.4,.10*lp(R.randn(len(q)),7)*np.sin(np.pi*q/.5)**2) # Ton schabt
nm=cap('Darauf')[0];q=np.arange(int(2.4*sr))/sr;add(nm-.05,.30*np.sin(6.283*(44*q+6*(1-np.exp(-q*8))))*np.exp(-q*1.8))
for k in range(4): # Schritte, er kommt zurück
    q=np.arange(int(.3*sr))/sr;add(cap('Darauf')[1]+.1+k*.42,(.14+.06*k)*np.sin(6.283*58*q)*np.exp(-q*16));add(cap('Darauf')[1]+.16+k*.42,(.05+.02*k)*lp(R.randn(len(q)),12)*np.exp(-q*14)*2)
echo=np.zeros(N)
for d,a in((.031,.10),(.053,.08),(.089,.06),(.137,.04)): k=int(d*sr);echo[k:]+=a*v[:-k]
o=v*.85+echo+m;o[-int(.5*sr):]*=np.linspace(1,0,int(.5*sr));o=np.tanh(o*1.05)
i=slice(int(8.1*sr),int(27*sr));print('Stimme rms',np.sqrt((v[i]**2).mean()),'Geräusch rms',np.sqrt((m[i]**2).mean()),'max',abs(m).max())
w=wave.open('mix.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((o/abs(o).max()*.93*32767).astype('<i2').tobytes())
