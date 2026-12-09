# -*- coding: utf-8 -*-
"""The Dreams theme page and the 0.19 home news, in all five languages (Onira 0.19.0, 2026-12-09).

Dreams shipped in the app as a group of the Sleep theme: "Prepare tonight" (choose how you wake,
unlock the night with one ad, then the bedtime recall session, about 20 minutes), the lucid dream
night session (about 10 minutes, after a night awakening, at most three nights in seven), the
private dream journal, and "Fall back asleep". This module gives it a theme page of its own next to
Sleep, points the Sleep page at it, and replaces the home page news. Facts must match the app
(docs/dreams/ and the app strings in the mindease repo); the precautions match its dialog.
"""

APP_LINK = "/app/session/dream_recall/"

_EN = {
    "slug": "dreams",
    "prewritten": True,
    "nav": "Dreams",
    "card": "Remember your dreams, practise lucid dreaming, keep a private journal.",
    "title": "Hypnosis to Remember Your Dreams & Lucid Dream | Onira",
    "desc": "A bedtime session to remember your dreams, a short night session to practise lucid "
            "dreaming, and a private dream journal. Free on Android.",
    "h1": "Remember your dreams, and learn to notice them",
    "lede": "Three moments of the night in one place: a session as you fall asleep, a short practice "
            "if you wake in the night, and a journal for the morning.",
    "why_title": "Why remembering dreams is something you can train",
    "why": [
        "Most people dream several times a night and forget almost all of it within minutes of "
        "waking. What brings dreams back is mostly attention: deciding at bedtime that you want to "
        "remember, and writing down whatever is left before you move in the morning. Keeping a "
        "dream diary raised recall in people who rarely remembered their dreams.",
        "Lucid dreaming, noticing that you are dreaming while it happens, is a skill too. The "
        "best-supported technique is simple: after waking in the night, replay the dream you just "
        "left and tell yourself that next time you will notice you are dreaming, as you drift off "
        "again. Onira's night session walks you through exactly that, slowly, so you fall back "
        "asleep instead of lying awake rehearsing.",
    ],
    "works_on": [
        "Tonight: “Prepare tonight” asks how you will wake up (naturally, with your phone's "
        "alarm, or not at all), then plays the bedtime session to remember your dreams, about 20 minutes.",
        "In the night: a 10-minute lucid dream session after a night awakening, at most three nights "
        "a week, so the practice never eats into your sleep.",
        "On waking: a dream journal with an optional morning reminder. Even “nothing "
        "remembered” counts.",
        "And “Fall back asleep”, a quiet session for the nights you wake up without meaning to.",
    ],
    "expect": "Start with the bedtime session and the journal: they are for everyone, and most people "
              "remember more within a week or two. Lucid dreams take longer, and many nights will "
              "not bring one. One short ad in the evening unlocks the two dream sessions until "
              "10 a.m.; no ad ever plays in the night. "
              "Already have Onira? [Open Dreams in the app](" + APP_LINK + ").",
    "faq": [
        ("Is the dream journal private?",
         "Yes. It is never sent to Onira and nobody reads it. Like the rest of the app's data, "
         "Android may back it up to your Google account; you can switch that off in Settings."),
        ("Is lucid dream training safe?",
         "For most people, yes, but waking up on purpose costs some sleep, and research links "
         "deliberate training with more dissociation in some people. Skip the night practice if "
         "you have had psychosis, nightmares after a trauma, insomnia, or frightening sleep "
         "paralysis. More in [is lucid dreaming safe?](/guides/is-lucid-dreaming-safe/)."),
        ("Do I have to wake up in the night?",
         "No. The bedtime session and the journal work on their own. The night session is for "
         "people who want to try lucid dreaming, and works best after a night awakening."),
        ("Where can I read more first?",
         "Our [dreams guide](/guides/remember-dreams-and-lucid-dreaming/) covers dream recall, "
         "lucid dreaming techniques and the research behind them."),
    ],
}

_FR = {
    "slug": "reves",
    "prewritten": True,
    "nav": "Rêves",
    "card": "Se souvenir de ses rêves, s'entraîner au rêve lucide, tenir un journal privé.",
    "title": "Hypnose pour se souvenir de ses rêves et rêve lucide | Onira",
    "desc": "Une séance au coucher pour se souvenir de ses rêves, une courte séance de nuit pour "
            "le rêve lucide et un journal de rêves privé. Gratuit sur Android.",
    "h1": "Se souvenir de ses rêves, et apprendre à les reconnaître",
    "lede": "Trois moments de la nuit au même endroit : une séance pour s'endormir, une courte "
            "pratique si l'on se réveille la nuit, et un journal pour le matin.",
    "why_title": "Pourquoi se souvenir de ses rêves s'entraîne",
    "why": [
        "On rêve plusieurs fois par nuit, et on oublie presque tout dans les minutes qui suivent le "
        "réveil. Ce qui ramène les rêves, c'est surtout l'attention : décider au coucher qu'on veut "
        "s'en souvenir, puis noter ce qui reste avant de bouger, le matin. Tenir un journal de rêves "
        "a augmenté le rappel chez les personnes qui s'en souvenaient rarement.",
        "Le rêve lucide, remarquer qu'on rêve pendant le rêve, s'apprend aussi. La technique la mieux "
        "étayée est simple : après un réveil nocturne, repasser le rêve qu'on vient de quitter et se "
        "dire que la prochaine fois, on remarquera qu'on rêve, en se rendormant. La séance de nuit "
        "d'Onira vous y guide lentement, pour que vous vous rendormiez au lieu de rester éveillé à "
        "répéter.",
    ],
    "works_on": [
        "Ce soir : « Préparer la nuit » demande comment vous vous réveillerez (naturellement, avec "
        "le réveil du téléphone, ou pas du tout), puis lance la séance du coucher pour se souvenir "
        "de ses rêves, environ 20 minutes.",
        "Pendant la nuit : une séance de rêve lucide de 10 minutes après un réveil, trois nuits par "
        "semaine au plus, pour que la pratique n'empiète pas sur le sommeil.",
        "Au réveil : un journal de rêves, avec un rappel le matin si vous le voulez. Même « rien "
        "retenu » compte.",
        "Et « Se rendormir », une séance douce pour les nuits où l'on se réveille sans le vouloir.",
    ],
    "expect": "Commencez par la séance du coucher et le journal : ils conviennent à tout le monde, et "
              "la plupart des gens se souviennent de davantage de rêves en une ou deux semaines. Les "
              "rêves lucides demandent plus de temps, et beaucoup de nuits n'en apportent pas. Une "
              "courte publicité le soir débloque les deux séances de rêve jusqu'à 10 h ; aucune "
              "publicité ne passe la nuit. "
              "Vous avez déjà Onira ? [Ouvrir Rêves dans l'appli](" + APP_LINK + ").",
    "faq": [
        ("Le journal de rêves est-il privé ?",
         "Oui. Il n'est jamais envoyé à Onira et personne ne le lit. Comme le reste des données de "
         "l'appli, Android peut le sauvegarder sur votre compte Google ; vous pouvez le désactiver "
         "dans les réglages."),
        ("S'entraîner au rêve lucide est-il sans risque ?",
         "Pour la plupart des gens, oui, mais se réveiller exprès coûte un peu de sommeil, et la "
         "recherche associe l'entraînement volontaire à davantage de dissociation chez certaines "
         "personnes. Évitez la pratique de nuit en cas d'antécédent de psychose, de cauchemars après "
         "un traumatisme, d'insomnie ou de paralysie du sommeil qui vous effraie. Plus de détails : "
         "[le rêve lucide est-il dangereux ?](/fr/guides/le-reve-lucide-est-il-dangereux/)."),
        ("Faut-il se réveiller la nuit ?",
         "Non. La séance du coucher et le journal fonctionnent seuls. La séance de nuit s'adresse à "
         "ceux qui veulent essayer le rêve lucide, et marche mieux après un réveil nocturne."),
        ("Où en savoir plus avant de commencer ?",
         "Notre [guide des rêves](/fr/guides/se-souvenir-de-ses-reves-et-reve-lucide/) présente le "
         "souvenir des rêves, les techniques de rêve lucide et les études qui les appuient."),
    ],
}

_ES = {
    "slug": "suenos",
    "prewritten": True,
    "nav": "Sueños",
    "card": "Recordar tus sueños, practicar el sueño lúcido, llevar un diario privado.",
    "title": "Hipnosis para recordar tus sueños y sueño lúcido | Onira",
    "desc": "Una sesión al acostarte para recordar tus sueños, una breve sesión nocturna para "
            "practicar el sueño lúcido y un diario de sueños privado. Gratis en Android.",
    "h1": "Recuerda tus sueños y aprende a reconocerlos",
    "lede": "Tres momentos de la noche en un solo lugar: una sesión para dormirte, una práctica breve "
            "si te despiertas de noche y un diario para la mañana.",
    "why_title": "Por qué recordar los sueños se puede entrenar",
    "why": [
        "Soñamos varias veces cada noche y olvidamos casi todo en los minutos siguientes al despertar. "
        "Lo que devuelve los sueños es sobre todo la atención: decidir al acostarte que quieres "
        "recordarlos y anotar lo que quede antes de moverte por la mañana. Llevar un diario de sueños "
        "aumentó el recuerdo en personas que casi nunca recordaban sus sueños.",
        "El sueño lúcido, darte cuenta de que sueñas mientras sueñas, también se aprende. La técnica "
        "con más respaldo es sencilla: tras despertarte de noche, repasa el sueño que acabas de dejar "
        "y dite que la próxima vez notarás que estás soñando, mientras vuelves a dormirte. La sesión "
        "nocturna de Onira te guía en eso despacio, para que vuelvas a dormirte en lugar de quedarte "
        "despierto repitiéndolo.",
    ],
    "works_on": [
        "Esta noche: «Preparar la noche» te pregunta cómo te despertarás (de forma natural, con la "
        "alarma del teléfono o no te despertarás) y luego reproduce la sesión para recordar tus "
        "sueños, unos 20 minutos.",
        "Durante la noche: una sesión de sueño lúcido de 10 minutos tras un despertar, tres noches por "
        "semana como máximo, para que la práctica no te quite sueño.",
        "Al despertar: un diario de sueños, con un recordatorio por la mañana si lo quieres. Incluso "
        "«no recuerdo nada» cuenta.",
        "Y «Volver a dormir», una sesión tranquila para las noches en que te despiertas sin querer.",
    ],
    "expect": "Empieza por la sesión al acostarte y el diario: sirven a todo el mundo, y la mayoría de "
              "las personas recuerdan más sueños en una o dos semanas. Los sueños lúcidos tardan más, y "
              "muchas noches no traerán ninguno. Un anuncio breve por la noche desbloquea las dos "
              "sesiones de sueños hasta las 10 h; nunca se reproduce un anuncio de madrugada. "
              "¿Ya tienes Onira? [Abrir Sueños en la app](" + APP_LINK + ").",
    "faq": [
        ("¿El diario de sueños es privado?",
         "Sí. Nunca se envía a Onira y nadie lo lee. Como el resto de los datos de la app, Android "
         "puede guardar una copia en tu cuenta de Google; puedes desactivarlo en Ajustes."),
        ("¿Es seguro entrenar el sueño lúcido?",
         "Para la mayoría, sí, pero despertarse a propósito cuesta algo de sueño, y la investigación "
         "relaciona el entrenamiento deliberado con más disociación en algunas personas. Evita la "
         "práctica nocturna si has tenido psicosis, pesadillas tras un trauma, insomnio o una "
         "parálisis del sueño que te asusta. Más en "
         "[¿son peligrosos los sueños lúcidos?](/es/guias/son-peligrosos-los-suenos-lucidos/)."),
        ("¿Tengo que despertarme de noche?",
         "No. La sesión al acostarte y el diario funcionan por sí solos. La sesión nocturna es para "
         "quien quiere probar el sueño lúcido y funciona mejor tras un despertar nocturno."),
        ("¿Dónde puedo leer más antes de empezar?",
         "Nuestra [guía de los sueños](/es/guias/recordar-suenos-y-suenos-lucidos/) explica cómo "
         "recordar los sueños, las técnicas de sueño lúcido y los estudios que las respaldan."),
    ],
}

_PT = {
    "slug": "sonhos",
    "prewritten": True,
    "nav": "Sonhos",
    "card": "Lembrar dos seus sonhos, praticar o sonho lúcido, manter um diário privado.",
    "title": "Hipnose para lembrar dos sonhos e sonho lúcido | Onira",
    "desc": "Uma sessão na hora de dormir para lembrar dos sonhos, uma sessão noturna curta para "
            "o sonho lúcido e um diário de sonhos privado. Grátis no Android.",
    "h1": "Lembre dos seus sonhos e aprenda a reconhecê-los",
    "lede": "Três momentos da noite em um só lugar: uma sessão para adormecer, uma prática curta se "
            "você acordar de madrugada e um diário para a manhã.",
    "why_title": "Por que lembrar dos sonhos é algo que se treina",
    "why": [
        "Sonhamos várias vezes por noite e esquecemos quase tudo nos minutos depois de acordar. O que "
        "traz os sonhos de volta é sobretudo a atenção: decidir na hora de dormir que você quer "
        "lembrar e anotar o que restou antes de se mexer, de manhã. Manter um diário de sonhos "
        "aumentou a lembrança em pessoas que raramente lembravam dos sonhos.",
        "O sonho lúcido, perceber que está sonhando enquanto sonha, também se aprende. A técnica com "
        "mais respaldo é simples: depois de acordar de madrugada, repasse o sonho que acabou de deixar "
        "e diga a si mesmo que, da próxima vez, vai perceber que está sonhando, enquanto volta a "
        "dormir. A sessão noturna do Onira conduz você por isso devagar, para que volte a dormir em "
        "vez de ficar acordado repetindo.",
    ],
    "works_on": [
        "Hoje à noite: “Preparar a noite” pergunta como você vai acordar (naturalmente, com o "
        "despertador do celular ou não vai acordar) e depois toca a sessão para lembrar dos sonhos, "
        "cerca de 20 minutos.",
        "De madrugada: uma sessão de sonho lúcido de 10 minutos depois de um despertar, no máximo três "
        "noites por semana, para que a prática não roube seu sono.",
        "Ao acordar: um diário de sonhos, com um lembrete de manhã se você quiser. Até “não lembro "
        "de nada” conta.",
        "E “Voltar a dormir”, uma sessão tranquila para as noites em que você acorda sem querer.",
    ],
    "expect": "Comece pela sessão da hora de dormir e pelo diário: servem para todo mundo, e a maioria "
              "das pessoas lembra de mais sonhos em uma ou duas semanas. Os sonhos lúcidos levam mais "
              "tempo, e muitas noites não trarão nenhum. Um anúncio curto à noite libera as duas "
              "sessões de sonhos até as 10h; nenhum anúncio toca de madrugada. "
              "Já tem o Onira? [Abrir Sonhos no app](" + APP_LINK + ").",
    "faq": [
        ("O diário de sonhos é privado?",
         "Sim. Ele nunca é enviado ao Onira e ninguém o lê. Como o resto dos dados do app, o Android "
         "pode fazer backup dele na sua conta Google; você pode desativar isso nas Configurações."),
        ("Treinar o sonho lúcido é seguro?",
         "Para a maioria das pessoas, sim, mas acordar de propósito custa um pouco de sono, e as "
         "pesquisas associam o treino deliberado a mais dissociação em algumas pessoas. Evite a "
         "prática noturna se você já teve psicose, pesadelos depois de um trauma, insônia ou paralisia "
         "do sono que assusta. Mais em "
         "[sonho lúcido é perigoso?](/pt/guias/sonho-lucido-e-perigoso/)."),
        ("Preciso acordar de madrugada?",
         "Não. A sessão da hora de dormir e o diário funcionam sozinhos. A sessão noturna é para quem "
         "quer experimentar o sonho lúcido e funciona melhor depois de um despertar noturno."),
        ("Onde posso ler mais antes de começar?",
         "Nosso [guia dos sonhos](/pt/guias/lembrar-sonhos-e-sonho-lucido/) explica como lembrar dos "
         "sonhos, as técnicas de sonho lúcido e os estudos por trás delas."),
    ],
}

_DE = {
    "slug": "traeume",
    "prewritten": True,
    "nav": "Träume",
    "card": "Sich an Träume erinnern, Klarträumen üben, ein privates Traumtagebuch führen.",
    "title": "Hypnose für Traumerinnerung und Klarträume | Onira",
    "desc": "Eine Sitzung vor dem Schlafen für die Traumerinnerung, eine kurze Nachtsitzung zum "
            "Klarträumen und ein privates Traumtagebuch. Kostenlos für Android.",
    "h1": "Erinnere dich an deine Träume und lerne, sie zu erkennen",
    "lede": "Drei Momente der Nacht an einem Ort: eine Sitzung zum Einschlafen, eine kurze Übung, wenn "
            "du nachts aufwachst, und ein Tagebuch für den Morgen.",
    "why_title": "Warum sich die Traumerinnerung trainieren lässt",
    "why": [
        "Wir träumen mehrmals pro Nacht und vergessen fast alles in den Minuten nach dem Aufwachen. "
        "Was Träume zurückbringt, ist vor allem Aufmerksamkeit: beim Zubettgehen beschließen, dass du "
        "dich erinnern willst, und morgens aufschreiben, was noch da ist, bevor du dich bewegst. Ein "
        "Traumtagebuch hat die Erinnerung bei Menschen verbessert, die sich selten an Träume erinnerten.",
        "Klarträumen, also im Traum zu merken, dass man träumt, lässt sich ebenfalls lernen. Die am "
        "besten belegte Technik ist einfach: Nach dem nächtlichen Aufwachen gehst du den Traum, aus "
        "dem du kommst, noch einmal durch und sagst dir beim Wiedereinschlafen, dass du beim nächsten "
        "Mal merken wirst, dass du träumst. Die Nachtsitzung von Onira führt dich langsam dorthin, "
        "damit du wieder einschläfst, statt wach zu liegen und zu üben.",
    ],
    "works_on": [
        "Heute Abend: „Die Nacht vorbereiten“ fragt, wie du aufwachen wirst (von selbst, mit "
        "dem Wecker des Handys oder gar nicht), und spielt dann die Sitzung zum Erinnern an Träume, "
        "etwa 20 Minuten.",
        "In der Nacht: eine 10-minütige Klartraum-Sitzung nach dem Aufwachen, höchstens drei Nächte "
        "pro Woche, damit die Übung dir keinen Schlaf raubt.",
        "Beim Aufwachen: ein Traumtagebuch, auf Wunsch mit einer Erinnerung am Morgen. Auch "
        "„nichts erinnert“ zählt.",
        "Und „Wieder einschlafen“, eine ruhige Sitzung für Nächte, in denen du ungewollt aufwachst.",
    ],
    "expect": "Fang mit der Sitzung zum Zubettgehen und dem Tagebuch an: Sie sind für alle gedacht, und "
              "die meisten erinnern sich nach ein bis zwei Wochen an mehr Träume. Klarträume brauchen "
              "länger, und viele Nächte bringen keinen. Eine kurze Werbung am Abend schaltet die "
              "beiden Traum-Sitzungen bis 10 Uhr frei; nachts läuft nie Werbung. "
              "Du hast Onira schon? [Träume in der App öffnen](" + APP_LINK + ").",
    "faq": [
        ("Ist das Traumtagebuch privat?",
         "Ja. Es wird nie an Onira gesendet und niemand liest es. Wie die übrigen Daten der App kann "
         "Android es in deinem Google-Konto sichern; das kannst du in den Einstellungen abschalten."),
        ("Ist Klartraum-Training sicher?",
         "Für die meisten ja, aber absichtliches Aufwachen kostet etwas Schlaf, und die Forschung "
         "bringt gezieltes Training bei manchen Menschen mit mehr Dissoziation in Verbindung. Lass "
         "die Nachtübung weg, wenn du eine Psychose hattest, Albträume nach einem Trauma, "
         "Schlaflosigkeit oder eine Schlafparalyse, die dir Angst macht. Mehr dazu: "
         "[Ist Klarträumen gefährlich?](/de/ratgeber/ist-klartraeumen-gefaehrlich/)."),
        ("Muss ich nachts aufwachen?",
         "Nein. Die Sitzung zum Zubettgehen und das Tagebuch funktionieren für sich. Die Nachtsitzung "
         "ist für alle, die Klarträumen ausprobieren wollen, und wirkt am besten nach einem "
         "nächtlichen Aufwachen."),
        ("Wo kann ich vorher mehr lesen?",
         "Unser [Traum-Ratgeber](/de/ratgeber/traeume-erinnern-und-klartraeumen/) erklärt die "
         "Traumerinnerung, Klartraum-Techniken und die Studien dahinter."),
    ],
}

# A question added to each Sleep page, pointing at the Dreams page.
_SLEEP_FAQ = {
    "en": ("Can Onira help me remember my dreams?",
           "Yes. [Dreams](/hypnosis/dreams/) adds a bedtime session to remember your dreams, a short "
           "night session to practise lucid dreaming, and a private dream journal."),
    "fr": ("Onira peut-il m'aider à me souvenir de mes rêves ?",
           "Oui. [Rêves](/fr/hypnose/reves/) propose une séance au coucher pour se souvenir de ses "
           "rêves, une courte séance de nuit pour s'entraîner au rêve lucide et un journal de rêves privé."),
    "es": ("¿Puede Onira ayudarme a recordar mis sueños?",
           "Sí. [Sueños](/es/hipnosis/suenos/) añade una sesión al acostarte para recordar tus sueños, "
           "una breve sesión nocturna para practicar el sueño lúcido y un diario de sueños privado."),
    "pt": ("O Onira pode me ajudar a lembrar dos meus sonhos?",
           "Sim. [Sonhos](/pt/hipnose/sonhos/) traz uma sessão na hora de dormir para lembrar dos "
           "sonhos, uma sessão noturna curta para praticar o sonho lúcido e um diário de sonhos privado."),
    "de": ("Kann Onira mir helfen, mich an meine Träume zu erinnern?",
           "Ja. [Träume](/de/hypnose/traeume/) bietet eine Sitzung zum Zubettgehen, um sich an Träume "
           "zu erinnern, eine kurze Nachtsitzung zum Üben des Klarträumens und ein privates Traumtagebuch."),
}

_NEWS = {
    "en": ("New in Onira 0.19", [
        "Dreams: a bedtime session to remember your dreams, a short night session to practise lucid "
        "dreaming, and a private dream journal.",
        "“Fall back asleep” for waking up in the night, and a clearer narration voice.",
    ]),
    "fr": ("Nouveautés d'Onira 0.19", [
        "Rêves : une séance au coucher pour se souvenir de ses rêves, une courte séance de nuit pour "
        "s'entraîner au rêve lucide et un journal de rêves privé.",
        "« Se rendormir » pour les réveils nocturnes, et une voix plus nette.",
    ]),
    "es": ("Novedades de Onira 0.19", [
        "Sueños: una sesión al acostarte para recordar tus sueños, una breve sesión nocturna para "
        "practicar el sueño lúcido y un diario de sueños privado.",
        "«Volver a dormir» para los despertares nocturnos, y una voz más nítida.",
    ]),
    "pt": ("Novidades do Onira 0.19", [
        "Sonhos: uma sessão na hora de dormir para lembrar dos sonhos, uma sessão noturna curta para "
        "praticar o sonho lúcido e um diário de sonhos privado.",
        "“Voltar a dormir” para quando você acorda de madrugada, e uma voz mais nítida.",
    ]),
    "de": ("Neu in Onira 0.19", [
        "Träume: eine Sitzung zum Zubettgehen, um sich an Träume zu erinnern, eine kurze Nachtsitzung "
        "zum Üben des Klarträumens und ein privates Traumtagebuch.",
        "„Wieder einschlafen“ für nächtliches Aufwachen, und eine klarere Stimme.",
    ]),
}


def register(langs, themes):
    """Add the Dreams theme to every language (right after Sleep in the global order), a Dreams
    question to each Sleep page, and the 0.19 home news."""
    pages = {"en": _EN, "fr": _FR, "es": _ES, "pt": _PT, "de": _DE}
    for lang in langs:
        code = lang["code"]
        lang["themes"]["dreams"] = pages[code]
        lang["themes"]["sleep"]["faq"] = list(lang["themes"]["sleep"]["faq"]) + [_SLEEP_FAQ[code]]
        lang["home"]["news_title"], lang["home"]["news"] = _NEWS[code][0], list(_NEWS[code][1])
    if "dreams" not in themes:
        themes.insert(themes.index("sleep") + 1, "dreams")
