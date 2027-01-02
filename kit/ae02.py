# Geräusche Frau Mittag 2: Beamer, Gitter, Krähen, Tabellen-Sog, Schnarchen, Telefon
k_=open('ae01.py').read();exec(k_[:k_.index("N0=A(")])
def tick(a,b,v=.14):
    for x in np.arange(a,b,.5): add(x,klick(v,3,.025))
def tor(a): # Gittertür: unharmonischer Metallschlag
    q=np.arange(int(1.3*sr))/sr;return a*sum(np.sin(6.283*f*q)*np.exp(-q*k) for f,k in((196,5),(311,6),(523,8),(811,10),(1290,13)))*np.minimum(1,q*900)
def kraeh(a,f=620): # Krähenruf
    n=int(.34*sr);q=np.arange(n)/sr;s_=np.sign(np.sin(6.283*(f*q-260*q*q)))*.5+.5*np.sin(6.283*1.7*f*q);return a*lp(s_*(1+.6*np.sin(6.283*75*q)),9)*np.sin(np.pi*q/.34)**.6
def atem(l,ein=True): # Schnarchen: Rauschen, beim Einatmen knatternd
    x=lp(R.randn(int(l*sr)),60);q=np.arange(len(x))/sr;return .55*x*np.sin(np.pi*q/l)**1.5*((.35+.65*np.clip(np.sin(6.283*31*q),0,1)) if ein else .45)
def handy(a,l=.62):
    q=np.arange(int(l*sr))/sr;f=np.where((q*16).astype(int)%2,988,1319);return a*(np.sin(6.283*f*q)+.3*np.sin(6.283*3*f*q))*np.minimum(1,np.minimum(q,l-q)*200)
# Beamer-Lüftung, aus beim Feld und im Sog
f0,f1=SH['kraehen'];p0,p1=SH['pivot'];w0=A('wach')
m+=.045*lp(R.randn(N),80)*env([(0,1),(A('zahl')-.02,1),(A('zahl'),.3),(B('getan'),.3),(B('getan')+.05,1),(f0-.02,1),(f0,0),(f1,0),(p1,0),(p1+.1,.7),(w0,.5),(w0+.05,0),(D,0)])
# Bass läuft von Anfang an
for k,f in enumerate((110,0,131,110,0,98,104,0)*3):
    x=.05+k*.42
    if f and (x<A('zahl')-.1 or A('sverweis')<x<f0-.1): add(x,pizz(f,.11))
add(A('zahl')-.27,tor(.07));add(satz('Was hat')[1]+.15,pizz(196,.15));add(satz('Was hat')[1]+.42,pizz(147,.17))
dr=sum(np.sin(6.283*f*t+p)*g for f,p,g in((49,0,1),(49.6,1,.9),(73.5,2,.5),(103.8,1,.13)))
m+=.045*dr*env([(0,.35),(A('zahl'),.9),(satz('Was hat')[0]-.1,.3),(satz('Was hat')[1],.3),(B('getan'),.9),(B('getan')+.1,.4),(f0,.1),(f1,.1),(p0,.8),(p1-.1,1.8),(p1,.1),(A('anruf'),.1),(w0,.9),(D-.5,1.2),(D,0)])
# Feld
g0=np.clip((t-f0)*8,0,1)*np.clip((f1-t)*8,0,1);m+=.11*lp(R.randn(N),60)*(1+.5*np.sin(t*2))*g0+.012*np.sin(6.283*4300*t)*np.clip(np.sin(6.283*31*t),0,1)*g0
e=satz('Das haben')[1]
for x,a_,f in((f0+.03,.10,640),(e+.05,.16,600),(e+.38,.13,690)): add(x,kraeh(a_,f))
# Sog: steigender Ton und Tippen, bricht ab
q=np.clip((t-p0)/(p1-p0),0,1);ph=np.cumsum(140+260*q*q)/sr;m+=.05*(np.sin(6.283*ph)+.6*np.sin(6.283*1.498*ph))*(1+.5*np.sin(6.283*(3+5*q)*t))*(t>p0)*(t<p1)*np.minimum(1,(t-p0)*2)*np.clip((p1-t)*12,0,1)
x=p0+.1
while x<p1-.05: add(x,klick(.05+.07*(x-p0)/(p1-p0)));x+=R.uniform(.05,.12)
# Schlaf
a=A('schlaf');tick(a+.1,A('anruf')-.1,.13)
for x,g in((a+1.2,1.5),(satz('Schläft')[1]+.0,.7),(satz('Dann mach')[0]+.1,.5)): add(x,atem(.85)*g);add(x+.95,atem(.45,False)*g*.8)
add(satz('Ich hab')[1]-.02,pizz(262,.12));add(satz('Ich hab')[1]+.13,pizz(330,.13));add(satz('Ich hab')[1]+.27,pizz(392,.14))
add(A('pause')+.9,klick(.35,12,.05))
# Telefon
for k in(0,1): add(A('anruf')+k,handy(.13));
# Sie wacht auf
add(w0,bell(.17,3.5));e=satz('Wer st')[1]
for k,f in enumerate((110,131,156,147)): add(e+.1+k*.28,pizz(f,.17))
add(e+1.3,handy(.045,.5))
exec(k_[k_.index("ve=lp(abs(v)"):])
