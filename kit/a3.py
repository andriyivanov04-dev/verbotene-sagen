# Geräusche Folge 3: Wiese, Zischen, Hufe, Mauer, Schneestille
s=open('a2.py').read();exec(s[:s.index('S1,S2')])
S1,S2,S3,S4,S5=[x[0] for x in SC[1:]]
cs=lambda x:cap(x)[0]
K=cs('Mittags')-.25;GR=cs('Der Reiter greift');RUN=cs('Er reitet')-.25;WA=cs('Dann eine')-.25;ST=cs('Und es ist')-.25;YA=cs('Am Morgen')-.3;DO=cs('Hinein')-.25;NO=cs('Aber nicht');EN=cs('In der Lausitz')-.2
def ns(l,k=0):
    x=R.randn(int(l*sr));return lp(x,k) if k else x
def hiss(l,a):
    x=ns(l);x=x-lp(x,9);q=np.linspace(0,1,len(x));return a*x*np.sin(np.pi*q**.6)**2*.35
# Wind und Gras
wi=lp(R.randn(N),60)*(1+.5*np.sin(t*.9)+.3*np.sin(t*2.1))
m+=.13*wi*env([(0,.8),(RUN-.1,.8),(RUN,1.8),(ST-.1,1.8),(ST+.3,.35),(S3,.5),(S4,.6),(S4+.5,1.5),(YA,.9),(DO,.35),(NO+1,.2),(S5,.9),(D,1)])
# Grillen nur auf der Sommerwiese, verstummen mit den Schlangen
gr=np.sin(6.283*4300*t)*np.clip(np.sin(6.283*31*t),0,1)*np.clip(np.sin(6.283*.9*t)*3,0,1)
m+=.012*gr*env([(0,1),(K-.3,1),(K+.2,0),(D,0)])
dr=sum(np.sin(6.283*f*t+p)*g for f,p,g in((49,0,1),(49.6,1,.9),(73.5,2,.5),(98.4,0,.3),(103.8,1,.13)))
m+=.05*dr*env([(0,1),(4,.8),(S1,.3),(K-.3,.4),(K+3,1.4),(S2,.9),(GR,1.2),(RUN,1.7),(ST-.05,2.2),(ST,.2),(S3,.4),(S4,.7),(YA,.6),(cs('Und eine'),1.1),(DO,1.6),(NO,2.2),(S5-.4,2.6),(S5,.4),(EN,.8),(D-1,1.1),(D,0)])
add(.9,hiss(1.1,.35));add(cap('Es könnte')[1]+.05,hiss(.7,.25))
for k in range(16): add(K+k*.32,hiss(R.uniform(.5,1.1),.10+.012*k))
add(S2-.75,hiss(.8,.4))
def ping(f,a,l=2.2):
    q=np.arange(int(l*sr))/sr;return a*np.minimum(1,q*200)*(np.sin(6.283*f*q)+.5*np.sin(6.283*f*2.76*q)*np.exp(-q*2)+.25*np.sin(6.283*f*5.4*q)*np.exp(-q*5))*np.exp(-q*2.2)
add(cs('Es könnte')+1.5,ping(1318,.05));add(S2+1.15,ping(1318,.06));add(GR+.95,ping(1568,.06,1.2))
# Tuch flattert
x0=cs('Er breitet')
for k in range(5): add(x0+.05+k*.17,.16*ns(.16,16)*np.hanning(int(.16*sr))*2)
q=ns(.45,8);add(GR+.75,.30*q*np.hanning(len(q))*2)
# Galopp: Dreischlag
def hoof(a,f=74):
    q=np.arange(int(.16*sr))/sr;return a*(np.sin(6.283*(f*q+.9*(1-np.exp(-q*50))))*np.exp(-q*30)+.35*lp(R.randn(len(q)),14)*np.exp(-q*45)*2)
x=RUN+.05;land=cs('Dann eine')+.95
while x<land:
    for d_,a in((0,.26),(.11,.20),(.22,.32)): add(x+d_,hoof(a,R.uniform(66,86)))
    x+=6.283/11
wh=ns(1.7,30);add(land,.5*wh*np.hanning(len(wh))**1.5*2)
for d_,a in((1.72,.4),(1.86,.36),(2.2,.2),(2.32,.14)): 
    if land+d_<ST+.4: add(land+d_,hoof(a,60))
for k in range(12): add(RUN+1.2+k*.42,hiss(R.uniform(.5,.9),.10+.018*k))
add(ST+1.45,hiss(.9,.16))
# Mauer wächst: Stein auf Stein
x0=cs('Die Mauern')
for k in range(6):
    l=.22;q=np.arange(int(l*sr))/sr;add(x0-.1+k*.29,.22*(np.sin(6.283*120*q)*np.exp(-q*34)+.5*lp(R.randn(len(q)),10)*np.exp(-q*40)*2))
add(cs('Die Krone macht')+.2,ping(1318,.05))
# Spur im Schnee: langes leises Schleifen
l=2.9;x=ns(l,14)*(1+.6*np.sin(np.arange(int(l*sr))/sr*9));add(cs('Und eine')-.1,.17*x*np.hanning(len(x))**.5*2)
q=np.arange(int(1.1*sr))/sr;add(DO+.05,.06*np.sin(6.283*(210*q+30*np.sin(q*5)))*np.hanning(len(q))*(1+.6*np.sin(6.283*27*q))) # Tür knarrt
add(NO+.5,ping(1318,.045,3));add(cap('Aber nicht')[1]+.15,hiss(1.4,.6))
add(D-1.6,hiss(1.2,.3))
# unter der Stimme leiser
ve=lp(abs(v),int(.35*sr));ve/=ve.max();m=np.tanh(m*.8)*(1-.5*np.clip(ve*2.5,0,1))
s2=s[s.index('echo=np.zeros'):];exec(s2)
