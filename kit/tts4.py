import re
src=open('tts.py').read()
S=[
["Häng heute Nacht keine Wäsche auf.","Sonst nimmt sie jemand mit."],
["Silvester. Ein Dorf am Waldrand.","Marthe lacht über die alte Regel.","Sie hängt ein weißes Laken in den Frost.","Um Mitternacht hören alle Hunde auf zu bellen."],
["Dann kommt es über den Wald.","Hörner. Hunde. Pferde, die den Boden nicht berühren.","Die Wilde Jagd.","Marthe wirft sich in den Schnee.","Das letzte Pferd zieht ganz dicht über sie hinweg.","Es hat keinen Reiter."],
["Am Morgen ist die Leine leer.","Und auf dem Dach sind Hufspuren."],
["Ein Jahr lang passiert nichts.","Dann ist wieder Silvester.","Und das Laken hängt wieder da.","Nur ist es kein Laken mehr.","Es ist ein Hemd. Genau in ihrer Größe.","Und am Waldrand wartet ein Pferd."],
["Seitdem hat das letzte Pferd eine Reiterin.","Von der Wilden Jagd erzählt man bis heute.","Was hängt heute Nacht bei dir auf der Leine?"]]
P={"Sonst nimmt sie jemand mit.":.9,"Um Mitternacht hören alle Hunde auf zu bellen.":1.3,"Dann kommt es über den Wald.":.8,"Die Wilde Jagd.":1.1,"Das letzte Pferd zieht ganz dicht über sie hinweg.":.7,"Es hat keinen Reiter.":1.2,"Und auf dem Dach sind Hufspuren.":1.0,"Ein Jahr lang passiert nichts.":.9,"Und das Laken hängt wieder da.":.9,"Nur ist es kein Laken mehr.":.8,"Es ist ein Hemd. Genau in ihrer Größe.":1.1,"Und am Waldrand wartet ein Pferd.":1.4,"Seitdem hat das letzte Pferd eine Reiterin.":1.2}
a=src.index('S=[');b=src.index('sr=v.config')
src=src[:a]+'S='+repr(S)+'\nP='+repr(P)+'\n'+src[b:]
src=re.sub(r'sil\(\{.*?\}\.get\(s,\.42\)\)','sil(P.get(s,.42))',src)
exec(src)
