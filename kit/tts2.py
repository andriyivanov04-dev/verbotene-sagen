import re
src=open('tts.py').read()
S=[
["Wenn neben dir ein Mann steht, dessen Jacke unten tropft, dann geh.","Vor allem, wenn es seit Wochen nicht geregnet hat."],
["Markttag in Lübbenau. Lena verkauft Korn.","Ein Fremder zahlt ihr das Doppelte.","Er handelt nicht. Er sagt nur: Bring es mir nach Hause.","Hinter ihm bleibt eine nasse Spur."],
["Am Abend stakt sie den Kahn durch den Nebel.","Er sitzt vorn und schweigt.","Dann zeigt er ins Wasser.","Unter dem Kahn brennt Licht."],
["Eine Stube. Trocken und warm.","Auf dem Regal stehen Töpfe. Alle umgedreht.","Heb keinen an, sagt er. Und geht das Geld holen.","Da klopft es.","Von innen.","Lena hebt den ersten Topf.","Ein Licht steigt auf. Und flüstert: Danke."],
["Unter jedem Topf sitzt die Seele eines Ertrunkenen.","Lena lässt sie alle frei.","Nur der letzte Topf ist leer.","Darauf steht ihr Name."],
["Sie kam nach Hause.","Aber der Saum ihres Kleides ist seitdem nie wieder trocken geworden.","In der Lausitz nennt man ihn den Wassermann.","Hättest du den Topf angehoben?"]]
P={"Da klopft es.":1.5,"Von innen.":.8,"Lena hebt den ersten Topf.":.7,"Unter dem Kahn brennt Licht.":1.0,"Nur der letzte Topf ist leer.":.8,"Darauf steht ihr Name.":1.6,"Hinter ihm bleibt eine nasse Spur.":.8,"Dann zeigt er ins Wasser.":.7}
a=src.index('S=[');b=src.index('sr=v.config')
src=src[:a]+'S='+repr(S)+'\nP='+repr(P)+'\n'+src[b:]
src=re.sub(r'sil\(\{.*?\}\.get\(s,\.42\)\)','sil(P.get(s,.42))',src)
exec(src)
