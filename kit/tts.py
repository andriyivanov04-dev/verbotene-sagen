import wave,json,numpy as np,glob
from piper import PiperVoice,SynthesisConfig
v=PiperVoice.load(glob.glob('voice/*.onnx')[0],config_path=glob.glob('voice/*.onnx.json')[0])
S=[
["Zwischen zwölf und eins darfst du in der Lausitz nicht aufs Feld.","Denn dann kommt sie."],
["Es ist Hochsommer. Die Luft flimmert.","Hanna arbeitet allein im Flachs.","Die anderen sind längst im Schatten.","Vom Dorf her schlägt es zwölf.","Dann wird es still.","Keine Grille. Kein Vogel. Kein Wind."],
["Am Ende des Feldes steht eine Frau.","Ganz in Weiß. In der Hand eine Sichel.","Und mit jedem Schritt, den sie näher kommt, wird sie größer."],
["Erzähl mir vom Flachs, sagt sie.","Eine Stunde lang. Und hör nicht auf.","Hanna erzählt. Vom Säen. Vom Jäten. Vom Spinnen.","Ihre Stimme wird heiser.","Die Frau hebt die Sichel.","Und Hanna fällt nichts mehr ein."],
["Da schlägt es eins.","Das Feld ist leer.","Am Abend findet Hanna im Flachs einen Kreis.","Sauber geschnitten. Genau dort, wo sie gestanden hat.","In der Lausitz nennt man sie die Mittagsfrau.","Was hättest du ihr eine Stunde lang erzählt?"]]
sr=v.config.sample_rate;out=[];t=0;caps=[];scenes=[]
def sil(s):
    global t
    out.append(np.zeros(int(s*sr),np.float32));t+=s
sil(.25)
for i,sc in enumerate(S):
    st=t
    for s in sc:
        a=np.concatenate([c.audio_float_array for c in v.synthesize(s,SynthesisConfig(length_scale=1.13,noise_scale=.6))]).astype(np.float32)
        caps.append([t,t+len(a)/sr,s]);out.append(a);t+=len(a)/sr
        sil({"Dann wird es still.":1.0,"Und Hanna fällt nichts mehr ein.":1.3,"Vom Dorf her schlägt es zwölf.":1.2,"Da schlägt es eins.":1.2}.get(s,.42))
    sil(.35);scenes.append([st,t])
sil(1.0);scenes[-1][1]=t;scenes[0][0]=0
a=np.concatenate(out);a=a/abs(a).max()*.9
w=wave.open('voice.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((a*32767).astype('<i2').tobytes());w.close()
json.dump(dict(caps=caps,scenes=scenes,dur=t,sr=sr),open('t.json','w'));print(t,scenes)
