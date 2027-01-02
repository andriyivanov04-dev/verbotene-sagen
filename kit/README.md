# Werkstatt für verbotene.sagen
Look: Schattentheater auf Pergament. Menschen sind schwarze Schattenfiguren, das Unheimliche ist ausgeschnittenes Licht.
1. `bash kit/setup.sh` richtet `~/v` ein.
2. `tts.py`: Sätze je Szene ändern (Liste S), ausführen. Ergebnis: voice.wav, t.json (Zeiten).
3. `r.py`: Szenen neu zeichnen. `python3 r.py s 1.5 20 40` zeigt Testbilder in s.jpg. `python3 r.py r 0 2` und `r 1 2` rendern beide Hälften.
4. `a.py`: Geräusche passend zur Geschichte. Ergebnis: mix.wav.
5. Zusammenfügen: `printf "file p0.mp4\nfile p1.mp4\n" > l.txt; ffmpeg -y -f concat -i l.txt -i mix.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-15:TP=-1.5 -ar 44100 -c:a aac -b:a 160k -shortest -movflags +faststart fertig.mp4`
Die Dateien r.py, a.py und tts.py sind die komplette Folge 1 (Mittagsfrau) als Vorlage.

Folge 2 (Wassermann): `tts2.py`, `r2.py`, `a2.py`, danach `bash bau.sh`. `r2.py` holt gemeinsame Bausteine aus `r.py` und bringt neue Figuren und Kulissen mit (Markt, Kahn, Unterwasserhaus, Stube).

Folge 3 (Schlangenkönig): `tts3.py`, `r3.py`, `a3.py`, danach `bash bau3.sh` (aus kit/ nach ~/v kopieren, setup.sh kopiert nur *.py). `a3.py` holt den Anfang aus `a2.py`. Neue Bausteine in `r3.py`: Schlangen, Krone, Pferd mit Galopp und Sprung, Reiter, Mauer, Schloss, Saal, Schnee.

Folge 4 (Wilde Jagd): `tts4.py`, `r4.py`, `a4.py`, danach `bash bau4.sh` (aus kit/ nach ~/v kopieren). `r4.py` holt Bausteine aus `r3.py`. Neu: Lichtfiguren als Sprites (Reiter mit Geweih und Horn, Speerreiter, leeres Pferd, Reiterin, Hunde), Schattenspiel auf dem Laken, Wäscheleine, Hemd, Marthe, Hofhund, Schneedächer, Jahreszeiten. `a4.py` hält jeden Satz mindestens 10 dB über den Geräuschen und druckt die Abstände aus.

# Serie "Frau Mittag" (ab 01.01.2027)
In ~/v: `python3 e01.py tts` (Stimmen, wählt je Satz den verständlichsten von 6 Versuchen) → `python3 e01.py s 1 5 9` (Testbilder in s.jpg) → `bash folge.sh 01` (Ton, Rendern, fertig.mp4) → `asr.py` prüft den fertigen Ton (16-kHz-WAV).
Neue Folge: e01.py nach eNN.py und ae01.py nach aeNN.py kopieren, ZEILEN und szene() neu schreiben.
`mittag.py`: sprich(), jonas(), frau(..., schild=True zeigt Namensschild), laptop(), uhr(), fenster(), pflanze(), pov(), untertitel(), laut() (Mundbewegung).
Regeln:
- POV-Satz groß ab der ersten Sekunde. Untertitel: Jonas creme, Frau Mittag türkis.
- Menschliche Figuren bekommen ein Papiergesicht in Hautton. NIE tiefschwarze Gesichter mit weißen Augen und hellem Mund (erinnert an rassistische Karikaturen). Reine Silhouetten ohne Gesicht sind ok.
- Aussprache: 'Anzeige|Aussprache' in ZEILEN, z. B. Excel wird als Eksel gesprochen.
- Stimmen: Thorsten und Kerstin sind CC0. Nicht verwenden: dii, miro (nur nicht kommerziell).

Teil 2: `e02.py`, `ae02.py`, `bash folge.sh 02`. Neue Bausteine in e02.py: tabelle(), sieben() (Zahl mit Augen), leinwand() (Beamer), stab(), kraehe(), zzz(), brotszene() (Brotdose, Hand, Telefon). In ae02.py: tor(), kraeh(), atem() (Schnarchen), handy().
`frau(..., lid=1.)` schläft, `lid=(links, rechts)` steuert die Augen einzeln. Geräusche nie auf das erste Wort eines Satzes legen.
