# -*- coding: utf-8 -*-
"""Wechselgespraeche, eins pro Lektion (Schluessel = Dateiname der Lektion).

Personen: Name -> Stimme (1 = Spomenka, 2 = Spomenka tiefer, klingt maennlich).
Zeile:    Z(wer, esperanto, deutsch, falsch=[...])
          Mit "falsch" wird die Zeile zur Aufgabe "Was sagt <wer>?": die Zeile
          ist die richtige Antwort, dazu kommen die zwei falschen.
Jedes Esperanto-Wort muss im Mini-Woerterbuch (course_data.EO) stehen, damit
man es in der App antippen kann.
"""


def Z(wer, eo, de, falsch=None):
    return dict(wer=wer, eo=eo, de=de, falsch=falsch or [])


LINA_TOMASO = {"Lina": 1, "Tomaso": 2}

GESPRAECHE = {}

GESPRAECHE["begruessung"] = dict(
    titel="Saluton!",
    personen=LINA_TOMASO,
    zeilen=[
        Z("Tomaso", "Saluton, Lina!", "Hallo, Lina!"),
        Z("Lina", "Saluton, Tomaso! Kiel vi fartas?", "Hallo, Tomaso! Wie geht es dir?"),
        Z("Tomaso", "Mi fartas bone, dankon. Kaj vi?", "Mir geht es gut, danke. Und dir?",
          falsch=["Ne, dankon.", "Bonan nokton!"]),
        Z("Lina", "Ankaŭ bone, dankon.", "Auch gut, danke."),
        Z("Tomaso", "Ĝis revido, Lina!", "Auf Wiedersehen, Lina!"),
        Z("Lina", "Ĝis! Bonan tagon!", "Tschüss! Einen schönen Tag!",
          falsch=["Jes, dankon.", "Kiel vi fartas?"]),
    ],
)

GESPRAECHE["ich-und-du"] = dict(
    titel="Wer bist du?",
    personen=LINA_TOMASO,
    zeilen=[
        Z("Tomaso", "Saluton! Mi estas Tomaso.", "Hallo! Ich bin Tomaso."),
        Z("Lina", "Saluton, Tomaso! Mi estas Lina.", "Hallo, Tomaso! Ich bin Lina.",
          falsch=["Li estas knabo.", "Ne, dankon."]),
        Z("Tomaso", "Ĉu ŝi estas via amikino?", "Ist sie deine Freundin?"),
        Z("Lina", "Jes, ŝi estas mia amikino Eva.", "Ja, sie ist meine Freundin Eva.",
          falsch=["Jes, mi estas viro.", "Bonan nokton!"]),
        Z("Tomaso", "Kaj la knabo? Ĉu li estas via frato?", "Und der Junge? Ist er dein Bruder?"),
        Z("Lina", "Ne, li estas nia amiko.", "Nein, er ist unser Freund."),
    ],
)

GESPRAECHE["tiere"] = dict(
    titel="Was ist das?",
    personen=LINA_TOMASO,
    zeilen=[
        Z("Lina", "Kio estas tio? Ĉu ĝi estas kato?", "Was ist das? Ist das eine Katze?"),
        Z("Tomaso", "Ne, ĝi estas muso!", "Nein, das ist eine Maus!",
          falsch=["Jes, mi estas viro.", "Saluton, amiko!"]),
        Z("Lina", "Ho, la muso estas malgranda.", "Oh, die Maus ist klein."),
        Z("Tomaso", "Kaj tie estas mia hundo kaj mia kato.", "Und dort sind mein Hund und meine Katze."),
        Z("Lina", "Ĉu la hundo kaj la kato estas amikoj?", "Sind der Hund und die Katze Freunde?"),
        Z("Tomaso", "Jes! Kaj la kato tre ŝatas la muson.", "Ja! Und die Katze mag die Maus sehr.",
          falsch=["Ne, dankon.", "Bonan matenon!"]),
    ],
)

GESPRAECHE["essen-und-trinken"] = dict(
    titel="Beim Frühstück",
    personen=LINA_TOMASO,
    zeilen=[
        Z("Tomaso", "Bonan matenon! Ĉu vi trinkas kafon?", "Guten Morgen! Trinkst du Kaffee?"),
        Z("Lina", "Ne, dankon. Mi trinkas teon.", "Nein, danke. Ich trinke Tee.",
          falsch=["Jes, ĝi estas ĉevalo.", "Bonan nokton!"]),
        Z("Tomaso", "Kaj ĉu vi manĝas panon kun fromaĝo?", "Und isst du Brot mit Käse?"),
        Z("Lina", "Jes, mi ŝatas fromaĝon!", "Ja, ich mag Käse!",
          falsch=["Mi estas knabino.", "La birdo kaj la fiŝo"]),
        Z("Tomaso", "Bone. Kaj la kato trinkas lakton.", "Gut. Und die Katze trinkt Milch."),
        Z("Lina", "Kaj la hundo manĝas mian panon!", "Und der Hund frisst mein Brot!"),
    ],
)

GESPRAECHE["eigenschaften"] = dict(
    titel="Die neue Katze",
    personen=LINA_TOMASO,
    zeilen=[
        Z("Lina", "Rigardu! Jen mia nova kato.", "Schau! Das ist meine neue Katze."),
        Z("Tomaso", "Ho, ĝi estas tre malgranda!", "Oh, sie ist sehr klein!",
          falsch=["La akvo estas malvarma.", "Ne, dankon."]),
        Z("Lina", "Jes, sed ĝi estas tre bela.", "Ja, aber sie ist sehr schön."),
        Z("Tomaso", "Ĉu vi volas varman kafon?", "Möchtest du einen warmen Kaffee?"),
        Z("Lina", "Ne, dankon. Mi trinkas malvarman akvon.", "Nein, danke. Ich trinke kaltes Wasser.",
          falsch=["La muso estas malgranda.", "Bonan nokton, amiko!"]),
        Z("Tomaso", "Bona ideo! Hodiaŭ estas tre varme.", "Gute Idee! Heute ist es sehr warm."),
    ],
)

GESPRAECHE["mehrzahl"] = dict(
    titel="Kinder und Bücher",
    personen=LINA_TOMASO,
    zeilen=[
        Z("Tomaso", "Ĉu vi havas infanojn?", "Hast du Kinder?"),
        Z("Lina", "Jes, mi havas du infanojn.", "Ja, ich habe zwei Kinder.",
          falsch=["La floroj estas belaj.", "Ne, ĝi estas bovino."]),
        Z("Tomaso", "Ĉu ili ŝatas librojn?", "Mögen sie Bücher?"),
        Z("Lina", "Jes! Ili havas multajn librojn.", "Ja! Sie haben viele Bücher.",
          falsch=["Ne, mi trinkas teon.", "Saluton, amiko!"]),
        Z("Tomaso", "Miaj infanoj ŝatas arbojn kaj florojn.", "Meine Kinder mögen Bäume und Blumen."),
        Z("Lina", "Bonaj infanoj!", "Gute Kinder!"),
    ],
)

GESPRAECHE["zahlen"] = dict(
    titel="Wie viele Katzen?",
    personen=LINA_TOMASO,
    zeilen=[
        Z("Lina", "Kiom da katoj vi havas?", "Wie viele Katzen hast du?"),
        Z("Tomaso", "Mi havas du katojn kaj unu hundon.", "Ich habe zwei Katzen und einen Hund.",
          falsch=["Ok kaj du estas dek.", "Jes, dankon."]),
        Z("Lina", "Nur du? Mia patrino havas kvin katojn!", "Nur zwei? Meine Mutter hat fünf Katzen!"),
        Z("Tomaso", "Kvin? Tio estas multe!", "Fünf? Das ist viel!"),
        Z("Lina", "Kaj sep birdojn.", "Und sieben Vögel."),
        Z("Tomaso", "Sep birdoj kaj kvin katoj? Ho ve!", "Sieben Vögel und fünf Katzen? Oh je!",
          falsch=["Mi havas kvin librojn.", "Bonan tagon!"]),
    ],
)

GESPRAECHE["farben"] = dict(
    titel="Lieblingsfarben",
    personen=LINA_TOMASO,
    zeilen=[
        Z("Tomaso", "Kiun koloron vi ŝatas?", "Welche Farbe magst du?"),
        Z("Lina", "Mi ŝatas bluan. Kaj vi?", "Ich mag Blau. Und du?",
          falsch=["La lakto estas blanka.", "Mi havas du katojn."]),
        Z("Tomaso", "Mi ŝatas verdan, kiel la arboj.", "Ich mag Grün, wie die Bäume."),
        Z("Lina", "Ĉu via domo estas verda?", "Ist dein Haus grün?"),
        Z("Tomaso", "Ne, ĝi estas blanka kaj ruĝa.", "Nein, es ist weiß und rot.",
          falsch=["Jes, mi ŝatas kafon.", "Bonan matenon!"]),
        Z("Lina", "Bela domo!", "Schönes Haus!"),
    ],
)

GESPRAECHE["familie"] = dict(
    titel="Familie",
    personen=LINA_TOMASO,
    zeilen=[
        Z("Lina", "Ĉu vi havas gefratojn?", "Hast du Geschwister?"),
        Z("Tomaso", "Jes, mi havas unu fraton kaj du fratinojn.", "Ja, ich habe einen Bruder und zwei Schwestern.",
          falsch=["Mia edzino estas tre bela.", "Ne, ĝi estas kato."]),
        Z("Lina", "Granda familio! Kaj viaj gepatroj?", "Große Familie! Und deine Eltern?"),
        Z("Tomaso", "Ili loĝas en Berlino.", "Sie wohnen in Berlin."),
        Z("Lina", "Mia patrino loĝas ĉe mia filino.", "Meine Mutter wohnt bei meiner Tochter."),
        Z("Tomaso", "Kaj via edzo?", "Und dein Mann?"),
        Z("Lina", "Li estas hejme kun la hundo.", "Er ist mit dem Hund zu Hause.",
          falsch=["Mi havas du fratinojn.", "Dankon, ĝis revido!"]),
    ],
)

GESPRAECHE["gestern-heute-morgen"] = dict(
    titel="Gestern, heute, morgen",
    personen=LINA_TOMASO,
    zeilen=[
        Z("Tomaso", "Kion vi faris hieraŭ?", "Was hast du gestern gemacht?"),
        Z("Lina", "Hieraŭ mi lernis Esperanton.", "Gestern habe ich Esperanto gelernt.",
          falsch=["Morgaŭ estas bona tago.", "Mi havas katon."]),
        Z("Tomaso", "Kaj hodiaŭ?", "Und heute?"),
        Z("Lina", "Hodiaŭ mi legas libron.", "Heute lese ich ein Buch."),
        Z("Tomaso", "Ĉu ni trinkos kafon kune morgaŭ?", "Trinken wir morgen zusammen Kaffee?"),
        Z("Lina", "Jes, bona ideo!", "Ja, gute Idee!",
          falsch=["Hieraŭ mi manĝis fiŝon.", "Ne, ĝi estas bovino."]),
    ],
)

GESPRAECHE["fragen"] = dict(
    titel="Viele Fragen",
    personen=LINA_TOMASO,
    zeilen=[
        Z("Lina", "Saluton! Kiel vi nomiĝas?", "Hallo! Wie heißt du?"),
        Z("Tomaso", "Mi nomiĝas Tomaso. Kaj vi?", "Ich heiße Tomaso. Und du?",
          falsch=["Mi trinkas teon.", "Kie estas la kato?"]),
        Z("Lina", "Lina. Kie vi loĝas?", "Lina. Wo wohnst du?"),
        Z("Tomaso", "Mi loĝas en la urbo. Kial vi demandas?", "Ich wohne in der Stadt. Warum fragst du?",
          falsch=["Mi nomiĝas Ludoviko.", "Ok kaj du estas dek."]),
        Z("Lina", "Ĉar ankaŭ mi loĝas tie!", "Weil ich auch dort wohne!"),
        Z("Tomaso", "Kiam ni trinkos kafon kune?", "Wann trinken wir zusammen Kaffee?"),
    ],
)

GESPRAECHE["in-der-stadt"] = dict(
    titel="In der Stadt",
    personen=LINA_TOMASO,
    zeilen=[
        Z("Lina", "Saluton, Tomaso! Kien vi iras?", "Hallo, Tomaso! Wohin gehst du?"),
        Z("Tomaso", "Mi iras al la vendejo. Kaj vi?", "Ich gehe zum Laden. Und du?",
          falsch=["La strato estas longa.", "Mi estas knabo."]),
        Z("Lina", "Mi venas de la lernejo.", "Ich komme von der Schule."),
        Z("Tomaso", "Ĉu ni manĝas kune en la restoracio?", "Essen wir zusammen im Restaurant?"),
        Z("Lina", "Jes! Kie ĝi estas?", "Ja! Wo ist es?",
          falsch=["Ne, ĝi estas bovino.", "Bonan nokton!"]),
        Z("Tomaso", "Apud la stacidomo.", "Neben dem Bahnhof."),
    ],
)

GESPRAECHE["wortbildung"] = dict(
    titel="Lehrer und Koch",
    personen=LINA_TOMASO,
    zeilen=[
        Z("Lina", "Ĉu vi estas instruisto?", "Bist du Lehrer?"),
        Z("Tomaso", "Ne, mi estas lernanto. Mia patrino estas instruistino.",
          "Nein, ich bin Schüler. Meine Mutter ist Lehrerin.",
          falsch=["La hundeto estas tre malgranda.", "Dankon, ĝis revido!"]),
        Z("Lina", "Kaj via patro?", "Und dein Vater?"),
        Z("Tomaso", "Li estas kuiristo en granda restoracio.", "Er ist Koch in einem großen Restaurant."),
        Z("Lina", "Ĉu li kuiras bone?", "Kocht er gut?"),
        Z("Tomaso", "Jes, sed lia kafo ĉiam estas varmega!", "Ja, aber sein Kaffee ist immer kochend heiß!",
          falsch=["Ne, mi estas lernanto.", "La akvo estas malvarmega."]),
    ],
)

GESPRAECHE["adverbien"] = dict(
    titel="Langsam, bitte!",
    personen=LINA_TOMASO,
    zeilen=[
        Z("Tomaso", "Vi parolas tre rapide!", "Du sprichst sehr schnell!"),
        Z("Lina", "Pardonu! Mi parolos malrapide.", "Entschuldigung! Ich werde langsam sprechen.",
          falsch=["Mi estas hejme.", "La hundo estas granda."]),
        Z("Tomaso", "Dankon. Ĉu vi ofte parolas Esperanton?", "Danke. Sprichst du oft Esperanto?"),
        Z("Lina", "Jes, ĉiam kun mia familio.", "Ja, immer mit meiner Familie."),
        Z("Tomaso", "Ĉu hejme?", "Zu Hause?"),
        Z("Lina", "Jes, ni ĉiam manĝas kune kaj parolas Esperanton.",
          "Ja, wir essen immer zusammen und sprechen Esperanto.",
          falsch=["Li neniam trinkas kafon.", "Bonan matenon!"]),
    ],
)

GESPRAECHE["wollen-und-koennen"] = dict(
    titel="Ein Brief auf Esperanto",
    personen=LINA_TOMASO,
    zeilen=[
        Z("Lina", "Ĉu vi povas helpi min?", "Kannst du mir helfen?"),
        Z("Tomaso", "Jes, kompreneble. Kion vi volas?", "Ja, natürlich. Was willst du?",
          falsch=["Ŝi volas dormi.", "Ne, ĝi estas fiŝo."]),
        Z("Lina", "Mi volas skribi leteron en Esperanto.", "Ich will einen Brief auf Esperanto schreiben."),
        Z("Tomaso", "Bone! Mi povas legi ĝin.", "Gut! Ich kann ihn lesen."),
        Z("Lina", "Sed mi ne komprenas ĉiujn vortojn.", "Aber ich verstehe nicht alle Wörter."),
        Z("Tomaso", "Ne gravas. Ni povas lerni kune!", "Macht nichts. Wir können zusammen lernen!",
          falsch=["Ŝi volas dormi.", "La kato estas nigra."]),
    ],
)

GESPRAECHE["kennenlernen"] = dict(
    titel="Kennenlernen",
    personen=LINA_TOMASO,
    zeilen=[
        Z("Tomaso", "Saluton! Mia nomo estas Tomaso.", "Hallo! Mein Name ist Tomaso."),
        Z("Lina", "Saluton, Tomaso! Mi nomiĝas Lina. El kiu lando vi venas?",
          "Hallo, Tomaso! Ich heiße Lina. Aus welchem Land kommst du?"),
        Z("Tomaso", "Mi venas el Germanio. Kaj vi?", "Ich komme aus Deutschland. Und du?",
          falsch=["Mi laboras hejme.", "Kiel vi fartas?"]),
        Z("Lina", "Mi venas el Francio, sed mi loĝas en Germanio.",
          "Ich komme aus Frankreich, aber ich wohne in Deutschland."),
        Z("Tomaso", "Kie vi laboras?", "Wo arbeitest du?"),
        Z("Lina", "Mi laboras en lernejo. Mi estas instruistino.", "Ich arbeite in einer Schule. Ich bin Lehrerin.",
          falsch=["Mi venas el Germanio.", "Ok kaj du estas dek."]),
        Z("Tomaso", "Mi ĝojas koni vin!", "Freut mich, dich kennenzulernen!"),
    ],
)

# --- Unterwegs mit Freunden -------------------------------------------

GESPRAECHE["party"] = dict(
    titel="Linas Geburtstag",
    personen=LINA_TOMASO,
    zeilen=[
        Z("Lina", "Saluton, Tomaso! Bonvenon al mia festo!", "Hallo, Tomaso! Willkommen auf meiner Party!"),
        Z("Tomaso", "Dankon por la invito! Feliĉan naskiĝtagon!", "Danke für die Einladung! Alles Gute zum Geburtstag!",
          falsch=["La kalkulon, mi petas.", "Ne, dankon."]),
        Z("Lina", "Ĉu vi volas bieron aŭ vinon?", "Willst du Bier oder Wein?"),
        Z("Tomaso", "Bieron, dankon.", "Ein Bier, danke."),
        Z("Lina", "La muziko estas bona. Ĉu vi volas danci?", "Die Musik ist gut. Willst du tanzen?"),
        Z("Tomaso", "Jes, kun plezuro!", "Ja, gern!",
          falsch=["Hodiaŭ estas mia naskiĝtago.", "Mi trinkas akvon."]),
        Z("Lina", "Ni amuziĝas!", "Wir haben Spaß!"),
    ],
)

GESPRAECHE["restaurant-und-cafe"] = dict(
    titel="Im Restaurant",
    personen={"Kelnero": 2, "Lina": 1},
    zeilen=[
        Z("Kelnero", "Bonan vesperon! Jen la menuo.", "Guten Abend! Hier ist die Speisekarte."),
        Z("Lina", "Dankon. Mi ŝatus mendi supon kaj salaton.",
          "Danke. Ich würde gern eine Suppe und einen Salat bestellen.",
          falsch=["La kalkulon, mi petas.", "Ni amuziĝas!"]),
        Z("Kelnero", "Kaj por trinki?", "Und zu trinken?"),
        Z("Lina", "Akvon, mi petas.", "Wasser, bitte.",
          falsch=["Ni pagas kune.", "Feliĉan naskiĝtagon!"]),
        Z("Kelnero", "Bonan apetiton!", "Guten Appetit!"),
        Z("Lina", "La supo estas bongusta! La kalkulon, mi petas.", "Die Suppe ist lecker! Die Rechnung, bitte."),
        Z("Kelnero", "Dek kvin eŭroj, mi petas.", "Fünfzehn Euro, bitte."),
    ],
)

GESPRAECHE["flirten-und-verabredung"] = dict(
    titel="Ein Date",
    personen=LINA_TOMASO,
    zeilen=[
        Z("Tomaso", "Pardonu, ĉu vi ofte venas ĉi tien?", "Entschuldigung, kommst du oft hierher?"),
        Z("Lina", "Jes, mi ŝatas la muzikon ĉi tie.", "Ja, ich mag die Musik hier."),
        Z("Tomaso", "Vi havas belan rideton.", "Du hast ein schönes Lächeln."),
        Z("Lina", "Dankon, vi estas ĉarma.", "Danke, du bist charmant.",
          falsch=["La kalkulon, mi petas.", "Hodiaŭ estas malvarme."]),
        Z("Tomaso", "Ĉu ni renkontiĝos morgaŭ vespere?", "Treffen wir uns morgen Abend?"),
        Z("Lina", "Jes, kun plezuro! Jen mia telefonnumero.", "Ja, gern! Hier ist meine Telefonnummer.",
          falsch=["Ni pagas kune.", "Mia hundo estas granda."]),
        Z("Tomaso", "Bonege! Ĝis morgaŭ!", "Super! Bis morgen!"),
    ],
)

GESPRAECHE["freizeit"] = dict(
    titel="Pläne fürs Wochenende",
    personen=LINA_TOMASO,
    zeilen=[
        Z("Lina", "Kion vi faras dum la semajnfino?", "Was machst du am Wochenende?"),
        Z("Tomaso", "Mi ludas futbalon. Kaj vi?", "Ich spiele Fußball. Und du?",
          falsch=["La filmo estis tre bona.", "Unu kafon, mi petas."]),
        Z("Lina", "Mi iras al la kino. Ĉu vi volas veni?", "Ich gehe ins Kino. Willst du mitkommen?"),
        Z("Tomaso", "Kiu filmo?", "Welcher Film?"),
        Z("Lina", "Nova komedio.", "Eine neue Komödie."),
        Z("Tomaso", "Bone, mi venos per biciklo!", "Gut, ich komme mit dem Fahrrad!",
          falsch=["Ŝi naĝas ĉiun tagon.", "La kalkulon, mi petas."]),
    ],
)

# --- Reisen -------------------------------------------------------------

GESPRAECHE["flug"] = dict(
    titel="Am Flughafen",
    personen={"Oficistino": 1, "Tomaso": 2},
    zeilen=[
        Z("Oficistino", "Bonan matenon! Vian pasporton, mi petas.", "Guten Morgen! Ihren Pass, bitte."),
        Z("Tomaso", "Jen mia pasporto kaj mia bileto.", "Hier sind mein Pass und mein Ticket.",
          falsch=["Ni amuziĝas!", "La kalkulon, mi petas."]),
        Z("Oficistino", "Ĉu vi havas valizon?", "Haben Sie einen Koffer?"),
        Z("Tomaso", "Jes, unu valizon.", "Ja, einen Koffer."),
        Z("Oficistino", "Ĉu vi volas fenestran sidlokon?", "Möchten Sie einen Fensterplatz?"),
        Z("Tomaso", "Jes, mi petas!", "Ja, bitte!",
          falsch=["Mi perdis mian valizon.", "Feliĉan naskiĝtagon!"]),
        Z("Oficistino", "Via pordego estas numero dek du. Bonan flugon!", "Ihr Gate ist Nummer zwölf. Guten Flug!"),
    ],
)

GESPRAECHE["zug"] = dict(
    titel="Am Fahrkartenschalter",
    personen={"Lina": 1, "Kasisto": 2},
    zeilen=[
        Z("Lina", "Unu bileton al Hamburgo, mi petas.", "Eine Fahrkarte nach Hamburg, bitte."),
        Z("Kasisto", "Ĉu simplan bileton aŭ revenbileton?", "Eine einfache Fahrkarte oder eine Rückfahrkarte?"),
        Z("Lina", "Revenbileton, mi petas.", "Eine Rückfahrkarte, bitte.",
          falsch=["La trajno veturas rapide.", "Bonan apetiton!"]),
        Z("Kasisto", "Tridek eŭroj. La trajno foriras de kajo kvin.",
          "Dreißig Euro. Der Zug fährt von Gleis fünf ab."),
        Z("Lina", "Ĉu mi devas ŝanĝi trajnon?", "Muss ich umsteigen?",
          falsch=["Mi ŝatas danci.", "La kuko estas bongusta!"]),
        Z("Kasisto", "Ne, la trajno veturas rekte.", "Nein, der Zug fährt direkt."),
        Z("Lina", "Dankon!", "Danke!"),
    ],
)

GESPRAECHE["hotel"] = dict(
    titel="An der Rezeption",
    personen={"Akceptistino": 1, "Tomaso": 2},
    zeilen=[
        Z("Akceptistino", "Bonan vesperon! Kiel mi povas helpi vin?", "Guten Abend! Wie kann ich Ihnen helfen?"),
        Z("Tomaso", "Bonan vesperon! Mi rezervis ĉambron por du noktoj.",
          "Guten Abend! Ich habe ein Zimmer für zwei Nächte reserviert.",
          falsch=["La kalkulon, mi petas.", "Ĉu vi volas danci?"]),
        Z("Akceptistino", "Jes, jen via ŝlosilo. La ĉambro estas numero dudek.",
          "Ja, hier ist Ihr Schlüssel. Das Zimmer hat die Nummer zwanzig."),
        Z("Tomaso", "Dankon. Kiam estas la matenmanĝo?", "Danke. Wann gibt es Frühstück?"),
        Z("Akceptistino", "De la sepa ĝis la deka.", "Von sieben bis zehn Uhr."),
        Z("Tomaso", "Kaj kie estas la lifto?", "Und wo ist der Aufzug?",
          falsch=["Feliĉan naskiĝtagon!", "Mi ludas futbalon."]),
        Z("Akceptistino", "Tie, dekstre. Bonan restadon!", "Dort rechts. Einen schönen Aufenthalt!"),
    ],
)

GESPRAECHE["wegfragen"] = dict(
    titel="Wo ist der Bahnhof?",
    personen={"Tomaso": 2, "Lina": 1},
    zeilen=[
        Z("Tomaso", "Pardonu, kie estas la stacidomo?", "Entschuldigung, wo ist der Bahnhof?"),
        Z("Lina", "Iru rekte ĝis la semaforo.", "Geh geradeaus bis zur Ampel."),
        Z("Tomaso", "Kaj poste?", "Und dann?"),
        Z("Lina", "Poste turnu dekstren kaj iru trans la ponton.",
          "Dann bieg rechts ab und geh über die Brücke."),
        Z("Tomaso", "Ĉu estas malproksime?", "Ist es weit?",
          falsch=["Mi rezervis ĉambron.", "La muziko estas bona."]),
        Z("Lina", "Ne, nur kvin minutojn piede.", "Nein, nur fünf Minuten zu Fuß."),
        Z("Tomaso", "Koran dankon!", "Vielen Dank!",
          falsch=["Mi perdis mian valizon.", "Iru rekte."]),
    ],
)
