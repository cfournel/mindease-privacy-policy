# -*- coding: utf-8 -*-
"""German versions of the eight advanced dream guides (Vertiefung): dream journal, MILD, WBTB, SSILD,
reality checks, hypnosis and lucid dreams, sound cues (TLR) and lucid dreaming risks.

Translated from EN["guides"] / FR["guides"] in content.py, with the vocabulary and wording rules of the
German beginner pages (content_dreams_i18n._de): lucid dreams are trained, never promised, and hypnosis is
never said to make them more likely than the same technique without it.
"""


def add(DE, sources, cta):
    DE["guides"]["dream_journal"] = {
        "slug": "traumtagebuch-methode",
        "nav": "Das Traumtagebuch",
        "card": "Das Traumtagebuch im Detail: wie du eines führst, das bleibt, und was die Studien dazu fanden.",
        "title": "Traumtagebuch: Methode und Belege | Onira",
        "desc": "So führst du ein Traumtagebuch, das wirkt: was du notierst, wann, Papier oder Handy, und was "
                "Studien zur Traumerinnerung fanden. Mit Quellen.",
        "h1": "Das Traumtagebuch: Methode und Belege",
        "lede": "Ein Traumtagebuch ist das einfachste Werkzeug der Traumforschung und das mit den klarsten "
                "Ergebnissen. Diese Seite erklärt, wie du eines führst, was die Studien fanden und wo ihre "
                "Aussagen enden.",
        "answer": "Leg ein Notizbuch oder eine Notiz im Handy in Reichweite des Betts und schreib jeden Morgen, "
                  "bevor du aufstehst: zuerst die Details (Bilder, Orte, Personen, Gefühle), dann die "
                  "Geschichte, dann einen kurzen Titel. An leeren Morgen schreibst du „kein Traum“. In einer "
                  "Studie mit 285 Personen steigerte ein zweiwöchiges Traumtagebuch die Erinnerung bei denen, "
                  "die sich an wenige oder einige Träume erinnerten, nicht aber bei denen, die sich ohnehin an "
                  "viel erinnerten {S1}.",
        "level": "advanced",
        "parent": "remember_dreams",
        "sources": sources("S1", "S2", "S3", "S7"),
        "cta": cta,
        "sections": [
            ("Warum ein Tagebuch wirkt",
             ["Jeder Mensch träumt; unterschiedlich ist, wie viel vom Traum das Aufwachen übersteht. Die "
              "Erinnerung hängt vor allem von der Aufmerksamkeit für Träume ab und davon, was in den ersten "
              "Sekunden nach dem Aufwachen passiert. Ein Tagebuch wirkt auf beides: Es gibt dem Morgen eine "
              "feste erste Aufgabe, und es sagt deinem Geist Nacht für Nacht, dass Träume es wert sind, "
              "behalten zu werden.",
              "Schon Aufmerksamkeit allein bewirkt etwas. In älteren Studien reichte es, Menschen zu "
              "ermutigen, sich an ihre Träume zu erinnern, um die Erinnerung zu steigern {S3}. Jeden Morgen "
              "zu schreiben macht aus dieser Ermutigung eine Gewohnheit, und genau diese Gewohnheit haben die "
              "Tagebuchstudien gemessen {S1, S2}."],
             []),
            ("Methode",
             ["Die Schritte unten sind die übliche Praxis der Forschung zur Traumerinnerung und von Menschen, "
              "die seit Jahren Tagebuch führen. Sie wurden nicht einzeln in einer Studie getestet; jeder "
              "ergibt sich daraus, warum Träume verblassen."],
             ["Bereite es am Abend vor. Das Notizbuch offen, den Stift darauf, oder die Notiz-App im Handy "
              "bereit, in Reichweite, ohne aufzustehen. Sag dir beim Hinlegen einmal ganz einfach, dass du "
              "dich an deine Träume erinnern wirst.",
              "Bleib beim Aufwachen still. Augen zu, Körper ruhig, lass das letzte Bild zurückkommen und "
              "verfolge es dann rückwärts: Was kam davor, und davor?",
              "Schreib zuerst, vor allem anderen. Vor dem Bad, vor der ersten Nachricht. Derselbe Moment "
              "jeden Morgen macht es zur Routine.",
              "Details vor der Geschichte. Notier Bilder, Orte, Personen, Farben, gehörte Worte und das "
              "Gefühl des Traums. Anfangs hast du oft nur Bruchstücke, und beim Aufschreiben kommt die "
              "Geschichte oft zurück.",
              "Dann die Geschichte, im Präsens: „Ich sitze in einem Zug, der Bahnhof hat keinen Namen.“ Wenn "
              "du schreibst, als passiere es noch, beschreibst du die Szene, statt sie zusammenzufassen.",
              "Gib ihm ein Datum, einen kurzen Titel und ein paar Stichworte: Orte, Personen, Stimmungen, "
              "alles, was sich wiederholt. Über den Titel findest du einen Traum wieder; die Stichworte zeigen "
              "über Wochen Muster.",
              "An leeren Morgen schreib trotzdem „kein Traum“ und das Datum auf, vielleicht dazu, wie du "
              "geschlafen hast. Das hält Gewohnheit und Aufmerksamkeit wach, und darauf beruht der "
              "Tagebucheffekt."]),
            ("Stichworte und Traumzeichen",
             ["Lies nach ein paar Wochen deine Stichworte. Vielleicht findest du wiederkehrende Orte, "
              "Personen oder Situationen: die alte Schule, ein Haus mit zu vielen Zimmern, ein Telefon, das "
              "sich nicht wählen lässt. Solche wiederkehrenden Elemente nennt man oft Traumzeichen.",
              "Sie zählen, wenn dich Klarträumen interessiert. Die am besten untersuchte Technik, "
              "[MILD](/de/ratgeber/mild-technik-klartraum/), verlangt, dass du dir vorstellst, wieder in "
              "einem Traum zu sein und etwas Merkwürdiges zu bemerken; deine eigenen Traumzeichen liegen "
              "dafür nahe. Und eine gute Traumerinnerung gehörte in der bisher größten Studie zu den "
              "Faktoren, die den Erfolg mit Klartraumtechniken vorhersagten {S7}. Ein Tagebuch ist selbst "
              "keine Klartraumtechnik, aber hier beginnt dieser Weg meistens."],
             []),
            ("Papier, Handy oder Sprachnotiz",
             ["Papier hat einen Vorteil: kein Bildschirm, also nichts, was in der ersten Minute um deine "
              "Aufmerksamkeit konkurriert. Das Handy ist immer zur Hand, aber Benachrichtigungen sind genau "
              "das, was den Geist zum Tag zieht und den Traum verdrängt; wenn du es nutzt, öffne die Notiz "
              "vor allem anderen.",
              "Diktieren funktioniert gut, wenn du noch im Halbschlaf bist: Sprich die Stichworte und die "
              "Geschichte als Sprachnotiz ein und schreib sie später am Tag ab. Was du auch wählst, bleib "
              "beim selben Werkzeug und beim selben Moment jeden Morgen, damit die Routine keine "
              "Entscheidung braucht."],
             []),
            ("Privat halten",
             ["Ein Traumtagebuch ist etwas sehr Persönliches. Träume enthalten oft Menschen, die du kennst, "
              "peinliche Szenen, Gewalt, Tod oder Fallen; das ist gewöhnliches Traummaterial, kein Zeichen, "
              "dass etwas nicht stimmt. Bewahre das Tagebuch so auf, dass nur du es liest, und wenn deine "
              "Notiz-App online synchronisiert, wisse, wohin die Daten gehen.",
              "Du schuldest niemandem eine Deutung. Träume sind keine Vorhersagen oder Botschaften, und kein "
              "Traumlexikon kann dir sagen, was deine bedeuten. Wenn du magst, notier eine Zeile dazu, woran "
              "dich ein Traum erinnert hat; das zu beurteilen ist deine Sache."],
             []),
            ("Belege",
             ["Die wichtigste Studie verglich Fragebögen und Tagebücher als Methoden, Traumerinnerung zu "
              "messen. Eines der Ergebnisse: Bei 285 Teilnehmenden steigerte ein zweiwöchiges "
              "Traumtagebuch die Erinnerung bei Menschen, die sich an wenige oder einige ihrer Träume "
              "erinnerten. Bei Menschen, die sich ohnehin an viel erinnerten, steigerte das Tagebuch die "
              "Erinnerung nicht {S1}.",
              "Eine neuere Studie zur selben Frage fand denselben „Tagebucheffekt“ über vier Wochen. Sie fand "
              "auch, dass der Effekt nach der ersten Woche oft nachlässt, wenn die Motivation sinkt {S2}.",
              "Ältere Studien zeigten, dass Ermutigung allein die Erinnerung steigerte (Halliday, 1992; "
              "Redfering und Keller, 1974). Wir kennen sie aus einer späteren Übersichtsarbeit, nicht aus "
              "den Originalartikeln {S3}."],
             []),
            ("Grenzen",
             ["Die Tagebuchstudien dauerten zwei bis vier Wochen {S1, S2}; niemand hat gemessen, was ein "
              "Tagebuch über ein Jahr bewirkt. Erinnerung ist in diesen Studien das, was Menschen berichten, "
              "denn einen vergessenen Traum kann man nicht direkt zählen. Wer sich schon an die meisten "
              "Träume erinnert, sollte nicht erwarten, dass das Tagebuch noch mehr bringt {S1}. Und die "
              "Studien zur Ermutigung sind alt und uns nur aus zweiter Hand bekannt {S3}.",
              "Nichts davon macht das Tagebuch weniger nützlich. Es heißt nur, dass sein belegter Effekt "
              "bescheiden und genau umrissen ist: mehr erinnerte Träume, vor allem bei Menschen, die sich an "
              "wenig erinnern, solange sie über die erste Woche hinaus weiterschreiben."],
             []),
        ],
        "faq": [
            ("Wie lang sollte ein Eintrag sein?",
             "So lang, wie es dauert, den Traum festzuhalten, und nicht länger. An einem vollen Morgen ist "
             "ein Stichwort ein gültiger Eintrag. Wichtig ist, jeden Tag zu schreiben, nicht schön zu "
             "schreiben."),
            ("Soll ich mitten in der Nacht schreiben?",
             "Wenn du von selbst aus einem Traum aufwachst, reicht ein Stichwort im Dunkeln, um ihn am Morgen "
             "zurückzuholen. Für ein Tagebuch musst du nicht absichtlich aufwachen; gezieltes nächtliches "
             "Aufwachen gehört zum Klartraumtraining, und das kostet Schlaf."),
            ("Ich erinnere mich schon an den meisten Morgen an meine Träume. Lohnt es sich?",
             "Bei Menschen, die sich ohnehin an viel erinnerten, steigerte das Tagebuch die Erinnerung nicht "
             "{S1}. Es kann sich trotzdem lohnen: um Muster und Traumzeichen zu finden oder um dich auf "
             "Klartraumübungen vorzubereiten."),
            ("Nach einer Woche war meine Motivation weg. Ist das normal?",
             "Ja, und die Forschung hat das auch beobachtet: Der Effekt lässt oft nach, wenn die Motivation "
             "nach der ersten Woche sinkt {S2}. Mach die Aufgabe kleiner, statt aufzuhören: eine Zeile oder "
             "ein Wort, jeden Morgen."),
            ("Was bedeuten meine Träume?",
             "Onira deutet keine Träume und nutzt keine Traumlexika. Träume sind keine Vorhersagen oder "
             "Botschaften. Wenn ein Traum immer wiederkommt oder Albträume deinen Schlaf stören, sprich mit "
             "einer Ärztin, einem Arzt oder einer schlafmedizinischen Fachperson."),
        ],
    }

    DE["guides"]["mild"] = {
        "slug": "mild-technik-klartraum",
        "nav": "MILD, Schritt für Schritt",
        "card": "MILD, die am besten untersuchte Klartraumtechnik: die vier Schritte, wann du sie übst, und die "
                "Belege.",
        "title": "MILD-Technik für Klarträume, Schritt für Schritt | Onira",
        "desc": "MILD, die am besten untersuchte Klartraumtechnik: die vier Schritte, wann du übst, häufige "
                "Fehler und was die Studien fanden. Mit Quellen.",
        "h1": "MILD, Schritt für Schritt: die am besten untersuchte Klartraumtechnik",
        "lede": "MILD steht für Mnemonic Induction of Lucid Dreams: Du trainierst dein Gedächtnis darauf, beim "
                "nächsten Mal zu bemerken, dass du träumst. Es ist die Technik mit der stärksten Stütze in der "
                "neueren Forschung, und sie ist einfacher, als ihr Name klingt.",
        "answer": "Während eines kurzen nächtlichen Aufwachens, meist nach etwa fünf Stunden Schlaf: Ruf dir "
                  "den Traum in Erinnerung, aus dem du gerade kommst, wiederhole eine Absicht wie „Wenn ich "
                  "das nächste Mal träume, merke ich, dass ich träume“, stell dir vor, wieder in diesem Traum "
                  "zu sein und zu erkennen, dass es einer ist, und schlaf mit dieser Absicht ein. In einer "
                  "Übersicht über die Studien des letzten Jahrzehnts schnitt MILD am besten ab {S6}, aber es "
                  "ist Training, nie eine Garantie: Keine Technik wirkt bei allen zuverlässig {S5}.",
        "level": "advanced",
        "parent": "what_is_lucid",
        "safety_box": True,
        "sources": sources("S5", "S6", "S7", "S9", "S11"),
        "cta": cta,
        "sections": [
            ("Was MILD ist",
             ["„Mnemonisch“ heißt „das Gedächtnis betreffend“. MILD arbeitet mit der Art Gedächtnis, mit der "
              "du dich daran erinnerst, später etwas zu tun, etwa auf dem Heimweg einen Brief einzuwerfen: Du "
              "übst den Moment ein, den du bemerken willst, damit er dir einfällt, wenn er kommt. Hier ist "
              "dieser Moment der nächste Traum, und was du bemerken willst, ist, dass es ein Traum ist.",
              "Geübt wird während eines nächtlichen Aufwachens, typischerweise nach etwa fünf Stunden Schlaf "
              "{S7}. Dieses Zeitfenster, [Wake back to bed](/de/ratgeber/wbtb-technik-wecken-und-wieder-einschlafen/) "
              "genannt, ist der Rahmen, in dem die Forschung die besten Ergebnisse fand."],
             []),
            ("Methode",
             ["Die vier Schritte, so wie sie in den Studien geübt wurden {S7}, und was jeder von dir "
              "verlangt:"],
             ["Ruf dir den Traum, aus dem du gerade aufgewacht bist, im Detail in Erinnerung. Bleib still "
              "liegen, Augen zu, und geh ihn noch einmal durch: Orte, Personen, was passierte, wie es sich "
              "anfühlte. Wenn nichts zurückkommt, nimm einen neueren Traum aus deinem "
              "[Tagebuch](/de/ratgeber/traumtagebuch-methode/).",
              "Wiederhole die Absicht: „Wenn ich das nächste Mal träume, merke ich, dass ich träume.“ Sag "
              "sie innerlich, langsam, und meine sie jedes Mal; eigene Worte sind in Ordnung, solange der "
              "Sinn derselbe bleibt.",
              "Stell dir vor, wieder in diesem Traum zu sein, etwas Merkwürdiges zu bemerken und zu "
              "erkennen, dass es ein Traum ist. Nimm das Detail, das keinen Sinn ergab (ein Ort, eine Person, "
              "ein Text, der sich veränderte), und sieh dich dabei innehalten und denken: Das ist ein Traum. "
              "Stell dir dann in Ruhe vor, was du tun würdest: dich umsehen, den Traum weiterlaufen lassen.",
              "Schlaf mit der Absicht ein. Erzwing nichts und sag den Satz nicht immer weiter auf; lass die "
              "Absicht das Letzte sein, was dir beim Hinübergleiten durch den Kopf geht."]),
            ("Wann, und wie lange",
             ["Gegen Ende der Nacht sind die Traumschlafphasen (REM-Schlaf) länger, und ein kurzes "
              "Aufwachen lässt den Geist wacher in sie zurückkehren {S7, S9}. Deshalb wird MILD meist nach "
              "etwa fünf Stunden Schlaf geübt, während eines kurzen Aufwachens, und nicht beim Zubettgehen.",
              "Halte dieses Aufwachen kurz. In der größten Studie gehörte schnelles Wiedereinschlafen nach "
              "der Technik zu den Faktoren, die den Erfolg vorhersagten: Wer MILD beendete und innerhalb von "
              "fünf Minuten einschlief, berichtete in 45,8 % dieser Nächte einen Klartraum {S7}. Das ist ein "
              "bedingter Wert, er betrifft die Nächte, in denen Menschen schnell einschliefen, keine "
              "allgemeine Erfolgsquote.",
              "Die Schritte selbst dauern ein paar Minuten. Weil das nächtliche Aufwachen Schlaf kostet, "
              "beschränke die Übung auf zwei oder drei Nächte pro Woche und lies vorher den "
              "Sicherheitshinweis unten."],
             []),
            ("Häufige Fehler",
             ["Zu lange wach bleiben. Lange Wachphasen erschweren das schnelle Einschlafen, und schnelles "
              "Einschlafen ging mit Erfolg einher {S7}.",
              "Den Erinnerungsschritt auslassen. Gute Traumerinnerung sagte ebenfalls Erfolg voraus {S7}; "
              "der erste Schritt liefert das Material für die Vorstellungsübung.",
              "Den Satz mechanisch aufsagen. Die Absicht wirkt als Entschluss, nicht als Formel; ein paar "
              "Mal mit Aufmerksamkeit ist besser als oft ohne.",
              "Jede Nacht üben. Das kostet Schlaf, und schlecht geschlafene Nächte helfen niemandem.",
              "Nach wenigen Nächten Ergebnisse erwarten. Die Studien testeten eine Woche Übung {S7}, und "
              "keine Technik wirkt bei allen zuverlässig {S5}. Denk in Wochen, und zähl es auch in den "
              "Nächten als Training, in denen nichts passiert."],
             []),
            ("Belege",
             ["Eine systematische Übersicht von 2012 sammelte 35 Studien zur Klartrauminduktion. Die meisten "
              "waren methodisch schwach, und keine Technik führte zuverlässig und beständig zu Klarträumen; "
              "einige waren vielversprechend {S5}.",
              "Eine australische Studie mit 169 Personen fand, dass Realitätschecks, Wake back to bed und "
              "MILD zusammen das Klarträumen steigerten und dass Realitätschecks allein am wenigsten "
              "wirksam waren {S9}.",
              "Die International Lucid Dream Induction Study (ILDIS, 355 Teilnehmende) umfasste eine "
              "Vergleichswoche und danach eine Übungswoche. MILD und SSILD wirkten ähnlich gut, und eine "
              "Kombination der beiden brachte nichts zusätzlich. In der Gruppe, die Realitätschecks, Wake "
              "back to bed und MILD kombinierte, wurden in der Übungswoche in 17,4 % der Nächte Klarträume "
              "berichtet, gegenüber 9,4 % in der Vergleichswoche. Schnelles Einschlafen nach der Technik und "
              "gute Traumerinnerung sagten den Erfolg voraus {S7}.",
              "Eine systematische Übersicht von 2023 über 19 neuere Studien zu 14 Techniken fand MILD am "
              "wirksamsten {S6}."],
             []),
            ("Grenzen",
             ["Die stärksten Studien testeten eine einzige Woche Übung {S7}; niemand kann also sagen, wie "
              "sich die Ergebnisse über Monate entwickeln. Die Klarträume wurden von den Teilnehmenden "
              "berichtet, nicht im Labor bestätigt. In der kombinierten Gruppe wurde MILD zusammen mit "
              "Realitätschecks und einem nächtlichen Aufwachen geübt, sein eigener Anteil am Ergebnis lässt "
              "sich also nicht genau trennen. Der Wert von 45,8 % beschreibt einen Teil der Nächte, nicht "
              "das, was du in einer beliebigen Nacht erwarten kannst {S7}. Und das Gesamtbild bleibt: Keine "
              "Technik wirkt bei allen zuverlässig {S5}."],
             []),
            ("Wo Hypnose ihren Platz hat",
             ["Die Schritte zwei und drei sind eine Absicht und eine Vorstellungsübung, also genau das, was "
              "eine Hypnosesitzung ganz natürlich bietet, und eine Sitzung, die dich am Ende in den Schlaf "
              "gleiten lässt, passt zum letzten Schritt. Das macht Hypnose zu einem angenehmen Weg, MILD zu "
              "üben.",
              "Stärker macht sie MILD nicht. Im einzigen strengen Labortest brachte zusätzliche Hypnose "
              "nicht mehr Klarträume als dieselbe Suggestion ohne Hypnose {S11}. Die Einzelheiten stehen "
              "unter [Hypnose und Klarträume](/de/ratgeber/hypnose-und-klartraeume/)."],
             []),
        ],
        "faq": [
            ("Kann ich MILD beim Zubettgehen üben, statt nachts aufzuwachen?",
             "Kannst du, aber die Studien mit den besten Ergebnissen übten es während eines nächtlichen "
             "Aufwachens nach etwa fünf Stunden Schlaf {S7, S9}. Beim Zubettgehen ist die nächste "
             "Traumschlafphase weiter weg und kürzer."),
            ("Muss ich genau diesen Satz verwenden?",
             "Nein. „Wenn ich das nächste Mal träume, merke ich, dass ich träume“ ist die klassische "
             "Formulierung; jeder kurze Satz in deinen eigenen Worten mit demselben Sinn geht. Bleib von Nacht "
             "zu Nacht beim selben."),
            ("Wie lange dauert es, bis MILD wirkt?",
             "Niemand kann einen verlässlichen Zeitrahmen nennen. Die größte Studie testete eine Woche Übung "
             "{S7}, und keine Technik wirkt bei allen zuverlässig {S5}. Sieh es als Fähigkeit, die du über "
             "Wochen trainierst."),
            ("MILD oder SSILD?",
             "In der größten Studie wirkten beide ähnlich gut, und sie zu kombinieren brachte nichts "
             "zusätzlich {S7}. Nimm die, die zu dir passt: MILD, wenn dir eine klare Absicht liegt, "
             "[SSILD](/de/ratgeber/ssild-technik/), wenn du lieber einfach deinen Sinnen folgst."),
            ("Brauche ich zusätzlich Realitätschecks?",
             "Für sich allein waren sie die am wenigsten wirksame Technik {S9}. In den Studien waren sie Teil "
             "der kombinierten Übung, sie können MILD also ergänzen, sind aber nicht sein Kern. Siehe "
             "[Funktionieren Realitätschecks?](/de/ratgeber/realitaetschecks-funktionieren-sie/)"),
        ],
    }

    DE["guides"]["wbtb"] = {
        "slug": "wbtb-technik-wecken-und-wieder-einschlafen",
        "nav": "Wake back to bed (WBTB)",
        "card": "Wake back to bed: wann der Wecker klingelt, wie lange du wach bleibst, was du tust und was es "
                "kostet.",
        "title": "Wake back to bed (WBTB): Zeitpunkt und Kosten | Onira",
        "desc": "Wake back to bed (WBTB) für Klarträume: wann du aufwachst, wie lange du wach bleibst, was du "
                "dabei tust und was es deinen Schlaf kostet.",
        "h1": "Wake back to bed (WBTB): Zeitpunkt, Methode und Kosten",
        "lede": "Wake back to bed ist weniger eine Technik als ein Zeitfenster: ein kurzes Aufwachen spät in "
                "der Nacht, in dem MILD oder SSILD geübt werden. Es gehört zu dem, was in der Forschung die "
                "besten Ergebnisse brachte, und es ist auch das, was Schlaf kostet.",
        "answer": "Stell einen sanften Wecker auf etwa fünf Stunden nach dem Einschlafen, bleib nur kurz wach, "
                  "übe MILD oder SSILD und schlaf schnell wieder ein: In der größten Studie sagte schnelles "
                  "Einschlafen nach der Technik den Erfolg voraus {S7}. Es zerstückelt den Schlaf, das ist sein "
                  "Prinzip {S16}; beschränke es also auf zwei oder drei Nächte pro Woche und lass es bei "
                  "Schlafstörungen oder vor einem Tag, an dem du früh Auto fahren oder voll wach sein musst.",
        "level": "advanced",
        "parent": "what_is_lucid",
        "safety_box": True,
        "sources": sources("S7", "S9", "S16", "S17"),
        "cta": cta,
        "sections": [
            ("Warum nachts aufwachen",
             ["Schlaf verläuft in Zyklen, und die Traumschlafphasen (REM-Schlaf) werden gegen Ende der Nacht "
              "länger. Ein kurzes Aufwachen an diesem Punkt lässt den Geist wacher in den Traumschlaf "
              "zurückkehren {S7, S9}. Wake back to bed nutzt beides: Du wachst auf, wenn lange Träume nahe "
              "sind, und gehst mit frischerem Geist zurück.",
              "Allein wird es selten genutzt. Es ist das Zeitfenster, in dem die am besten belegten "
              "Techniken, [MILD](/de/ratgeber/mild-technik-klartraum/) und "
              "[SSILD](/de/ratgeber/ssild-technik/), geübt werden {S7, S9}."],
             []),
            ("Methode",
             [],
             ["Wähl die Nacht. Nicht vor einem Tag, an dem du früh Auto fahren oder voll wach sein musst, "
              "nicht, wenn du in Nachtschicht arbeitest, nicht in einer Phase mit Schlafstörungen, und "
              "höchstens zwei oder drei Nächte pro Woche.",
              "Stell einen Wecker auf etwa fünf Stunden nach dem Einschlafen, nicht auf eine feste Uhrzeit. "
              "Wähl einen sanften, leisen Ton und leg den Wecker so, dass du ihn ausschalten kannst, ohne "
              "aufzustehen.",
              "Ruf dir beim Aufwachen den Traum in Erinnerung, in dem du warst, und notier ein paar Worte in "
              "deinem [Tagebuch](/de/ratgeber/traumtagebuch-methode/), bei gedämpftem Licht.",
              "Bleib nur kurz wach. Halte das Licht gedämpft und lass Nachrichten und News beiseite; das Ziel "
              "ist ein klarer Kopf, kein begonnener Tag.",
              "Leg dich hin und übe MILD oder SSILD, höchstens ein paar Minuten.",
              "Lass dich einschlafen. Wenn der Schlaf nicht kommt, lass die Übung für diese Nacht sein und "
              "ruh dich einfach aus; eine verlorene Nacht ist ein schlechteres Ergebnis als kein Klartraum."]),
            ("Wie lange wach bleiben",
             ["Halte es kurz. Die Studien, auf die wir uns stützen, beschreiben den Zeitpunkt des Aufwachens, "
              "etwa fünf Stunden nach Beginn der Nacht, und sie fanden, dass schnelles Einschlafen nach der "
              "Technik mit Erfolg einherging: In der größten Studie berichteten Teilnehmende, die MILD "
              "beendeten und innerhalb von fünf Minuten einschliefen, in 45,8 % dieser Nächte einen "
              "Klartraum {S7}. Dieser Wert ist bedingt, er betrifft nur diese Nächte, keine allgemeine "
              "Erfolgsquote.",
              "Wir haben keinen Beleg dafür gefunden, dass eine lange Wachphase hilft, und ein langes "
              "Aufwachen kostet mehr Schlaf und erschwert das Wiedereinschlafen."],
             []),
            ("Was es kostet",
             ["Wake back to bed unterbricht den Schlaf, das ist sein Prinzip. Schlafforscher haben "
              "argumentiert, dass über dem Interesse am Nutzen des Klarträumens die Risiken häufigen "
              "gezielten Herbeiführens übersehen wurden, allen voran der gestörte Schlaf {S16}.",
              "Es gibt eine zweite, weniger offensichtliche Kehrseite. In einer Studie, die Menschen zwei "
              "Monate lang begleitete, sagten gezielte Versuche, Klarträume herbeizuführen, einen Anstieg "
              "von Dissoziation und Schizotypie voraus, während die Häufigkeit von Klarträumen selbst nicht "
              "mit psychischen Problemen zusammenhing {S17}. Das sind frühe Befunde, aber sie sind ein Grund, "
              "die Übung gelegentlich zu halten.",
              "Daher unsere Vorsicht: höchstens zwei oder drei Nächte pro Woche, nie bei Schlafstörungen, nie "
              "vor einer frühen Autofahrt oder einem Tag, an dem du voll wach sein musst. Das ganze Bild "
              "findest du unter [Klartraum-Risiken](/de/ratgeber/klartraum-risiken-studien/)."],
             []),
            ("Belege",
             ["Eine australische Studie mit 169 Personen fand, dass Realitätschecks, Wake back to bed und "
              "MILD zusammen das Klarträumen steigerten; Realitätschecks allein waren am wenigsten wirksam "
              "{S9}.",
              "In der International Lucid Dream Induction Study (355 Teilnehmende, eine Vergleichswoche, dann "
              "eine Übungswoche) berichtete die Gruppe, die Realitätschecks, Wake back to bed und MILD "
              "kombinierte, in der Übungswoche in 17,4 % der Nächte Klarträume, gegenüber 9,4 % in der "
              "Vergleichswoche {S7}."],
             []),
            ("Grenzen",
             ["In diesen Studien ist Wake back to bed immer mit einer anderen Technik kombiniert, sein eigener "
              "Effekt lässt sich also nicht trennen {S7, S9}. Die Übung dauerte eine Woche {S7}. Die "
              "Klarträume wurden selbst berichtet. Und „etwa fünf Stunden“ ist ein typischer Wert, nicht auf "
              "deine Nächte abgestimmt: Wenn du regelmäßig zu einer anderen Uhrzeit aus einem Traum "
              "aufwachst, ist das vielleicht dein Zeitfenster."],
             []),
        ],
        "faq": [
            ("Auf wann stelle ich den Wecker?",
             "Rechne etwa fünf Stunden ab dem Einschlafen, nicht ab einer festen Uhrzeit. Wenn du um 23 Uhr "
             "einschläfst, ist das gegen 4 Uhr."),
            ("Kann ich das jede Nacht machen?",
             "Davon raten wir ab. Es zerstückelt den Schlaf, das ist sein Prinzip {S16}; beschränke es auf "
             "zwei oder drei Nächte pro Woche und hör auf, wenn dein Schlaf oder deine Tage schlechter "
             "werden."),
            ("Was, wenn ich nicht wieder einschlafe?",
             "Lass die Übung für diese Nacht sein und ruh dich aus. Wenn das oft passiert, ist Wake back to "
             "bed gerade nichts für dich, und wenn du unter Schlafstörungen leidest, lass es ganz."),
            ("Muss ich nachts aufwachen, um Klarträume zu haben?",
             "Nein. Manche Menschen haben Klarträume ganz ohne Übung. Die besten Ergebnisse in der Forschung "
             "kamen aber von Techniken, die während eines nächtlichen Aufwachens geübt wurden {S7, S9}."),
            ("Darf ich in der Wachphase das Handy benutzen?",
             "Nur, um den Wecker auszuschalten oder deinen Traum zu notieren. Nachrichten und News ziehen den "
             "Geist zum Tag, also genau in die falsche Richtung, bevor du wieder einschlafen willst."),
        ],
    }

    DE["guides"]["ssild"] = {
        "slug": "ssild-technik",
        "nav": "SSILD: die Sinnes-Technik",
        "card": "SSILD, die Sinnes-Technik: die Schritte, warum sie zu einem geführten Audio passt und was die "
                "Belege sagen.",
        "title": "SSILD-Technik: Schritte und Belege | Onira",
        "desc": "SSILD, die Klartraumtechnik über die Sinne: die Schritte (Sehen, Hören, Spüren), wann du übst "
                "und wie sie in den Studien neben MILD abschnitt.",
        "h1": "SSILD: die Sinnes-Technik für Klarträume",
        "lede": "SSILD (Senses Initiated Lucid Dream) verlangt keinen Satz zum Wiederholen und keine Szene zum "
                "Vorstellen: nur Aufmerksamkeit, die nach einem nächtlichen Aufwachen langsam durch deine Sinne "
                "wandert. In der bisher größten Studie wirkte sie so gut wie MILD.",
        "answer": "Leg dich nach einem kurzen nächtlichen Aufwachen bequem hin und lenk deine Aufmerksamkeit "
                  "durch das Sehen (die Dunkelheit hinter den geschlossenen Lidern), das Hören (die Geräusche "
                  "um dich) und das Spüren (die Empfindungen deines Körpers): ein paar schnelle Durchgänge, "
                  "dann mehrere langsame, dann aufhören und einschlafen. In der größten Studie wirkte SSILD "
                  "etwa so gut wie MILD {S7}; eine spätere Übersicht nennt sie einen vielversprechenden "
                  "Kandidaten, der noch bestätigt werden muss {S6}. Es ist Training, nie eine Garantie.",
        "level": "advanced",
        "parent": "what_is_lucid",
        "safety_box": True,
        "sources": sources("S7", "S6", "S5"),
        "cta": cta,
        "sections": [
            ("Was SSILD ist",
             ["SSILD stammt nicht aus einem Labor. Die Technik verbreitete sich unter Übenden im Netz, und "
              "Forschende testeten sie später, neben MILD, in der International Lucid Dream Induction Study "
              "{S7}.",
              "Während MILD mit einer Absicht und einer vorgestellten Szene arbeitet, arbeitet SSILD nur mit "
              "Aufmerksamkeit. Du versuchst nicht, etwas Besonderes zu sehen, zu hören oder zu spüren; du "
              "bemerkst nur, was schon da ist, ein Sinn nach dem anderen, und lässt dann los. Es gibt keinen "
              "Satz zum Merken, keine Atmung zu steuern, nichts, was du richtig machen musst."],
             []),
            ("Methode",
             ["Übe sie während eines [nächtlichen Aufwachens](/de/ratgeber/wbtb-technik-wecken-und-wieder-einschlafen/), "
              "nach etwa fünf Stunden Schlaf, wie in den Studien {S7}."],
             ["Leg dich in die Position, in der du normalerweise schläfst, Augen zu.",
              "Sehen: Richte deine Aufmerksamkeit auf die Dunkelheit hinter deinen Lidern. Such nicht nach "
              "Bildern; bemerk einfach, was da ist, auch wenn es nur Dunkelheit ist.",
              "Hören: Lenk deine Aufmerksamkeit auf Geräusche, im Zimmer, draußen, in deinem eigenen Körper. "
              "Bemerk sie einfach, ohne sie zu benennen oder zu bewerten.",
              "Spüren: Lenk deine Aufmerksamkeit auf deinen Körper, sein Gewicht auf der Matratze, die Decke, "
              "Wärme, Kribbeln, jede Empfindung.",
              "Mach zuerst ein paar schnelle Durchgänge: ein paar Sekunden pro Sinn, dann der nächste.",
              "Dann mehrere langsame Durchgänge: Bleib länger bei jedem Sinn, ohne Eile.",
              "Lass los. Hör mit den Durchgängen auf und schlaf ein, wie du es sonst tust, ohne an etwas "
              "festzuhalten."]),
            ("Was du bemerken kannst",
             ["Beim Hinübergleiten siehst du vielleicht Bilder oder spürst Einschlafempfindungen: die "
              "hypnagogen Bilder, die die meisten vom Rand des Schlafs kennen. Sie sind normal. Lass sie da "
              "sein, ohne ihnen nachzujagen.",
              "Mach dir keine Sorgen, ob du die Durchgänge genau zählst oder perfekt ausführst. Wenn du mitten "
              "in einem Durchgang einschläfst, ist das in Ordnung: Schnelles Einschlafen nach der Technik ging "
              "in der größten Studie mit Erfolg einher {S7}."],
             []),
            ("Warum sie zu einem geführten Audio passt",
             ["SSILD ist die Technik, der man am leichtesten mit einer Sprecherstimme folgen kann. Die Stimme "
              "gibt das Tempo der Durchgänge vor, du musst also nichts zählen oder behalten, und sie kann "
              "langsamer werden, wenn die Durchgänge langsamer werden, und verstummen, wenn es Zeit ist "
              "loszulassen.",
              "Außerdem braucht sie überhaupt keine Atemanweisungen; damit passt sie gut zu Menschen, die "
              "angespannt werden, wenn sie auf ihren Atem achten sollen."],
             []),
            ("Belege",
             ["Die International Lucid Dream Induction Study hatte 355 Teilnehmende, eine Vergleichswoche und "
              "danach eine Übungswoche. MILD und SSILD wirkten ähnlich gut, und eine Kombination der beiden "
              "brachte nichts zusätzlich. Schnelles Einschlafen nach der Technik und gute Traumerinnerung "
              "sagten den Erfolg voraus {S7}.",
              "Eine systematische Übersicht von 2023 über 19 neuere Studien zu 14 Techniken fand MILD am "
              "wirksamsten und nannte SSILD unter den konkurrenzfähigen Kandidaten, die noch bestätigt werden "
              "müssen {S6}."],
             []),
            ("Grenzen",
             ["Die meisten Belege für SSILD stammen aus einer großen Studie, mit einer Woche Übung und von den "
              "Teilnehmenden selbst berichteten Klarträumen {S7}. Die anschließende Übersicht forderte "
              "Bestätigung, bevor man feste Schlüsse zieht {S6}. Und wie bei jeder Technik gilt: Keine "
              "Methode wirkt bei allen zuverlässig {S5}."],
             []),
            ("MILD oder SSILD?",
             ["Die Forschung unterscheidet sie nicht, also wähl nach deinem Naturell. Wenn dir eine klare "
              "Absicht und eine Szene zum Einüben liegen, probier [MILD](/de/ratgeber/mild-technik-klartraum/). "
              "Wenn sich das Wiederholen eines Satzes nach Arbeit anfühlt oder deine Gedanken beim Vorstellen "
              "abschweifen, passt SSILD vielleicht besser. Beide in derselben Nacht zu kombinieren brachte in "
              "der Studie nichts zusätzlich {S7}: Nimm eine und bleib ein paar Wochen dabei."],
             []),
        ],
        "faq": [
            ("Wie viele Durchgänge soll ich machen?",
             "Üblich ist die Beschreibung: ein paar schnelle Durchgänge, dann mehrere langsame. Eine getestete "
             "Zahl gibt es nicht; zähl nicht genau und hör auf, wenn du den Schlaf kommen spürst."),
            ("Was, wenn ich während der Durchgänge einschlafe?",
             "Das ist in Ordnung. Schnelles Einschlafen nach der Technik ging in der größten Studie mit Erfolg "
             "einher {S7}."),
            ("Kann ich SSILD beim Zubettgehen üben?",
             "Kannst du, aber getestet wurde sie nach einem nächtlichen Aufwachen, etwa fünf Stunden nach "
             "Beginn der Nacht {S7}, wenn die Traumphasen länger sind."),
            ("Kann ich SSILD mit MILD kombinieren?",
             "Eine Mischung aus MILD und SSILD brachte in der größten Studie nichts zusätzlich {S7}. Nimm die, "
             "die dir lieber ist."),
            ("Gehören zu SSILD Atemübungen?",
             "Nein. Die Aufmerksamkeit wandert nur durch Sehen, Hören und Spüren; die Technik passt also zu "
             "Menschen, die ihre Atmung lieber in Ruhe lassen."),
        ],
    }

    DE["guides"]["reality_checks"] = {
        "slug": "realitaetschecks-funktionieren-sie",
        "nav": "Realitätschecks",
        "card": "Realitätschecks: die beliebtesten, was die Studien fanden und wann sie trotzdem helfen können.",
        "title": "Funktionieren Realitätschecks für Klarträume? | Onira",
        "desc": "Realitätschecks sind der beliebteste Klartraum-Tipp im Netz. Was sie sind, was zwei große "
                "Studien fanden und wann sie sich trotzdem lohnen.",
        "h1": "Realitätschecks: Funktionieren sie?",
        "lede": "Einen Text zweimal lesen, einen Finger gegen die Handfläche drücken, auf eine Uhr schauen: "
                "Realitätschecks sind das Erste, worauf die meisten stoßen, wenn sie nach Klarträumen suchen. "
                "Die Forschung gibt ihnen einen bescheidenen Platz.",
        "answer": "Für sich allein bringen sie wenig. In zwei der größten Studien waren Realitätschecks allein "
                  "die am wenigsten wirksame Technik {S9} und wirkten über eine Woche Übung nicht {S7}. Als Teil "
                  "einer kombinierten Übung können sie trotzdem helfen: Die Gruppe, die sie mit einem "
                  "nächtlichen Aufwachen und MILD verband, berichtete in der Übungswoche in 17,4 % der Nächte "
                  "Klarträume, gegenüber 9,4 % in der Woche davor {S7}. Wenn du nur Zeit für eine Technik "
                  "hast, nimm MILD.",
        "level": "advanced",
        "parent": "what_is_lucid",
        "safety_box": True,
        "sources": sources("S9", "S7", "S5", "S6"),
        "cta": cta,
        "sections": [
            ("Was Realitätschecks sind",
             ["Ein Realitätscheck ist ein kurzer Test, mehrmals am Tag, ob du träumst. Die Idee: Eine "
              "Gewohnheit, die du im Wachzustand oft übst, überträgt sich in die Träume. Eines Nachts machst "
              "du den Test im Traum, er schlägt fehl, und du merkst, dass du träumst.",
              "Die Idee ist reizvoll und leicht zu erklären, und wohl deshalb ist sie der häufigste Rat im "
              "Netz. Die Frage ist, ob sie funktioniert."],
             []),
            ("Die beliebten Checks",
             ["Die üblichen setzen auf Dinge, die sich in Träumen gern seltsam verhalten. Einen Text lesen, "
              "wegschauen und ihn noch einmal lesen, um zu sehen, ob er sich verändert hat. Einen Finger "
              "gegen die Handfläche der anderen Hand drücken, um zu sehen, ob er hindurchgeht. Zweimal auf "
              "eine Uhr schauen, um zu sehen, ob die Zeit einen Sinn ergibt.",
              "Keine uns bekannte Studie hat einen Check mit einem anderen verglichen, einen „besten“ Check "
              "gibt es also nicht. Wähl einen oder zwei, die du unauffällig überall machen kannst."],
             []),
            ("Methode, wenn du sie machst",
             [],
             ["Wähl einen oder zwei Checks und bleib dabei; wer jeden Tag wechselt, verzettelt seine "
              "Aufmerksamkeit.",
              "Knüpf sie an Momente statt an einen Timer: wenn dich etwas überrascht, wenn du durch eine Tür "
              "gehst, wenn du dein Handy in die Hand nimmst.",
              "Stell die Frage ernsthaft: „Träume ich gerade?“ Schau dich nach etwas Merkwürdigem um, bevor du "
              "antwortest. Ein mechanisch gemachter Check kommt kaum im Traum wieder.",
              "Notier in deinem [Tagebuch](/de/ratgeber/traumtagebuch-methode/), was in deinen Träumen "
              "wiederkehrt. Wenn du einen Check machst, sobald dir eines davon im Wachleben begegnet, "
              "verbindest du die Gewohnheit mit deinen eigenen Träumen.",
              "Kombinier sie mit einer nächtlichen Übung, MILD nach einem kurzen Aufwachen, an ein paar Nächten "
              "pro Woche. In diesem Rahmen waren sie Teil eines Ergebnisses {S7, S9}."]),
            ("Belege",
             ["Eine australische Studie mit 169 Personen verglich Realitätschecks, Wake back to bed und MILD. "
              "Alle drei zusammen steigerten das Klarträumen; Realitätschecks allein waren am wenigsten "
              "wirksam {S9}.",
              "Die International Lucid Dream Induction Study (355 Teilnehmende, eine Vergleichswoche, dann eine "
              "Übungswoche) fand Realitätschecks über eine Woche unwirksam. In der Gruppe, die "
              "Realitätschecks, Wake back to bed und MILD kombinierte, wurden in der Übungswoche in 17,4 % der "
              "Nächte Klarträume berichtet, gegenüber 9,4 % in der Vergleichswoche {S7}.",
              "Die Übersichtsarbeiten weisen in dieselbe Richtung: Keine Technik führt zuverlässig zu "
              "Klarträumen {S5}, und unter den im letzten Jahrzehnt untersuchten Techniken schnitt MILD am "
              "besten ab {S6}."],
             []),
            ("Wann sie trotzdem helfen können",
             ["Als Teil einer kombinierten Übung. Realitätschecks gehörten zur kombinierten Gruppe, die sich "
              "verbesserte {S7}, auch wenn sie allein wenig bewirkten. Sie kosten nachts nichts, dauern "
              "Sekunden und trainieren die Gewohnheit, Ungereimtheiten zu bemerken, und genau das übt MILD in "
              "der Vorstellung.",
              "Wenn sie dir Spaß machen, behalte sie als Ergänzung. Wenn sie sich wie eine Pflicht anfühlen, "
              "lass sie weg und steck die Mühe lieber in die Traumerinnerung und eine nächtliche Technik."],
             []),
            ("Grenzen",
             ["Die Belege betreffen kurze Zeiträume, in der größten Studie eine Woche Übung {S7}; ein "
              "langsamerer Effekt über Monate lässt sich also nicht ausschließen. Die Klarträume wurden selbst "
              "berichtet. Und innerhalb der kombinierten Gruppe lässt sich der Anteil jeder Technik nicht "
              "genau trennen {S7, S9}."],
             []),
            ("Ein ehrliches Fazit",
             ["Realitätschecks sind nicht nutzlos, aber sie sind nicht die Methode, als die sie oft "
              "dargestellt werden. Für sich allein brachten sie in den besten Studien wenig; ihr Platz ist "
              "neben einer nächtlichen Technik, nicht an ihrer Stelle. Wenn deine Zeit begrenzt ist, steck sie "
              "in die Traumerinnerung und in [MILD](/de/ratgeber/mild-technik-klartraum/)."],
             []),
        ],
        "faq": [
            ("Welcher Realitätscheck ist der beste?",
             "Keine uns bekannte Studie vergleicht sie. Wähl einen, den du überall machen kannst, und mach ihn "
             "mit echter Aufmerksamkeit."),
            ("Wie viele Realitätschecks am Tag?",
             "Eine getestete Zahl gibt es nicht. Eine Handvoll aufmerksamer Checks, an Momente deines Tages "
             "geknüpft, nützt mehr als Dutzende auf Autopilot."),
            ("Funktionieren Realitätschecks für sich allein?",
             "In den besten Studien nicht: In der einen am wenigsten wirksam {S9}, in der anderen über eine "
             "Woche unwirksam {S7}."),
            ("Können Realitätschecks schaden?",
             "Sie kosten keinen Schlaf. Wenn dich das Prüfen aber im Wachzustand zweifeln lässt, was real "
             "ist, oder dich ängstlich macht, hör auf, und sprich mit einer Fachperson, wenn das Gefühl "
             "bleibt."),
            ("Warum werden sie dann überall empfohlen?",
             "Sie sind leicht zu erklären und brauchen kein nächtliches Aufwachen. Die Forschung stützt sie "
             "nur als Teil einer kombinierten Übung {S7}."),
        ],
    }

    DE["guides"]["hypnosis_lucid"] = {
        "slug": "hypnose-und-klartraeume",
        "nav": "Hypnose und Klarträume",
        "card": "Hypnose und Klarträume: was die Studien zeigen, was nicht, und was Onira behauptet.",
        "title": "Hypnose und Klarträume: was die Forschung zeigt | Onira",
        "desc": "Kann Hypnose Klarträume auslösen? Was eine Studie von 1984 und eine strenge Wiederholung von "
                "2023 fanden, was sie nicht zeigen und was Onira sagt.",
        "h1": "Hypnose und Klarträume: was die Forschung zeigt",
        "lede": "Onira ist eine Hypnose-App, deshalb ist uns diese Seite wichtiger als die meisten. Sie sagt "
                "klar, was die Forschung zu Hypnose und Klarträumen gefunden hat, auch das Ergebnis, das der "
                "Hypnose nicht schmeichelt.",
        "answer": "Es wurde nicht gezeigt, dass Hypnose mehr Klarträume bringt als dieselbe Technik ohne sie. "
                  "Eine kleine Studie von 1984 berichtete auffällige Ergebnisse mit posthypnotischer Suggestion "
                  "{S10}, aber eine strengere Laborwiederholung von 2023 fand, dass ein Klangsignal im Schlaf "
                  "half, während Hypnose nichts hinzufügte: 3 %, 6 % und 6 % der Traumberichte waren luzide, in "
                  "der Kontrollbedingung, mit Klangsignal und mit Hypnose {S11}. Was Hypnose bieten kann, ist ein "
                  "angenehmer Weg, dich zu entspannen, die Absicht zu setzen und sie einzuüben.",
        "level": "advanced",
        "parent": "what_is_lucid",
        "safety_box": True,
        "sources": sources("S10", "S11", "S5", "S4", "S6", "S7"),
        "cta": cta,
        "sections": [
            ("Die Idee: eine Suggestion, die später wirkt",
             ["Eine posthypnotische Suggestion ist eine Suggestion, die während der Hypnose gegeben wird und "
              "danach wirken soll. Aufs Klarträumen übertragen hieße sie etwa: „Heute Nacht, wenn im Traum "
              "etwas Merkwürdiges passiert, wirst du erkennen, dass du träumst.“",
              "Die Idee ist alt und reizvoll, und eine systematische Übersicht von 2012 führte "
              "posthypnotische Suggestion unter den vielversprechenden, aber unbestätigten Methoden {S5}. Zwei "
              "Studien haben sie direkt getestet."],
             []),
            ("Die Studie von 1984",
             ["Die Dissertation von J. R. Dane an der University of Virginia, von der eine Zusammenfassung in "
              "Lucidity Letter erschien, verglich zwei Gruppen mit je 15 Personen: Die eine erhielt im "
              "Wachzustand Anleitungen zum Klarträumen, die andere dieselben Anleitungen plus "
              "posthypnotische Suggestion. Sie berichtete auffällige Ergebnisse für die Hypnosegruppe {S10}.",
              "Dieses Ergebnis wird oft zitiert, kann aber nicht viel tragen: zwei kleine Gruppen, eine "
              "Dissertation statt eines begutachteten Fachartikels, und nur eine Zusammenfassung verfügbar."],
             []),
            ("Die Wiederholung von 2023",
             ["Peters, Erlacher, Müller und Schredl führten eine strengere Laborstudie durch, veröffentlicht "
              "in Somnologie. Im Schlaf hörten die Teilnehmenden entweder ein akustisches Signal mit den "
              "Worten „Du träumst“ oder ein neutrales Signal (ihren eigenen Namen), mit oder ohne vorherige "
              "hypnotische Verstärkung {S11}.",
              "Das akustische Signal brachte mehr Klarträume als das neutrale. Die hypnotische Verstärkung "
              "fügte nichts hinzu. Nach strengen Kriterien zeigte sich Luzidität in 3 % der Traumberichte in "
              "der Kontrollbedingung, in 6 % mit dem akustischen Signal und in 6 % mit Hypnose {S11}.",
              "Anders gesagt: Entscheidend war ein Signal, das die träumende Person im Schlaf erreichte, nicht "
              "die Hypnose. Und selbst mit diesem Signal blieben Klarträume nach strengen Kriterien selten."],
             []),
            ("Was die Studien zeigen, und was nicht",
             ["Sie zeigen, dass Hypnose im bisher strengsten Test derselben Suggestion ohne Hypnose keine "
              "Klarträume hinzufügte {S11}. Nach diesem Ergebnis richtet sich Oniras Wortwahl.",
              "Sie zeigen nicht, dass Hypnose für alles rund ums Klarträumen nutzlos ist. Niemand hat gemessen, "
              "ob eine Hypnosesitzung MILD leichter, angenehmer oder über Wochen besser durchzuhalten macht. "
              "Und eine einzelne Laborstudie ist auch nicht das letzte Wort. Doch bis bessere Belege kommen, "
              "lautet die ehrliche Position: Hypnose ist ein Weg, eine Technik zu üben, kein Weg, ihre "
              "Ergebnisse zu verbessern."],
             []),
            ("Hypnose und Traumerinnerung",
             ["Hypnose wird auch für die Traumerinnerung eingesetzt. Deirdre Barrett, Psychologin in Harvard, "
              "hat beschrieben, wie sie Menschen, die sich selten an Träume erinnern, direkte Suggestionen "
              "gibt, sich an sie zu erinnern {S4}. Das sind klinische Beobachtungen, keine kontrollierte "
              "Studie; sie zeigen eine Anwendung, keinen belegten Effekt."],
             []),
            ("Wie Hypnose zu den wirksamen Techniken passt",
             ["Die am besten untersuchte Technik, MILD, schnitt in einer Übersicht über die Studien des "
              "letzten Jahrzehnts am wirksamsten ab {S6}. Ihr Kern ist eine Absicht und eine "
              "Vorstellungsübung: dir vorzustellen, wieder in einem Traum zu sein, etwas Merkwürdiges zu "
              "bemerken und zu erkennen, dass es ein Traum ist. Genau das bietet eine Hypnosesitzung ganz "
              "natürlich. SSILD, das in der größten Studie so gut wirkte wie MILD {S7}, ist ein Durchgang der "
              "Aufmerksamkeit durch die Sinne in vorgegebenem Tempo, den eine Sprecherstimme anleiten kann.",
              "Und in dieser Studie ging schnelles Einschlafen nach der Technik mit Erfolg einher {S7}. Eine "
              "Sitzung, die dich am Ende in den Schlaf gleiten lässt, statt dich zu wecken, passt dazu."],
             []),
            ("Methode: MILD mit Hypnose üben",
             ["Wenn du beides verbinden willst, empfehlen wir diesen Ablauf, während eines kurzen Aufwachens "
              "nach etwa fünf Stunden Schlaf, an ein paar Nächten pro Woche:"],
             ["Komm zur Ruhe und entspann dich: mit einer kurzen Induktion oder deiner eigenen "
              "[Selbsthypnose](/de/ratgeber/selbsthypnose-lernen/)-Routine.",
              "Ruf dir den Traum, aus dem du gerade aufgewacht bist, im Detail in Erinnerung.",
              "Setz die Absicht: „Wenn ich das nächste Mal träume, merke ich, dass ich träume.“",
              "Übe in der Vorstellung: Stell dir vor, wieder im Traum zu sein, ein merkwürdiges Detail zu "
              "bemerken und in Ruhe zu erkennen, dass es ein Traum ist.",
              "Lass die Sitzung in den Schlaf übergehen, ohne Aufwecken am Ende."]),
            ("Was Onira behauptet, und was nicht",
             ["Onira nutzt Hypnose für das, was sie hier gut kann: entspannen, die Absicht klar setzen, sie "
              "einüben und dich einschlafen lassen. Wir behaupten nicht, dass Hypnose Klarträume "
              "wahrscheinlicher macht als dieselbe Technik ohne sie, wir versprechen in keiner Nacht einen "
              "Klartraum, und wir bieten keine Substanzen oder Nahrungsergänzungsmittel an.",
              "Wenn du anderswo liest, Hypnose sei eine Abkürzung zum Klartraum, prüf die Quelle. Die "
              "strengste uns bekannte Studie sagt etwas anderes {S11}."],
             []),
        ],
        "faq": [
            ("Kann Hypnose mir Klarträume verschaffen?",
             "Das wurde nicht gezeigt. In der strengsten Studie fügte hypnotische Verstärkung demselben Signal "
             "ohne Hypnose nichts hinzu {S11}. Hypnose kann dir helfen, dich zu entspannen, die Absicht zu "
             "setzen und sie einzuüben."),
            ("Ist die Studie von 1984 falsch?",
             "Das können wir nicht sagen. Sie berichtete auffällige Ergebnisse mit zwei Gruppen von je 15 "
             "Personen {S10}, aber es war eine Dissertation, die wir nur aus einer Zusammenfassung kennen, und "
             "die strengere Wiederholung von 2023 fand keinen Effekt der Hypnose {S11}."),
            ("Ist Hypnose derselbe Zustand wie ein Klartraum?",
             "Nein. Hypnose wird im Wachzustand geübt, mit gebündelter Aufmerksamkeit; ein Klartraum passiert "
             "im Schlaf. Hypnose kann dich in Richtung Schlaf führen, deshalb kann eine Sitzung damit enden, "
             "dass du hinübergleitest."),
            ("Kann Hypnose mir helfen, mich an meine Träume zu erinnern?",
             "Hypnotische Suggestionen zur Traumerinnerung werden in der klinischen Praxis eingesetzt, auch "
             "bei Menschen, die sich selten an Träume erinnern {S4}. Das ist klinische Erfahrung, keine "
             "Studie."),
            ("Warum nutzt Onira dann Hypnose für Träume?",
             "Weil die am besten belegten Techniken Entspannung, eine Absicht und eine Vorstellungsübung "
             "verlangen {S6, S7}, und eine geführte Sitzung ein angenehmer Weg ist, alle drei zu üben. Wir "
             "sagen, was sie leistet, und nicht mehr."),
        ],
    }

    DE["guides"]["tlr"] = {
        "slug": "klaenge-und-klartraeume-tlr",
        "nav": "Klangsignale im Schlaf (TLR)",
        "card": "Klangsignale im Schlaf (TLR): wie es funktioniert, die Labor- und Heimstudien und was ein Handy "
                "kann.",
        "title": "Klangsignale für Klarträume (TLR) | Onira",
        "desc": "Targeted Lucidity Reactivation (TLR): ein vor dem Schlaf gelernter Klang, im Traumschlaf "
                "erneut abgespielt. Labor- und Heimstudien, Grenzen, Handy.",
        "h1": "Klangsignale im Schlaf (TLR): die neueste Methode",
        "lede": "Der neueste Ansatz zum Klarträumen setzt nicht nur auf das, was du vor dem Schlafen tust: Er "
                "schickt eine Erinnerung in den Traum selbst. Die ersten Ergebnisse sind vielversprechend, und "
                "die Methode ist noch experimentell.",
        "answer": "Bei Targeted Lucidity Reactivation (TLR) wird ein Klang, manchmal zusammen mit einem Licht, vor "
                  "dem Schlafen mit einer kurzen Übung für eine luzide Geisteshaltung verknüpft und dann im "
                  "Traumschlaf leise wieder abgespielt, damit du ihn im Traum wiedererkennst. Bei einem "
                  "Mittagsschlaf im Labor hatten 50 % der Teilnehmenden mit Signalen einen bestätigten "
                  "Klartraum, gegenüber 17 % ohne Signale {S12}; mit einer Handy-App zu Hause stiegen die "
                  "Klarträume im Schnitt von 0,74 auf 2,11 pro Woche {S15}. Vielversprechend, noch "
                  "experimentell.",
        "level": "advanced",
        "parent": "what_is_lucid",
        "safety_box": True,
        "sources": sources("S12", "S15", "S11"),
        "cta": cta,
        "sections": [
            ("Wie es funktioniert",
             ["Vor dem Schlafen machst du eine Übung, die dich in eine luzide Geisteshaltung bringen soll, "
              "während ein bestimmter Klang (und in manchen Studien ein Licht) läuft. Das Signal wird mit "
              "dieser Geisteshaltung verknüpft. Später, im Traumschlaf (REM-Schlaf), wird dasselbe Signal "
              "leise wieder abgespielt. Ziel ist, dass die träumende Person es im Traum wiedererkennt und "
              "sich erinnert, zu fragen, ob das ein Traum ist {S12, S15}.",
              "Der Name sagt es: Das Signal reaktiviert in einem gezielten Moment, was vor dem Schlafen "
              "trainiert wurde."],
             []),
            ("Methode, wie die Studien sie durchführten",
             ["So liefen die Forschungsprotokolle ab. Das ist eine Beschreibung, keine Anleitung für zu "
              "Hause."],
             ["Vor dem Schlafen: eine Trainingseinheit, in der das Signal läuft, während die teilnehmende "
              "Person die Übung für die luzide Geisteshaltung macht {S12, S15}.",
              "Im Schlaf: Das Signal wird leise wieder abgespielt. Im Labor wurde der Schlaf überwacht, damit "
              "das Signal im Traumschlaf kommen konnte {S12}; zu Hause spielte eine Handy-App es ab, ohne die "
              "Schlafphase zu kennen {S15}.",
              "Im Traum: Die träumende Person erkennt das Signal vielleicht wieder und merkt, dass es ein "
              "Traum ist.",
              "Im Labor wurde ein Klartraum durch ein Signal bestätigt, das die schlafende Person aus dem "
              "Traum heraus gab {S12}."]),
            ("Die Laborstudie",
             ["Carr, Konkoly, Mallett und Kollegen testeten TLR während eines morgendlichen Schläfchens im "
              "Labor. Von den Teilnehmenden, die im Schlaf die Signale erhielten, hatten 50 % einen durch "
              "Signal bestätigten Klartraum, gegenüber 17 % derer, die im Schlaf keine Signale bekamen. Die "
              "Stichprobe war klein {S12}."],
             []),
            ("Die Heimstudie",
             ["Konkoly, Whitmore, Mallett, Mazurek und Paller übertrugen die Methode nach Hause, mit einer "
              "Smartphone-App und ohne Bestimmung der Schlafphasen. Im Schnitt stiegen die Klarträume von 0,74 "
              "auf 2,11 pro Woche. In abwechselnden Nächten schnitt das trainierte Signal besser ab als "
              "Scheinsignale oder gar keine Signale: 17 % gegenüber 5 % der Teilnehmenden in einem der "
              "Vergleiche {S15}."],
             []),
            ("Ein verwandtes Ergebnis",
             ["Eine Laborstudie von 2023 fand etwas Ähnliches: Ein gesprochenes Signal im Schlaf, „Du "
              "träumst“, brachte mehr Klarträume als ein neutrales Signal, während vorherige Hypnose nicht "
              "half {S11}. In dieser Studie zählte das Signal im Schlaf, nicht die Hypnose."],
             []),
            ("Grenzen",
             ["Die Laborstichprobe war klein {S12}. Für die Heimstudie nennen die Autorinnen und Autoren selbst "
              "zwei Grenzen: Ohne Bestimmung der Schlafphasen kann die App nicht gezielt den Traumschlaf "
              "treffen, und die Signale können die schlafende Person wecken {S15}. Die Werte von zu Hause "
              "sind Durchschnitte, und dies sind erst die ersten Studien zu der Methode."],
             []),
            ("Was ein Handy kann, und was nicht",
             ["Ein Handy kann das Training vor dem Schlafen leiten und das Signal in der Nacht abspielen. Das "
              "macht TLR zur vielversprechendsten „technischen“ Methode, und zur einzigen, die ein Handy zum "
              "Teil übernehmen kann.",
              "Was es ohne Messung der Schlafphasen nicht kann: wissen, wann du im Traumschlaf bist. Ein "
              "Signal zur falschen Zeit bewirkt vielleicht nichts, und ein zu lautes Signal kann dich wecken "
              "{S15}, was Schlaf kostet wie jedes nächtliche Aufwachen. Onira bietet heute keine Klangsignale "
              "an."],
             []),
        ],
        "faq": [
            ("Kann ich TLR zu Hause ausprobieren?",
             "Die Heimstudie nutzte eine Forschungs-App {S15}. Für andere Apps kennen wir keine Belege; sieh "
             "jeden Aufbau zu Hause also als Experiment, halte den Klang leise und hör auf, wenn er dich weckt."),
            ("Weckt mich der Klang auf?",
             "Das kann passieren: Die Autorinnen und Autoren der Heimstudie nennen das Wecken als Grenze {S15}. "
             "Das ist der wichtigste Kompromiss, wenn Signale abgespielt werden, ohne die Schlafphase zu "
             "kennen."),
            ("Ist TLR besser als MILD?",
             "In den Studien, auf die wir uns stützen, wurden sie nicht direkt verglichen. TLR ergänzt eine "
             "Übung vor dem Schlafen um ein Signal im Schlaf; die bisherigen Ergebnisse sind "
             "vielversprechend, stammen aber aus kleinen oder frühen Studien {S12, S15}."),
            ("Ist das dasselbe, wie im Schlaf Hypnose zu hören?",
             "Nein. TLR nutzt ein kurzes Signal, das mit einer Trainingsübung verknüpft ist. In einer "
             "verwandten Studie half ein Signal im Schlaf, und Hypnose fügte nichts hinzu {S11}."),
            ("Ist es sicher?",
             "Die Studien berichteten nicht im Detail über Risiken. Signale, die dich wecken, kosten Schlaf; "
             "es gelten also die Vorsichtsregeln für nächtliches Üben unten."),
        ],
    }

    DE["guides"]["lucid_risks"] = {
        "slug": "klartraum-risiken-studien",
        "nav": "Klartraum-Risiken: die Studien",
        "card": "Die Risiken des Klartraumtrainings, Studie für Studie: Schlaf, Dissoziation, Schlafparalyse, "
                "Albträume.",
        "title": "Klartraum-Risiken: was die Studien sagen | Onira",
        "desc": "Die Studien zu Klartraum-Risiken: zerstückelter Schlaf, Dissoziation nach gezieltem Training, "
                "Schlafparalyse, Albträume. Was sie zeigen.",
        "h1": "Klartraum-Risiken: was die Studien sagen",
        "lede": "Die Einstiegsseite zur Sicherheit gibt die praktische Antwort. Diese hier geht die Studien "
                "dahinter durch, was jede gefunden hat und wie viel Gewicht sie tragen kann.",
        "answer": "Die wichtigste bekannte Kehrseite ist der Schlaf: Techniken, die auf nächtlichem Aufwachen "
                  "beruhen, zerstückeln ihn, das ist ihr Prinzip {S16}. In einer Studie, die Menschen zwei "
                  "Monate lang begleitete, sagte gezieltes Herbeiführen mehr Dissoziation und Schizotypie "
                  "voraus, während die Häufigkeit von Klarträumen nicht mit psychischen Störungen zusammenhing "
                  "{S17}. Schlafparalyse und Klarträumen treten oft gemeinsam auf {S21}. Die Belege sind früh "
                  "und gemischt {S18}: genug für Vorsicht, nicht für Alarm.",
        "level": "advanced",
        "parent": "lucid_safe",
        "safety_box": True,
        "sources": sources("S16", "S17", "S18", "S21", "S19", "S13", "S14"),
        "cta": cta,
        "sections": [
            ("Zwei verschiedene Fragen",
             ["„Ist Klarträumen riskant?“ vermischt zwei Fragen. Die eine betrifft das Erleben von "
              "Klarträumen, das etwa die Hälfte der Erwachsenen mindestens einmal hatte {S14}. Die andere "
              "betrifft gezieltes Training dafür, mit nächtlichem Aufwachen, Techniken und wochenlanger "
              "Mühe.",
              "Die bisherige Forschung trennt beides, und der Unterschied zählt: Die gefundenen Kosten "
              "betreffen gezieltes Training, nicht Klarträume als solche {S17}."],
             []),
            ("Zerstückelter Schlaf",
             ["Die am besten belegten Techniken werden während eines nächtlichen Aufwachens geübt, das den "
              "Schlaf unterbricht, das ist ihr Prinzip. Vallat und Ruby argumentieren, dass über dem Interesse "
              "am Nutzen des Klarträumens die Risiken häufigen gezielten Herbeiführens übersehen wurden, allen "
              "voran der gestörte Schlaf {S16}.",
              "Diesen Preis zahlt in gewissem Maß jeder, der trainiert. Deshalb raten wir zu höchstens zwei "
              "oder drei Nächten pro Woche, und zu keiner bei Schlafstörungen."],
             []),
            ("Dissoziation und Schizotypie",
             ["Aviram und Soffer-Dudek untersuchten 187 Personen, von denen 78 zwei Monate später erneut "
              "befragt wurden. Gezielte Versuche, Klarträume herbeizuführen, sagten über diese zwei Monate "
              "einen Anstieg von Dissoziation (sich von sich selbst oder der Umgebung losgelöst fühlen) und "
              "Schizotypie (eine Neigung zu ungewöhnlichen Wahrnehmungen und Überzeugungen) voraus. Die "
              "Häufigkeit von Klarträumen selbst hing nicht mit psychischen Störungen zusammen, und die "
              "Intensität von Klarträumen hing umgekehrt mit mehreren Symptomen zusammen {S17}.",
              "In einem späteren Kommentar fragt Soffer-Dudek, ob Klarträume gut für uns sind, und nennt die "
              "Beleglage gemischt {S18}. Zusammen gelesen: Dass Klarträume schaden, ist nicht gezeigt, aber "
              "ihnen gezielt nachzujagen passt vielleicht nicht zu jedem, besonders nicht zu Menschen, die zu "
              "Dissoziation neigen."],
             []),
            ("Schlafparalyse",
             ["Bei einer Schlafparalyse wacht der Geist auf, während der Körper noch in der Reglosigkeit des "
              "Traumschlafs steckt, manchmal mit lebhaften und beängstigenden Bildern. In einer Befragung von "
              "1.928 Personen fanden Denis und Poerio, dass Schlafparalyse und die Häufigkeit von Klarträumen "
              "positiv zusammenhingen, am stärksten bei Episoden mit vestibulär-motorischen Empfindungen "
              "(Bewegungsgefühlen, etwa Schweben). Dissoziative Erfahrungen sagten beides voraus {S21}.",
              "Ein Zusammenhang in einer Befragung zeigt nicht, dass das eine das andere verursacht. Aber wenn "
              "dir Schlafparalyse Angst macht, ist das ein guter Grund, nicht zu trainieren. Sie geht von "
              "selbst vorbei; es kann helfen, dich auf eine kleine Bewegung zu konzentrieren, einen Finger oder "
              "einen Zeh, oder auf ein Geräusch im Raum. Dieser Rat ist gängige Praxis, kein Studienergebnis. "
              "Häufige oder beängstigende Episoden gehören zu einer Ärztin oder einem Arzt."],
             []),
            ("Albträume und Klartraumtherapie",
             ["Klarträumen wird als Behandlung von Albträumen untersucht. Eine Übersicht von 2019 fand 10 "
              "Studien, meist Fallberichte, und nannte die Belege spärlich und widersprüchlich {S19}.",
              "Es bleibt also Forschung, keine Behandlung, die man allein ausprobiert. Wiederkehrende "
              "Albträume, besonders nach einem traumatischen Erlebnis, brauchen ärztlichen oder "
              "schlafmedizinischen Rat; Onira bietet keine Sitzungen gegen Albträume an."],
             []),
            ("Was die Studien nicht zeigen",
             ["Sie zeigen nicht, dass Klarträume selbst schaden. In der Verlaufsstudie hing die Häufigkeit von "
              "Klarträumen nicht mit psychischen Störungen zusammen, und intensivere Klarträume gingen mit "
              "weniger Symptomen einher {S17}. Die meisten Befunde sind Zusammenhänge aus Befragungen, die "
              "nicht sagen können, was was verursacht {S18, S21}.",
              "Sie zeigen aber auch nicht, dass Training für alle sicher ist. An der zweimonatigen "
              "Nachbefragung nahmen 78 Personen teil {S17}: ein Warnsignal, das man ernst nehmen sollte, keine "
              "Messung des Risikos."],
             []),
            ("Substanzen",
             ["Manche Substanzen werden als Hilfsmittel für Klarträume verkauft oder diskutiert. Sie sind ein "
              "medizinisches Thema: Sprich mit einer Ärztin oder einem Arzt. Onira bietet so etwas nicht an."],
             []),
            ("Wie du das abwägst",
             ["Ein vernünftiger Weg, die Forschung in die Praxis umzusetzen:"],
             ["Fang damit an, dich an deine Träume zu erinnern. Ein Nachteil ist nicht bekannt, und gute "
              "Erinnerung kommt ohnehin zuerst.",
              "Prüf die Gegenanzeigen im Kasten unten. Wenn eine auf dich zutrifft, trainiere nicht.",
              "Wenn du trainierst, beschränke das nächtliche Aufwachen auf zwei oder drei Nächte pro Woche, "
              "nie vor einem Tag, an dem du früh Auto fahren oder voll wach sein musst.",
              "Achte auf drei Zeichen: Dein Schlaf wird schlechter, die Übung macht dich ängstlich, oder "
              "Träume lassen sich kaum noch vom Wachleben unterscheiden.",
              "Wenn eines auftritt, hör mit dem nächtlichen Üben auf und sprich mit einer Fachperson. Behalte "
              "das Tagebuch, wenn es dir Freude macht."]),
            ("Der Nutzen, kurz",
             ["Menschen nutzen Klarträume, um den Traum zu genießen, um eine Bewegung zu üben oder um einer "
              "Idee nachzugehen {S13}. Die Forschung zu diesen Anwendungen steht noch am Anfang; es sind also "
              "Gründe, warum Menschen üben, kein belegter Nutzen, den man gegen die Kosten aufrechnen kann."],
             []),
        ],
        "faq": [
            ("Kann man durch Klarträumen den Bezug zur Realität verlieren?",
             "Die Forschung zeigt nicht, dass Klarträume das bewirken. Sie bringt gezieltes Training aber bei "
             "manchen Menschen mit mehr Dissoziation in Verbindung {S17}. Wenn sich Träume kaum noch vom "
             "Wachleben unterscheiden lassen, hör auf und sprich mit einer Fachperson."),
            ("Ist Klarträumen schlecht für den Schlaf?",
             "Von Klarträumen selbst ist nicht bekannt, dass sie dem Schlaf schaden. Training, das dich nachts "
             "weckt, kostet aber Schlaf {S16}; deshalb raten wir zu höchstens zwei oder drei Nächten pro "
             "Woche."),
            ("Ist Schlafparalyse gefährlich?",
             "Sie ist eher beängstigend als nachweislich gefährlich, und sie geht von selbst vorbei. Sie hängt "
             "mit Klarträumen zusammen {S21}. Wenn die Episoden häufig sind oder dir Angst machen, sprich mit "
             "einer Ärztin oder einem Arzt und trainiere keine Klarträume."),
            ("Kann Klarträumen Albträume heilen?",
             "Das wird untersucht, aber die Belege sind spärlich und widersprüchlich {S19}. Bei "
             "wiederkehrenden Albträumen wende dich an eine Ärztin, einen Arzt oder eine schlafmedizinische "
             "Fachperson."),
            ("Und Galantamin oder Nahrungsergänzungsmittel?",
             "Das ist ein medizinisches Thema. Sprich mit einer Ärztin oder einem Arzt; Onira bietet so etwas "
             "nicht an."),
        ],
    }
