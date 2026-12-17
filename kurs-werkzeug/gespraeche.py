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

# --- Zeitformen (ab 0.6): falsche Antworten oft in der falschen Zeitform ---

GESPRAECHE["vergangenheit"] = dict(
    titel="Wie war dein Wochenende?",
    personen=LINA_TOMASO,
    zeilen=[
        Z("Lina", "Saluton, Tomaso! Kion vi faris dum la semajnfino?", "Hallo, Tomaso! Was hast du am Wochenende gemacht?"),
        Z("Tomaso", "Mi vizitis miajn gepatrojn. Kaj vi?", "Ich habe meine Eltern besucht. Und du?",
          falsch=["Mi vizitos miajn gepatrojn.", "Vizitu miajn gepatrojn!"]),
        Z("Lina", "Mi vidis bonan filmon en la kino.", "Ich habe im Kino einen guten Film gesehen."),
        Z("Tomaso", "Kiun filmon?", "Welchen Film?"),
        Z("Lina", "Mi forgesis la nomon!", "Ich habe den Namen vergessen!",
          falsch=["Mi forgesos la nomon!", "Forgesu la nomon!"]),
        Z("Tomaso", "Ha ha, ne gravas.", "Haha, macht nichts."),
    ],
)

GESPRAECHE["zukunft"] = dict(
    titel="Pläne für morgen",
    personen=LINA_TOMASO,
    zeilen=[
        Z("Tomaso", "Lina, kion vi faros morgaŭ?", "Lina, was machst du morgen?"),
        Z("Lina", "Mi helpos mian fratinon. Ŝi translokiĝos.", "Ich helfe meiner Schwester. Sie zieht um.",
          falsch=["Mi helpis mian fratinon. Ŝi translokiĝis.", "Helpu mian fratinon!"]),
        Z("Tomaso", "Ĉu mi povas helpi?", "Kann ich helfen?"),
        Z("Lina", "Jes, bonvolu! Ni komencos je la naŭa.", "Ja, bitte! Wir fangen um neun an."),
        Z("Tomaso", "Bone, mi venos.", "Gut, ich komme.",
          falsch=["Bone, mi venis.", "Bone, venu!"]),
        Z("Lina", "Dankon! Poste ni manĝos kune.", "Danke! Danach essen wir zusammen."),
    ],
)

GESPRAECHE["wenn-und-wuerde"] = dict(
    titel="Wenn ich reich wäre …",
    personen=LINA_TOMASO,
    zeilen=[
        Z("Lina", "Kion vi farus, se vi estus riĉa?", "Was würdest du machen, wenn du reich wärst?"),
        Z("Tomaso", "Mi aĉetus domon apud la maro. Kaj vi?", "Ich würde ein Haus am Meer kaufen. Und du?",
          falsch=["Mi aĉetis domon apud la maro.", "Aĉetu domon apud la maro!"]),
        Z("Lina", "Mi vojaĝus tra la tuta mondo.", "Ich würde durch die ganze Welt reisen."),
        Z("Tomaso", "Ĉu vi vizitus ankaŭ min?", "Würdest du auch mich besuchen?"),
        Z("Lina", "Certe! Sed domaĝe, mi ne estas riĉa.", "Klar! Aber schade, ich bin nicht reich.",
          falsch=["Ne, mi vizitis vin hieraŭ.", "Restu hejme!"]),
        Z("Tomaso", "Do ni revu kune!", "Dann lass uns zusammen träumen!"),
    ],
)

GESPRAECHE["bitte-und-befehle"] = dict(
    titel="Im Unterricht",
    personen={"Instruistino": 1, "Tomaso": 2},
    zeilen=[
        Z("Instruistino", "Bonan matenon! Bonvolu sidiĝi.", "Guten Morgen! Bitte setzt euch."),
        Z("Tomaso", "Pardonu, mi malfruas!", "Entschuldigung, ich bin zu spät!",
          falsch=["Sidiĝu!", "Mi malfruos morgaŭ."]),
        Z("Instruistino", "Ne zorgu. Malfermu vian libron, mi petas.", "Keine Sorge. Öffne bitte dein Buch."),
        Z("Tomaso", "Ĉu ĉi tiun libron?", "Dieses Buch?"),
        Z("Instruistino", "Jes. Aŭskultu kaj ripetu: Mi lernas Esperanton.",
          "Ja. Hör zu und sprich nach: Ich lerne Esperanto."),
        Z("Tomaso", "Mi lernas Esperanton!", "Ich lerne Esperanto!",
          falsch=["Mi lernos Esperanton!", "Lernu Esperanton!"]),
    ],
)

# --- In der Natur (ab 0.6) ------------------------------------------------

GESPRAECHE["wald-und-baeume"] = dict(
    titel="Im Wald",
    personen=LINA_TOMASO,
    zeilen=[
        Z("Tomaso", "Rigardu, tie estas granda fungo!", "Schau, da ist ein großer Pilz!"),
        Z("Lina", "Ne tuŝu ĝin! Eble ĝi estas venena.", "Fass ihn nicht an! Vielleicht ist er giftig."),
        Z("Tomaso", "Bone, bone. Kiu arbo estas tiu?", "Gut, gut. Welcher Baum ist das?"),
        Z("Lina", "Tio estas betulo. Ĝi havas blankan trunkon.", "Das ist eine Birke. Sie hat einen weißen Stamm.",
          falsch=["Ni trovis multajn fungojn.", "Ne, mi ne aŭdis ĝin."]),
        Z("Tomaso", "Kaj la arbo kun la ruĝaj folioj?", "Und der Baum mit den roten Blättern?"),
        Z("Lina", "Tio estas acero. En aŭtuno ĝi estas tre bela.", "Das ist ein Ahorn. Im Herbst ist er sehr schön.",
          falsch=["Mi vidis aceron hieraŭ.", "Fermu la pordon!"]),
    ],
)

GESPRAECHE["blumen-und-garten"] = dict(
    titel="Im Garten",
    personen=LINA_TOMASO,
    zeilen=[
        Z("Lina", "Ho, viaj rozoj estas belegaj!", "Oh, deine Rosen sind wunderschön!"),
        Z("Tomaso", "Dankon! Mi plantis ilin lastan jaron.", "Danke! Ich habe sie letztes Jahr gepflanzt.",
          falsch=["Mi plantos ilin lastan jaron.", "Plantu rozojn!"]),
        Z("Lina", "Kaj kio estas tiu blua floro?", "Und was ist diese blaue Blume?"),
        Z("Tomaso", "Tio estas hiacinto. Ĝi odoras tre bone.", "Das ist eine Hyazinthe. Sie riecht sehr gut."),
        Z("Lina", "Ĉu mi povus havi kelkajn florojn?", "Könnte ich ein paar Blumen haben?"),
        Z("Tomaso", "Kompreneble! Mi faros bukedon por vi.", "Natürlich! Ich mache dir einen Strauß.",
          falsch=["Kompreneble! Mi faris bukedon lastan jaron.", "La trajno malfruas."]),
    ],
)

GESPRAECHE["berge-und-taeler"] = dict(
    titel="Auf dem Gipfel",
    personen=LINA_TOMASO,
    zeilen=[
        Z("Tomaso", "Ni atingis la pinton!", "Wir haben den Gipfel erreicht!"),
        Z("Lina", "Fine! La pado estis tre kruta.", "Endlich! Der Pfad war sehr steil.",
          falsch=["Fine! La pado estos tre kruta.", "Fine! Iru sur la pado!"]),
        Z("Tomaso", "Rigardu la pejzaĝon! Tie estas lago kaj tie glaĉero.",
          "Schau dir die Landschaft an! Dort ist ein See und dort ein Gletscher."),
        Z("Lina", "Belege! Ĉu ni manĝu nun?", "Herrlich! Sollen wir jetzt essen?"),
        Z("Tomaso", "Jes, mi alportis panon kaj fromaĝon.", "Ja, ich habe Brot und Käse mitgebracht.",
          falsch=["Jes, mi alportos panon hieraŭ.", "Ne, la vulkano estas danĝera."]),
        Z("Lina", "Perfekte!", "Perfekt!"),
    ],
)

GESPRAECHE["see-fluss-und-meer"] = dict(
    titel="Am Strand",
    personen=LINA_TOMASO,
    zeilen=[
        Z("Lina", "Kia bela tago! Ĉu ni naĝu?", "Was für ein schöner Tag! Gehen wir schwimmen?"),
        Z("Tomaso", "Jes, sed la ondoj estas altaj.", "Ja, aber die Wellen sind hoch.",
          falsch=["Mi aĉetis bileton al Berlino.", "Ne forgesu la ŝlosilon!"]),
        Z("Lina", "Ne zorgu, ni restos proksime al la bordo.", "Keine Sorge, wir bleiben nah am Ufer."),
        Z("Tomaso", "Bone. Ho, rigardu tiun grandan ŝipon!", "Gut. Oh, schau dir das große Schiff an!"),
        Z("Lina", "Ĝi veturas al la haveno.", "Es fährt zum Hafen."),
        Z("Tomaso", "Poste ni serĉos konkojn sur la strando.", "Danach suchen wir Muscheln am Strand.",
          falsch=["Hieraŭ ni serĉis konkojn.", "La lifto ne funkcias."]),
    ],
)

GESPRAECHE["wetter-und-jahreszeiten"] = dict(
    titel="Wie wird das Wetter?",
    personen=LINA_TOMASO,
    zeilen=[
        Z("Tomaso", "Kia vetero estos morgaŭ?", "Wie wird das Wetter morgen?"),
        Z("Lina", "Matene pluvos, sed posttagmeze la suno brilos.",
          "Morgens regnet es, aber nachmittags scheint die Sonne.",
          falsch=["Matene pluvis, sed posttagmeze la suno brilis.", "Pluvu matene!"]),
        Z("Tomaso", "Bone! Do ni povos promeni.", "Gut! Dann können wir spazieren gehen."),
        Z("Lina", "Jes, sed kunportu vian pluvombrelon!", "Ja, aber nimm deinen Regenschirm mit!"),
        Z("Tomaso", "Kial? Vi diris, ke la suno brilos!", "Warum? Du hast gesagt, dass die Sonne scheint!",
          falsch=["Kial? Vi diros, ke la suno brilis!", "Kial? Brilu, suno!"]),
        Z("Lina", "Oni neniam scias.", "Man weiß nie."),
    ],
)

GESPRAECHE["tiere-in-der-natur"] = dict(
    titel="Spuren im Schnee",
    personen=LINA_TOMASO,
    zeilen=[
        Z("Lina", "Rigardu, spuroj en la neĝo!", "Schau, Spuren im Schnee!"),
        Z("Tomaso", "Ĉu de hundo?", "Von einem Hund?"),
        Z("Lina", "Ne, mi pensas, ke vulpo pasis ĉi tie.", "Nein, ich glaube, hier ist ein Fuchs vorbeigekommen.",
          falsch=["Ne, mi pensas, ke vulpo pasos ĉi tie.", "Ne, pasu ĉi tie!"]),
        Z("Tomaso", "Kiel Vulpo, nia amiko el la aplikaĵo!", "Wie Vulpo, unser Freund aus der App!"),
        Z("Lina", "Ha ha, jes! Sed ĉi tiu vulpo estas sovaĝa.", "Haha, ja! Aber dieser Fuchs ist wild."),
        Z("Tomaso", "Do ni ne sekvu la spurojn.", "Dann folgen wir den Spuren lieber nicht.",
          falsch=["Do ni sekvis la spurojn hieraŭ.", "Do la urso dormas."]),
    ],
)

GESPRAECHE["farben-der-natur"] = dict(
    titel="Welche Farbe?",
    personen=LINA_TOMASO,
    zeilen=[
        Z("Lina", "Mi volas farbi mian ĉambron. Kiun koloron vi proponas?",
          "Ich will mein Zimmer streichen. Welche Farbe schlägst du vor?"),
        Z("Tomaso", "Eble bluverdan? Ĝi estas moderna.", "Vielleicht Petrol? Das ist modern."),
        Z("Lina", "Hm, tro malhela. Mi preferus ion helan.", "Hm, zu dunkel. Ich hätte lieber etwas Helles.",
          falsch=["Mi trovis konkon sur la strando.", "La vulpo estas ruĝa."]),
        Z("Tomaso", "Kaj lila, kiel siringo?", "Und lila, wie Flieder?"),
        Z("Lina", "Jes! Lila estas perfekta.", "Ja! Lila ist perfekt."),
        Z("Tomaso", "Bone, mi helpos vin farbi.", "Gut, ich helfe dir beim Streichen.",
          falsch=["Bone, mi helpis vin farbi.", "Bone, farbu la lagon!"]),
    ],
)

GESPRAECHE["hell-dunkel-bunt"] = dict(
    titel="Eine neue Jacke",
    personen={"Vendistino": 1, "Tomaso": 2},
    zeilen=[
        Z("Vendistino", "Bonan tagon! Kiel mi povas helpi vin?", "Guten Tag! Wie kann ich Ihnen helfen?"),
        Z("Tomaso", "Mi serĉas jakon.", "Ich suche eine Jacke."),
        Z("Vendistino", "Kiun koloron vi ŝatus?", "Welche Farbe hätten Sie gern?"),
        Z("Tomaso", "Malhelbluan aŭ grizan, mi petas.", "Dunkelblau oder grau, bitte.",
          falsch=["Mi aĉetis malhelbluan jakon.", "Ne, mi ne ŝatas muzikon."]),
        Z("Vendistino", "Kaj ĉi tiu oranĝa? Ĝi estas tre moderna!", "Und diese orange? Die ist sehr modern!"),
        Z("Tomaso", "Hm, eble tro brila por mi.", "Hm, vielleicht zu grell für mich.",
          falsch=["Jes, la vetero estos bona.", "Ni iru al la strando!"]),
    ],
)

# --- Beim Sport (ab 0.6) --------------------------------------------------

GESPRAECHE["laufen"] = dict(
    titel="Im Park",
    personen=LINA_TOMASO,
    zeilen=[
        Z("Lina", "Bonan matenon! Ĉu vi ankaŭ kuras ĉi tie?", "Guten Morgen! Läufst du auch hier?"),
        Z("Tomaso", "Jes, ĉiun tagon. Mi trejnas por maratono.", "Ja, jeden Tag. Ich trainiere für einen Marathon.",
          falsch=["Jes, mi kuros hieraŭ.", "Ne, la ondoj estas altaj."]),
        Z("Lina", "Bonege! Kiom da kilometroj vi kuris hodiaŭ?", "Toll! Wie viele Kilometer bist du heute gelaufen?"),
        Z("Tomaso", "Ok. Kaj nun mi bezonas paŭzon.", "Acht. Und jetzt brauche ich eine Pause.",
          falsch=["Ok. Kaj morgaŭ mi kuris dek.", "Kuru ok kilometrojn!"]),
        Z("Lina", "Ĉu ni kuros kune morgaŭ?", "Laufen wir morgen zusammen?"),
        Z("Tomaso", "Kun plezuro!", "Gern!"),
    ],
)

GESPRAECHE["radfahren"] = dict(
    titel="Eine Panne",
    personen=LINA_TOMASO,
    zeilen=[
        Z("Tomaso", "Ho ne! Mia pneŭo estas malplena.", "Oh nein! Mein Reifen ist platt."),
        Z("Lina", "Ĉu vi havas pumpilon?", "Hast du eine Pumpe?"),
        Z("Tomaso", "Ne, mi forgesis ĝin hejme.", "Nein, ich habe sie zu Hause vergessen.",
          falsch=["Ne, mi forgesos ĝin hejme.", "Ne, forgesu ĝin!"]),
        Z("Lina", "Ne zorgu, mi havas unu. Atendu!", "Keine Sorge, ich habe eine. Warte!"),
        Z("Tomaso", "Dankon! Vi savis mian tagon.", "Danke! Du hast meinen Tag gerettet.",
          falsch=["Dankon! Vi savos mian tagon hieraŭ.", "Ni iru al la kino."]),
        Z("Lina", "Nun ni povas bicikli plu.", "Jetzt können wir weiterfahren."),
    ],
)

GESPRAECHE["kraftsport"] = dict(
    titel="Im Fitnessstudio",
    personen={"Trejnistino": 1, "Tomaso": 2},
    zeilen=[
        Z("Trejnistino", "Saluton! Ĉu vi jam trejnis hodiaŭ?", "Hallo! Hast du heute schon trainiert?"),
        Z("Tomaso", "Ne ankoraŭ. Mi ĵus alvenis.", "Noch nicht. Ich bin gerade angekommen.",
          falsch=["Ne ankoraŭ. Mi alvenos hieraŭ.", "Levu la halteron!"]),
        Z("Trejnistino", "Bone. Komencu per la kruroj: tri serioj de dek.",
          "Gut. Fang mit den Beinen an: drei Sätze mit zehn."),
        Z("Tomaso", "Kaj poste?", "Und danach?"),
        Z("Trejnistino", "Poste ni trejnos la brakojn kaj la dorson.", "Danach trainieren wir Arme und Rücken."),
        Z("Tomaso", "Ho ve, morgaŭ ĉio doloros!", "Oh je, morgen tut alles weh!",
          falsch=["Ho ve, hieraŭ ĉio doloros!", "Ho ve, doloru!"]),
    ],
)

GESPRAECHE["bergwandern"] = dict(
    titel="An der Hütte",
    personen=LINA_TOMASO,
    zeilen=[
        Z("Tomaso", "Fine ni atingis la kabanon!", "Endlich haben wir die Hütte erreicht!"),
        Z("Lina", "Mi estas tre laca. Mi ripozos iomete.", "Ich bin sehr müde. Ich ruhe mich ein bisschen aus."),
        Z("Tomaso", "Ĉu vi volas sandviĉon?", "Möchtest du ein Sandwich?"),
        Z("Lina", "Jes, dankon! Kaj kie estas la botelo da akvo?", "Ja, danke! Und wo ist die Flasche Wasser?"),
        Z("Tomaso", "En mia dorsosako. Momenton!", "In meinem Rucksack. Moment!",
          falsch=["Mi migros al Berlino.", "Kunportu la dorsosakon hieraŭ!"]),
        Z("Lina", "Rigardu la vidaĵon! Ĝi estas mirinda.", "Schau dir die Aussicht an! Sie ist wunderbar.",
          falsch=["Ni grimpis sur la lifton.", "Mi estas kuristo."]),
    ],
)

GESPRAECHE["kanu-und-zelten"] = dict(
    titel="Am Lagerfeuer",
    personen=LINA_TOMASO,
    zeilen=[
        Z("Lina", "Kia bela vespero ĉe la fajro!", "Was für ein schöner Abend am Feuer!"),
        Z("Tomaso", "Jes. Ĉu vi memoras, kiam nia kanuo renversiĝis?", "Ja. Erinnerst du dich, als unser Kanu gekentert ist?"),
        Z("Lina", "Kompreneble! Ni estis tute malsekaj.", "Natürlich! Wir waren ganz nass.",
          falsch=["Kompreneble! Ni estos tute malsekaj.", "Kompreneble! Estu malsekaj!"]),
        Z("Tomaso", "Kaj la kuloj manĝis nin la tutan nokton.", "Und die Mücken haben uns die ganze Nacht gefressen."),
        Z("Lina", "Morgaŭ ni remos al la alia bordo.", "Morgen paddeln wir zum anderen Ufer."),
        Z("Tomaso", "Bone, sed ĉi tiun fojon kun savveŝtoj!", "Gut, aber diesmal mit Schwimmwesten!",
          falsch=["Bone, sed lastan fojon kun savveŝtoj!", "La lifto ne funkcias."]),
    ],
)

GESPRAECHE["wettkampf"] = dict(
    titel="Das Finale",
    personen=LINA_TOMASO,
    zeilen=[
        Z("Tomaso", "Ĉu vi spektis la finalon hieraŭ?", "Hast du gestern das Finale gesehen?"),
        Z("Lina", "Jes! Nia teamo venkis tri kontraŭ du!", "Ja! Unsere Mannschaft hat drei zu zwei gewonnen!",
          falsch=["Jes! Nia teamo venkos tri kontraŭ du!", "Jes! Venku, teamo!"]),
        Z("Tomaso", "Mi ne povis kredi! Kaj la lasta poento?", "Ich konnte es nicht glauben! Und der letzte Punkt?"),
        Z("Lina", "Belega! La publiko saltis kaj kantis.", "Wunderschön! Das Publikum ist gesprungen und hat gesungen."),
        Z("Tomaso", "Kaj nun ili ricevos la pokalon.", "Und jetzt bekommen sie den Pokal."),
        Z("Lina", "Kaj orajn medalojn!", "Und Goldmedaillen!",
          falsch=["Kaj bronzan ŝuon!", "Kaj ni naĝis en la lago."]),
    ],
)

# --- Kalender und Uhrzeit (ab 0.6) -----------------------------------------

GESPRAECHE["wochentage"] = dict(
    titel="Wann hast du Zeit?",
    personen=LINA_TOMASO,
    zeilen=[
        Z("Lina", "Tomaso, ĉu vi havas tempon ĵaŭdon?", "Tomaso, hast du am Donnerstag Zeit?"),
        Z("Tomaso", "Ne, ĵaŭdon mi laboras ĝis la vespero.", "Nein, am Donnerstag arbeite ich bis zum Abend.",
          falsch=["Ne, hieraŭ estis lundo.", "Jes, ĵaŭdo estas en majo."]),
        Z("Lina", "Kaj vendredon?", "Und am Freitag?"),
        Z("Tomaso", "Vendredon mi estas libera!", "Am Freitag habe ich frei!",
          falsch=["Vendredon mi estis libera.", "Vendredo estas mia frato."]),
        Z("Lina", "Bonege! Ni iru al la kino vendredon vespere.", "Super! Lass uns am Freitagabend ins Kino gehen."),
        Z("Tomaso", "Ĝis vendredo!", "Bis Freitag!"),
    ],
)

GESPRAECHE["monate-und-datum"] = dict(
    titel="Wann hast du Geburtstag?",
    personen=LINA_TOMASO,
    zeilen=[
        Z("Tomaso", "Lina, kiam estas via naskiĝtago?", "Lina, wann hast du Geburtstag?"),
        Z("Lina", "Mia naskiĝtago estas la deka de junio. Kaj via?", "Mein Geburtstag ist der zehnte Juni. Und deiner?",
          falsch=["Junio estas la sesa tago.", "Mia naskiĝtago estis kalendaro."]),
        Z("Tomaso", "Mia estas en decembro, tuj antaŭ Kristnasko.", "Meiner ist im Dezember, kurz vor Weihnachten."),
        Z("Lina", "Ho, do vi ricevas donacojn dufoje!", "Oh, dann bekommst du doppelt Geschenke!",
          falsch=["Ho, do vi naskiĝis en julio!", "Ho, Kristnasko estas en aprilo!"]),
        Z("Tomaso", "Bedaŭrinde ne. Ĉiuj donas al mi nur unu donacon.", "Leider nicht. Alle schenken mir nur ein Geschenk."),
        Z("Lina", "Kompatinda Tomaso!", "Armer Tomaso!"),
    ],
)

GESPRAECHE["uhrzeit"] = dict(
    titel="Zu spät!",
    personen=LINA_TOMASO,
    zeilen=[
        Z("Lina", "Tomaso, kioma horo estas?", "Tomaso, wie spät ist es?"),
        Z("Tomaso", "Estas la oka kaj duono.", "Es ist halb neun.",
          falsch=["Estas la oka monato.", "Mi havas du horojn."]),
        Z("Lina", "Ho ve! La trajno foriras je kvarono antaŭ la naŭa!", "Oh je! Der Zug fährt um Viertel vor neun ab!"),
        Z("Tomaso", "Do ni havas nur dek kvin minutojn. Rapidu!", "Dann haben wir nur fünfzehn Minuten. Beeil dich!",
          falsch=["Do ni havis dek kvin horojn.", "Do la trajno alvenis hieraŭ."]),
        Z("Lina", "Mi neniam plu malfruos!", "Ich komme nie wieder zu spät!"),
        Z("Tomaso", "Tion vi diris ankaŭ lastan semajnon.", "Das hast du letzte Woche auch gesagt."),
    ],
)
