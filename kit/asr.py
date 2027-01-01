import sherpa_onnx,wave,numpy as np,json,sys
r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder='asr/small-encoder.int8.onnx',decoder='asr/small-decoder.int8.onnx',tokens='asr/small-tokens.txt',language='de',num_threads=2)
w=wave.open(sys.argv[1]);x=np.frombuffer(w.readframes(1<<30),'<i2')/32768.;sr=w.getframerate()
for a,b,s in json.load(open('t.json'))['caps']:
    y=x[int(max(0,a-.15)*sr):int((b+.2)*sr)].astype(np.float32);st=r.create_stream();st.accept_waveform(sr,y);r.decode_stream(st);print(s,' => ',st.result.text)
