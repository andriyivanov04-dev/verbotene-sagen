import re
src=open('tts.py').read()
S=[
["Leg im Spreewald nie ein weißes Tuch ins Gras.","Es könnte jemand seine Krone darauf ablegen."],
["Ein Reiter hat davon gehört.","Er breitet das Tuch aus. Und wartet.","Mittags kommen die Schlangen. Hunderte.","In ihrer Mitte der König. Weiß wie Milch."],
["Er legt die Krone ab. Ganz vorsichtig.","Der Reiter greift zu.","Er reitet um sein Leben.","Hinter ihm bewegt sich die ganze Wiese.","Dann eine Mauer. Das Pferd springt.","Und es ist still."],
["Die Krone macht ihn reich. Er baut ein Schloss.","Die Mauern hoch. Die Fugen dicht.","Und nie wieder kommt ein weißes Tuch in sein Haus."],
["Dann fällt der erste Schnee.","Am Morgen ist der ganze Hof weiß.","Und eine Spur führt von der Mauer bis zu seiner Tür.","Hinein.","Aber nicht hinaus."],
["Den Reiter hat nie wieder jemand gesehen.","In der Lausitz erzählt man vom Schlangenkönig.","Hättest du die Krone genommen?"]]
P={"Der Reiter greift zu.":.7,"Dann eine Mauer. Das Pferd springt.":1.1,"Und es ist still.":.9,"Dann fällt der erste Schnee.":1.1,"Und eine Spur führt von der Mauer bis zu seiner Tür.":.8,"Hinein.":.7,"Aber nicht hinaus.":1.5,"Hinter ihm bewegt sich die ganze Wiese.":.7,"In ihrer Mitte der König. Weiß wie Milch.":.7}
a=src.index('S=[');b=src.index('sr=v.config')
src=src[:a]+'S='+repr(S)+'\nP='+repr(P)+'\n'+src[b:]
src=re.sub(r'sil\(\{.*?\}\.get\(s,\.42\)\)','sil(P.get(s,.42))',src)
exec(src)
