import numpy as np,wave,json,re
src=open('r.py').read()
T=json.load(open('t.json'));C=T['caps'];cap=lambda s:next(c for c in C if c[2].startswith(s))
sr=44100;N=int(T['dur']*sr);t=np.arange(N)/sr;R=np.random.RandomState(1)
w=wave.open('voice.wav');v=np.frombuffer(w.readframes(1<<30),'<i2')/32768;v=np.interp(t*w.getframerate(),np.arange(len(v)),v)
def lp(x,k): return np.convolve(x,np.hanning(k)/np.hanning(k).sum(),'same')
st=cap('Dann wird')[0];one=cap('Da schl')[1];eve=cap('Am Abend')[0]
def env(p): return np.interp(t,[a for a,_ in p],[b for _,b in p])
wind=lp(R.randn(N),90)*(1+.6*np.sin(t*.9)+.3*np.sin(t*2.3))
grill=(np.sin(6.283*4300*t)*.6+np.sin(6.283*4710*t)*.4)*(np.sin(6.283*31*t)>0.1)*(.5+.5*np.sin(6.283*1.7*t))
grill=lp(grill,5)
live=env([(0,1),(st-.1,1),(st+.15,0),(one,0),(one+1.2,.8),(eve-.3,.8),(eve,.0)])
m=.16*wind*env([(0,1),(st,1),(st+.4,.12),(one,.15),(one+1,.8),(T['dur'],.8)])+.016*grill*live
dr=sum(np.sin(6.283*f*t+p)*g for f,p,g in((55,0,1),(55.6,1,.9),(82.2,2,.4),(110.4,0,.25),(116.5,1,.14)))
m+=.055*dr*env([(0,.7),(6,.35),(st,.3),(st+2,.8),(31,1),(one-1.4,2.0),(one-.05,2.2),(one,.0),(eve,.0),(eve+2,.8),(T['dur']-1,1),(T['dur'],0)])
hb=cap('Ihre St')[0];x=hb;g=.95
def add(at,s):
    global m
    i=int(at*sr);s=s[:N-i];m[i:i+len(s)]+=s
while x<one-1.0:
    q=np.arange(int(.3*sr))/sr
    for d,a in((0,.34),(.24,.24)): add(x+d,a*np.sin(6.283*(48*q+4*(1-np.exp(-q*25))))*np.exp(-q*14)*np.minimum(1,q*200))
    x+=g;g=max(.55,g*.95)
def bell(a):
    q=np.arange(int(5*sr))/sr;f=196
    return a*np.minimum(1,q*400)*sum(np.sin(6.283*f*k*q)*b*np.exp(-q*d) for k,b,d in((.5,.5,.6),(1,.7,.9),(1.19,.5,1.3),(1.5,.25,1.8),(2,.6,2.2),(2.52,.25,3),(3.0,.2,4)))
b=cap('Vom Dorf')[1]
add(b,bell(.13));add(b+1.0,bell(.07));add(one,bell(.22))
# Schritte im Flachs
t0=cap('Und mit')[0];e=T['scenes'][2][1]
for k in range(6):
    q=np.arange(int(.35*sr))/sr;add(t0+(e-t0)*k/6,(.10+.05*k)*lp(R.randn(len(q)),14)*np.sin(np.pi*q/.35)**2*2)
    add(t0+(e-t0)*k/6+.12,(.1+.04*k)*np.sin(6.283*42*q)*np.exp(-q*12))
i=int((cap('Die Frau hebt')[1]-.1)*sr);q=np.arange(int(1.6*sr))/sr;add(i/sr,.035*np.sin(6.283*(2100*q+160*q*q))*np.exp(-q*2.6)*np.minimum(1,q*30))
echo=np.zeros(N)
for d,a in((.031,.10),(.053,.08),(.089,.06),(.137,.04)): k=int(d*sr);echo[k:]+=a*v[:-k]
o=v*.85+echo+m;o[-int(.3*sr):]*=np.linspace(1,0,int(.3*sr))
o=np.tanh(o*1.05);w=wave.open('mix.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((o/abs(o).max()*.93*32767).astype('<i2').tobytes())
