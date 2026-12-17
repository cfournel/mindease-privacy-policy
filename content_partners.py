"""Copy of the partnership page ("séance signature", app issue #74), one entry per language.

A practitioner or creator designs the frame of a session (intention, images, words to use and to avoid); the app
writes a different session for each listener inside that frame, credited to them. The feature is not in the app yet:
the page says so ("coming in a next version") and recruits the first partners. Keep it true to the app repo's
`marketing/partners/` notes and to issue #74; no payment either way, no medical claim, the on-device line only with
its condition.

`[words](/path/)` links and **bold** work as in content.py. `steps` is an ordered list, every other section is
paragraphs (`p`) or a bullet list (`ul`).
"""

CONTACT = "support@onirahypno.com"

PARTNERS = {
    "en": {
        "slug": "partners",
        "foot": "Partners",
        "title": "Signature sessions: partner with Onira",
        "desc": "Practitioners and sleep creators: design a guided session in your own words, credited to you "
                "and free for your audience.",
        "h1": "Design a signature session with Onira",
        "lede": "For practitioners and creators who guide people towards rest, calm or sleep: sophrologists, "
                "hypnotherapists, psychologists, yoga nidra and meditation teachers, sleep and relaxation creators.",
        "sections": [
            ("p", "What a signature session is", [
                "Onira writes each session around one sentence the listener types about what they are going through, "
                "then reads it aloud. A **signature session** keeps that personal side, inside a frame that you set: "
                "your theme, your intention, your images, the words you use with your clients and the ones you "
                "avoid. Every listener gets a different session, and every one of them sounds like you.",
            ]),
            ("steps", "How it works", [
                "You choose a theme you know well: evening stress, waking up at night, exam nerves, emotions that "
                "overflow, deep rest.",
                "In a short call or by email, you describe the frame: what the session is for, the images and "
                "words to use, what must never be said.",
                "We turn it into the instructions the app writes from, and send you sample sessions. You correct "
                "them until they sound right to you.",
                "The session goes live in the app with your name on it, and you get a link of your own that opens it.",
            ]),
            ("ul", "What you get", [
                "Credit in the app and on this site: “designed with” your name and profession, with a link "
                "to your practice or channel.",
                "A personal link to share with clients between appointments, or under your videos.",
                "Codes that remove the ads from the app, for you and for your audience.",
                "Control: you can change your session or withdraw it at any time, without waiting for an app update.",
            ]),
            ("p", "What we do not ask", [
                "No money changes hands, in either direction, and you are under no obligation to talk about it. If "
                "you do, simply say that it is an unpaid partnership with Onira.",
            ]),
            ("p", "Safety and limits", [
                "Onira is a relaxation and self-hypnosis tool, not a treatment, and makes no medical promise. Before "
                "anything is written, the app screens what the listener typed for signs of distress and shows help "
                "instead. A signature session goes through the same checks. What the listener types stays on the "
                "phone [if the phone can run the model](/guides/which-phones-can-run-onira-offline/); otherwise Onira "
                "Cloud writes the session, only after the listener agrees.",
            ]),
            ("p", "Where it stands", [
                "Signature sessions come with a next version of Onira. We are looking for the first practitioners "
                "and creators to design them with us now, in English, French, Spanish, Portuguese or German.",
            ]),
        ],
        "faq": [
            ("Do I need to know anything about AI?",
             "No. You describe your session as you would to a colleague; we handle the rest and show you the result "
             "before anything is published."),
            ("Can my session exist in one language only?",
             "Yes. It is offered in the languages you choose among the five the app speaks."),
            ("Who owns the words?",
             "The frame you write stays yours. You can ask us to change or remove it at any time."),
        ],
        "contact": "Write to us with your website or channel and the theme you have in mind.",
        "contact_cta": "Propose a signature session",
        "subject": "Signature session",
    },
    "fr": {
        "slug": "partenaires",
        "foot": "Partenaires",
        "title": "Séances signature : devenir partenaire d'Onira",
        "desc": "Sophrologues, hypnothérapeutes, créateurs : concevez une séance guidée à vos mots, signée de "
                "votre nom et gratuite pour votre public.",
        "h1": "Concevez une séance signature avec Onira",
        "lede": "Pour les praticiens et créateurs qui accompagnent vers la détente, le calme ou le sommeil : "
                "sophrologues, hypnothérapeutes, psychologues, professeurs de yoga nidra et de méditation, créateurs "
                "de contenus sommeil et relaxation.",
        "sections": [
            ("p", "Ce qu'est une séance signature", [
                "Onira écrit chaque séance autour d'une phrase que l'auditeur tape sur ce qu'il vit, puis la lit à "
                "voix haute. Une **séance signature** garde ce côté personnel, dans un cadre que vous fixez : votre "
                "thème, votre intention, vos images, les mots que vous employez avec vos clients et ceux que vous "
                "évitez. Chaque auditeur reçoit une séance différente, et chacune vous ressemble.",
            ]),
            ("steps", "Comment ça se passe", [
                "Vous choisissez un thème que vous connaissez bien : le stress du soir, les réveils nocturnes, le "
                "trac des examens, les émotions qui débordent, le repos profond.",
                "Lors d'un court appel ou par e-mail, vous décrivez le cadre : à quoi sert la séance, les images et "
                "les mots à employer, ce qui ne doit jamais être dit.",
                "Nous en tirons les consignes à partir desquelles l'appli écrit, et vous envoyons des séances "
                "d'exemple. Vous les corrigez jusqu'à ce qu'elles vous conviennent.",
                "La séance est mise en ligne dans l'appli avec votre nom, et vous recevez un lien personnel qui "
                "l'ouvre directement.",
            ]),
            ("ul", "Ce que vous y gagnez", [
                "Un crédit dans l'appli et sur ce site : « conçue avec » votre nom et votre métier, avec un lien vers "
                "votre cabinet ou votre chaîne.",
                "Un lien personnel à offrir à vos clients entre deux rendez-vous, ou à mettre sous vos vidéos.",
                "Des codes qui retirent la publicité de l'appli, pour vous et pour votre public.",
                "La maîtrise : vous pouvez modifier ou retirer votre séance à tout moment, sans attendre une mise à "
                "jour de l'appli.",
            ]),
            ("p", "Ce que nous ne demandons pas", [
                "Aucun argent ne circule, dans un sens ni dans l'autre, et vous n'avez aucune obligation d'en "
                "parler. Si vous le faites, précisez simplement qu'il s'agit d'un partenariat non rémunéré avec Onira.",
            ]),
            ("p", "Sécurité et limites", [
                "Onira est un outil de relaxation et d'auto-hypnose, pas un soin, et ne fait aucune promesse médicale. "
                "Avant d'écrire quoi que ce soit, l'appli vérifie que la phrase de l'auditeur ne montre pas de signe "
                "de détresse, et affiche de l'aide à la place si c'est le cas. Une séance signature passe par les "
                "mêmes contrôles. Ce que tape l'auditeur reste sur le téléphone [si le téléphone le permet]"
                "(/fr/guides/telephones-compatibles-hors-ligne/) ; sinon, Onira Cloud écrit la séance, "
                "seulement avec son accord.",
            ]),
            ("p", "Où en est le projet", [
                "Les séances signature arrivent avec une prochaine version d'Onira. Nous cherchons dès maintenant les "
                "premiers praticiens et créateurs pour les concevoir avec nous, en français, anglais, espagnol, "
                "portugais ou allemand.",
            ]),
        ],
        "faq": [
            ("Faut-il s'y connaître en intelligence artificielle ?",
             "Non. Vous décrivez votre séance comme à un collègue ; nous nous occupons du reste et vous montrons le "
             "résultat avant toute mise en ligne."),
            ("Ma séance peut-elle n'exister qu'en français ?",
             "Oui. Elle est proposée dans les langues que vous choisissez parmi les cinq de l'appli."),
            ("À qui appartiennent les mots ?",
             "Le cadre que vous écrivez reste le vôtre. Vous pouvez nous demander de le modifier ou de le retirer à "
             "tout moment."),
        ],
        "contact": "Écrivez-nous en indiquant votre site ou votre chaîne et le thème auquel vous pensez.",
        "contact_cta": "Proposer une séance signature",
        "subject": "Séance signature",
    },
    "es": {
        "slug": "colaboraciones",
        "foot": "Colaboraciones",
        "title": "Sesiones firma: colabora con Onira",
        "desc": "Profesionales y creadores: diseña una sesión guiada con tus palabras, firmada con tu nombre y "
                "gratuita para tu público.",
        "h1": "Diseña una sesión firma con Onira",
        "lede": "Para profesionales y creadores que acompañan hacia la relajación, la calma o el sueño: sofrólogos, "
                "hipnoterapeutas, psicólogos, profesores de yoga nidra y meditación, creadores de contenido sobre "
                "sueño y relajación.",
        "sections": [
            ("p", "Qué es una sesión firma", [
                "Onira escribe cada sesión a partir de una frase que la persona escribe sobre lo que está viviendo, y "
                "luego la lee en voz alta. Una **sesión firma** conserva ese lado personal, dentro de un marco que "
                "tú defines: tu tema, tu intención, tus imágenes, las palabras que usas con tus pacientes y las que "
                "evitas. Cada persona recibe una sesión distinta, y todas suenan a ti.",
            ]),
            ("steps", "Cómo funciona", [
                "Eliges un tema que conoces bien: el estrés de la noche, los despertares nocturnos, los nervios de "
                "los exámenes, las emociones que desbordan, el descanso profundo.",
                "En una llamada breve o por correo, describes el marco: para qué sirve la sesión, las imágenes y "
                "palabras que usar, lo que nunca debe decirse.",
                "Lo convertimos en las instrucciones con las que escribe la app y te enviamos sesiones de ejemplo. "
                "Las corriges hasta que te convenzan.",
                "La sesión se publica en la app con tu nombre y recibes un enlace propio que la abre directamente.",
            ]),
            ("ul", "Qué ganas", [
                "Crédito en la app y en esta web: “diseñada con” tu nombre y tu profesión, con un enlace a "
                "tu consulta o tu canal.",
                "Un enlace personal para ofrecer a tus pacientes entre sesiones, o para poner bajo tus vídeos.",
                "Códigos que quitan la publicidad de la app, para ti y para tu público.",
                "Control: puedes cambiar o retirar tu sesión cuando quieras, sin esperar a una actualización de la app.",
            ]),
            ("p", "Lo que no pedimos", [
                "No hay dinero de por medio, en ningún sentido, y no tienes ninguna obligación de hablar de ello. Si "
                "lo haces, basta con indicar que es una colaboración no remunerada con Onira.",
            ]),
            ("p", "Seguridad y límites", [
                "Onira es una herramienta de relajación y autohipnosis, no un tratamiento, y no hace ninguna promesa "
                "médica. Antes de escribir nada, la app revisa si lo que escribió la persona muestra señales de "
                "angustia y, en ese caso, muestra ayuda en su lugar. Una sesión firma pasa por los mismos controles. "
                "Lo que escribe la persona se queda en el teléfono [si el teléfono puede ejecutar el modelo]"
                "(/es/guias/telefonos-compatibles-sin-conexion/); si no, Onira Cloud escribe la sesión, solo "
                "con su consentimiento.",
            ]),
            ("p", "En qué punto está", [
                "Las sesiones firma llegan con una próxima versión de Onira. Buscamos ya a los primeros profesionales "
                "y creadores para diseñarlas con nosotros, en español, inglés, francés, portugués o alemán.",
            ]),
        ],
        "faq": [
            ("¿Necesito saber de inteligencia artificial?",
             "No. Describes tu sesión como se la explicarías a un colega; nosotros nos ocupamos del resto y te "
             "mostramos el resultado antes de publicar nada."),
            ("¿Puede mi sesión existir solo en español?",
             "Sí. Se ofrece en los idiomas que elijas entre los cinco de la app."),
            ("¿De quién son las palabras?",
             "El marco que escribes sigue siendo tuyo. Puedes pedirnos que lo cambiemos o lo retiremos en cualquier "
             "momento."),
        ],
        "contact": "Escríbenos con tu web o tu canal y el tema que tienes en mente.",
        "contact_cta": "Proponer una sesión firma",
        "subject": "Sesión firma",
    },
    "pt": {
        "slug": "parcerias",
        "foot": "Parcerias",
        "title": "Sessões assinadas: seja parceiro da Onira",
        "desc": "Profissionais e criadores: crie uma sessão guiada com as suas palavras, assinada com o seu nome "
                "e gratuita para o seu público.",
        "h1": "Crie uma sessão assinada com a Onira",
        "lede": "Para profissionais e criadores que conduzem as pessoas ao relaxamento, à calma ou ao sono: "
                "hipnoterapeutas, psicólogos, terapeutas, professores de yoga nidra e meditação, criadores de "
                "conteúdo sobre sono e relaxamento.",
        "sections": [
            ("p", "O que é uma sessão assinada", [
                "A Onira escreve cada sessão a partir de uma frase que a pessoa digita sobre o que está vivendo, e "
                "depois a lê em voz alta. Uma **sessão assinada** mantém esse lado pessoal, dentro de um quadro que "
                "você define: o seu tema, a sua intenção, as suas imagens, as palavras que você usa com os seus "
                "clientes e as que evita. Cada pessoa recebe uma sessão diferente, e todas soam como você.",
            ]),
            ("steps", "Como funciona", [
                "Você escolhe um tema que conhece bem: o estresse da noite, os despertares noturnos, o nervosismo "
                "antes das provas, as emoções que transbordam, o descanso profundo.",
                "Numa ligação curta ou por e-mail, você descreve o quadro: para que serve a sessão, as imagens e "
                "palavras a usar, o que nunca deve ser dito.",
                "Transformamos isso nas instruções a partir das quais o app escreve e enviamos sessões de exemplo. "
                "Você as corrige até ficarem do seu jeito.",
                "A sessão é publicada no app com o seu nome, e você recebe um link próprio que a abre diretamente.",
            ]),
            ("ul", "O que você ganha", [
                "Crédito no app e neste site: “criada com” o seu nome e a sua profissão, com um link para "
                "o seu consultório ou canal.",
                "Um link pessoal para oferecer aos seus clientes entre os atendimentos, ou para colocar nos seus vídeos.",
                "Códigos que removem os anúncios do app, para você e para o seu público.",
                "Controle: você pode alterar ou retirar a sua sessão quando quiser, sem esperar uma atualização do app.",
            ]),
            ("p", "O que não pedimos", [
                "Não há dinheiro envolvido, em nenhum sentido, e você não tem nenhuma obrigação de falar sobre isso. "
                "Se falar, basta dizer que é uma parceria não remunerada com a Onira.",
            ]),
            ("p", "Segurança e limites", [
                "A Onira é uma ferramenta de relaxamento e auto-hipnose, não um tratamento, e não faz nenhuma "
                "promessa médica. Antes de escrever qualquer coisa, o app verifica se o que a pessoa digitou mostra "
                "sinais de sofrimento e, nesse caso, mostra ajuda no lugar. Uma sessão assinada passa pelas mesmas "
                "verificações. O que a pessoa digita fica no celular [se o celular conseguir rodar o modelo](/pt/guias/celulares-compativeis-offline/); caso "
                "contrário, a Onira Cloud escreve a sessão, só com a autorização dela.",
            ]),
            ("p", "Em que ponto estamos", [
                "As sessões assinadas chegam com uma próxima versão da Onira. Já procuramos os primeiros "
                "profissionais e criadores para criá-las conosco, em português, inglês, francês, espanhol ou alemão.",
            ]),
        ],
        "faq": [
            ("Preciso entender de inteligência artificial?",
             "Não. Você descreve a sua sessão como explicaria a um colega; cuidamos do resto e mostramos o "
             "resultado antes de publicar qualquer coisa."),
            ("A minha sessão pode existir só em português?",
             "Sim. Ela é oferecida nos idiomas que você escolher entre os cinco do app."),
            ("De quem são as palavras?",
             "O quadro que você escreve continua sendo seu. Você pode pedir que o alteremos ou retiremos a qualquer "
             "momento."),
        ],
        "contact": "Escreva para nós com o seu site ou canal e o tema que você tem em mente.",
        "contact_cta": "Propor uma sessão assinada",
        "subject": "Sessão assinada",
    },
    "de": {
        "slug": "partner",
        "foot": "Partner",
        "title": "Signatur-Sitzungen: Partner von Onira werden",
        "desc": "Fachleute und Creator: Gestalten Sie eine geführte Sitzung in Ihren Worten, mit Ihrem Namen, "
                "kostenlos für Ihr Publikum.",
        "h1": "Gestalten Sie eine Signatur-Sitzung mit Onira",
        "lede": "Für Fachleute und Creator, die Menschen zu Entspannung, Ruhe oder Schlaf begleiten: "
                "Hypnosetherapeuten, Psychologen, Heilpraktiker für Psychotherapie, Yoga-Nidra- und "
                "Meditationslehrer, Creator rund um Schlaf und Entspannung.",
        "sections": [
            ("p", "Was eine Signatur-Sitzung ist", [
                "Onira schreibt jede Sitzung um einen Satz herum, den die Person über ihre Lage eintippt, und liest "
                "sie dann vor. Eine **Signatur-Sitzung** behält diese persönliche Seite, innerhalb eines Rahmens, den "
                "Sie festlegen: Ihr Thema, Ihre Absicht, Ihre Bilder, die Worte, die Sie mit Ihren Klienten "
                "verwenden, und die, die Sie meiden. Jede Person bekommt eine andere Sitzung, und jede klingt nach "
                "Ihnen.",
            ]),
            ("steps", "So läuft es ab", [
                "Sie wählen ein Thema, das Sie gut kennen: Stress am Abend, nächtliches Aufwachen, Prüfungsangst, "
                "überbordende Gefühle, tiefe Erholung.",
                "In einem kurzen Gespräch oder per E-Mail beschreiben Sie den Rahmen: wozu die Sitzung dient, "
                "welche Bilder und Worte vorkommen, was nie gesagt werden darf.",
                "Wir machen daraus die Anweisungen, nach denen die App schreibt, und schicken Ihnen Beispielsitzungen. "
                "Sie korrigieren sie, bis sie für Sie stimmen.",
                "Die Sitzung erscheint in der App mit Ihrem Namen, und Sie erhalten einen eigenen Link, der sie "
                "direkt öffnet.",
            ]),
            ("ul", "Was Sie davon haben", [
                "Nennung in der App und auf dieser Website: „gestaltet mit“ Ihrem Namen und Beruf, mit "
                "einem Link zu Ihrer Praxis oder Ihrem Kanal.",
                "Einen persönlichen Link für Ihre Klienten zwischen zwei Terminen oder unter Ihren Videos.",
                "Codes, die die Werbung aus der App entfernen, für Sie und Ihr Publikum.",
                "Kontrolle: Sie können Ihre Sitzung jederzeit ändern oder zurückziehen, ohne auf ein App-Update zu "
                "warten.",
            ]),
            ("p", "Was wir nicht verlangen", [
                "Es fließt kein Geld, in keine Richtung, und Sie sind zu nichts verpflichtet, auch nicht dazu, "
                "darüber zu sprechen. Wenn Sie es tun, sagen Sie einfach, dass es eine unbezahlte Partnerschaft mit "
                "Onira ist.",
            ]),
            ("p", "Sicherheit und Grenzen", [
                "Onira ist ein Werkzeug für Entspannung und Selbsthypnose, keine Behandlung, und macht keine "
                "medizinischen Versprechen. Bevor etwas geschrieben wird, prüft die App, ob die Eingabe der Person "
                "Anzeichen einer Krise zeigt, und zeigt in diesem Fall stattdessen Hilfe an. Eine Signatur-Sitzung "
                "durchläuft dieselben Prüfungen. Was die Person eintippt, bleibt auf dem Handy, [wenn das Handy das "
                "Modell ausführen kann](/de/ratgeber/kompatible-handys-offline/); sonst schreibt Onira Cloud die Sitzung, nur mit ihrer Zustimmung.",
            ]),
            ("p", "Wo wir stehen", [
                "Signatur-Sitzungen kommen mit einer nächsten Version von Onira. Wir suchen schon jetzt die ersten "
                "Fachleute und Creator, die sie mit uns gestalten, auf Deutsch, Englisch, Französisch, Spanisch oder "
                "Portugiesisch.",
            ]),
        ],
        "faq": [
            ("Muss ich mich mit künstlicher Intelligenz auskennen?",
             "Nein. Sie beschreiben Ihre Sitzung, wie Sie es einer Kollegin erklären würden; um den Rest kümmern "
             "wir uns und zeigen Ihnen das Ergebnis, bevor etwas veröffentlicht wird."),
            ("Kann meine Sitzung nur auf Deutsch erscheinen?",
             "Ja. Sie wird in den Sprachen angeboten, die Sie unter den fünf der App auswählen."),
            ("Wem gehören die Worte?",
             "Der Rahmen, den Sie schreiben, bleibt Ihrer. Sie können uns jederzeit bitten, ihn zu ändern oder "
             "zurückzuziehen."),
        ],
        "contact": "Schreiben Sie uns mit Ihrer Website oder Ihrem Kanal und dem Thema, an das Sie denken.",
        "contact_cta": "Signatur-Sitzung vorschlagen",
        "subject": "Signatur-Sitzung",
    },
}
