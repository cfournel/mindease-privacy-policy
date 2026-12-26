# -*- coding: utf-8 -*-
"""Dreams guides (#68) in Spanish, Portuguese (Brazil) and German, translated from the English and French pages in
content.py. Kept apart from content_ptde.py, which make_ptde.py regenerates. content.py calls register() once its own
dream guides are defined.

The hub and the three beginner pages are here; the eight in-depth pages are in content_dreams_adv_<lang>.py, added at
the end of each language's function. Wording rules as in content.py: lucid dreams are only trained, never promised,
and hypnosis is never said to make them more likely than the same technique without it."""

import content_dreams_adv_de as _adv_de
import content_dreams_adv_es as _adv_es
import content_dreams_adv_pt as _adv_pt

LUCID_CHILDREN = ["mild", "wbtb", "ssild", "reality_checks", "hypnosis_lucid", "tlr"]


def register(ES, PT, DE, sources):
    _es(ES, sources)
    _pt(PT, sources)
    _de(DE, sources)


# --------------------------------------------------------------------- es ----

def _es(ES, sources):
    ES["ui"]["level_labels"] = {"beginner": "Principiante", "advanced": "A fondo"}
    ES["ui"]["paths_title"] = "¿Por dónde quieres empezar?"
    ES["ui"]["go_further_title"] = "Para ir más lejos"
    ES["ui"]["sources_title"] = "Fuentes"
    ES["ui"]["safety_box"] = {
        "title": "Antes de entrenar los sueños lúcidos",
        "lines": [
            "Entrenar suele implicar despertarse de noche, y eso resta horas de sueño: dos o tres noches por semana "
            "como máximo, nunca si trabajas de noche ni antes de un día en que debas conducir temprano o estar "
            "plenamente alerta.",
            "No empieces, o déjalo, si has tenido psicosis o episodios en los que te costaba distinguir lo que era "
            "real, si tienes pesadillas tras un hecho traumático, si estás pasando por un insomnio o si la parálisis "
            "del sueño te asusta.",
            "Para y habla con un profesional si empieza a costarte distinguir los sueños de la vida despierta, si "
            "duermes peor o si la práctica te genera ansiedad.",
        ],
        "guide": "lucid_safe",
        "link": "¿Son peligrosos los sueños lúcidos? La respuesta completa",
    }
    cta = {"title": 'Sueños, ya en Onira',
           "body": 'Onira ya tiene una sesión al acostarte para recordar tus sueños, una breve sesión nocturna para practicar el sueño lúcido y un diario de sueños privado. [Abrir Sueños en Onira](/app/session/dream_recall/).'}

    ES["guides"]["dreams_hub"] = {
        "slug": "recordar-suenos-y-suenos-lucidos",
        "nav": "Sueños: por dónde empezar",
        "card": "Recordar tus sueños y los sueños lúcidos, desde la primera mañana hasta lo que dice la "
                "investigación.",
        "title": "Recordar tus sueños y sueños lúcidos | Onira",
        "desc": "Por dónde empezar para recordar tus sueños y entrenar los sueños lúcidos: qué funciona, qué "
                "dice la investigación y cuándo tener cuidado. Con fuentes.",
        "h1": "Recordar tus sueños y sueños lúcidos: por dónde empezar",
        "lede": "Tres preguntas traen aquí a casi todo el mundo: cómo recordar los sueños, si el sueño lúcido "
                "se puede aprender y si es seguro. Esta página te lleva a la respuesta de cada una y te dice lo "
                "que respalda la investigación.",
        "answer": "Todo el mundo sueña; lo que cambia es cuánto sobrevive al despertar, y recordarlo solo pide un "
                  "poco de atención cada mañana. El sueño lúcido, saber que estás soñando mientras el sueño "
                  "continúa, es una habilidad que algunas personas aprenden practicando durante semanas. Nunca es "
                  "una garantía: ninguna técnica funciona de forma fiable para todo el mundo {S5}. Empieza por "
                  "recordar tus sueños; todo lo demás se apoya en eso.",
        "level": "beginner",
        "children": ["remember_dreams", "what_is_lucid", "lucid_safe"],
        "safety_box": True,
        "sources": sources("S5", "S6", "S7", "S11", "S14"),
        "cta": cta,
        "sections": [
            ("Qué es un sueño lúcido",
             ["Un sueño lúcido es un sueño en el que sabes que estás soñando mientras ocurre. A veces, no "
              "siempre, eso viene con cierto margen para decidir lo que pasa después. No es soñar despierto, "
              "que es dejar vagar la mente durante la vigilia: estás dormido, y soñando.",
              "No es algo raro. Alrededor de la mitad de los adultos recuerda al menos un sueño lúcido en su "
              "vida, y alrededor de una cuarta parte tiene uno al mes o más {S14}."],
             []),
            ("Por qué empezar por recordar",
             ["Recordar los sueños es la parte sencilla y de bajo riesgo, y va primero por una razón práctica: "
              "en el estudio más grande hasta la fecha, recordar bien los sueños fue uno de los factores que "
              "predecían el éxito con las técnicas de sueño lúcido {S7}. Un sueño que no recuerdas es un sueño "
              "que no puedes reconocer, ni en el momento ni después.",
              "Recordar los sueños también puede bastar por sí solo. Mucha gente solo quiere saber de qué están "
              "hechas sus noches, y para eso alcanzan unos minutos cada mañana."],
             []),
            ("Qué técnicas tienen más evidencia",
             ["Las revisiones de la investigación coinciden en dos puntos. La mayoría de los estudios son "
              "pequeños y cortos, y ninguna técnica produce sueños lúcidos de forma fiable en todo el mundo "
              "{S5}. Entre las técnicas evaluadas en la última década, la MILD (repetir la intención de darte "
              "cuenta de que sueñas, normalmente durante un breve despertar nocturno) fue la que mejor salió "
              "{S6}.",
              "Las pruebas de realidad durante el día, el consejo más repetido en internet, estuvieron entre las "
              "más débiles por sí solas {S7}. La página sobre [qué es un sueño lúcido](/es/guias/que-es-un-sueno-lucido/) "
              "repasa cada técnica y lo que puedes esperar de ella."],
             []),
            ("Dónde encaja la hipnosis",
             ["La hipnosis es una forma cómoda de hacer tres cosas que piden estas técnicas: relajarte al "
              "acostarte, fijar la intención con claridad y ensayarla en la imaginación. Aquí no le atribuimos "
              "nada más. En la única prueba de laboratorio rigurosa, añadir hipnosis no produjo más sueños "
              "lúcidos que la misma sugestión sin ella {S11}. Si te interesa el método en sí, mira "
              "[cómo aprender autohipnosis](/es/guias/aprender-autohipnosis/)."],
             []),
        ],
        "faq": [
            ("¿Todo el mundo sueña?",
             "Sí. Lo que cambia de una persona a otra es cuánto del sueño sobrevive al despertar, y eso depende "
             "sobre todo de la atención y de los primeros segundos después de despertar. Quien dice que nunca "
             "sueña suele perder sus sueños en esos segundos."),
            ("¿Cualquiera puede aprender a tener sueños lúcidos?",
             "Mucha gente puede aumentar sus probabilidades con práctica, sobre todo cuando ya recuerda bien sus "
             "sueños {S7}. Ninguna técnica funciona de forma fiable para todo el mundo {S5}, así que tómalo como "
             "una habilidad que se practica, no como un resultado que esperar una noche concreta."),
            ("¿Un sueño lúcido es lo mismo que soñar despierto?",
             "No. Soñar despierto es dejar vagar la mente mientras estás despierto. Un sueño lúcido ocurre "
             "mientras duermes: estás soñando, y lo sabes."),
            ("¿La hipnosis puede darme sueños lúcidos?",
             "Puede ayudarte a relajarte, fijar la intención y ensayarla, que es lo que pide la técnica mejor "
             "estudiada. No se ha demostrado que añada nada a la técnica en sí {S11}, y Onira no afirma lo "
             "contrario."),
            ("¿Es seguro?",
             "Recordar los sueños no tiene inconvenientes conocidos. Entrenar los sueños lúcidos resta algo de "
             "sueño y no es para todo el mundo: lee "
             "[¿son peligrosos los sueños lúcidos?](/es/guias/son-peligrosos-los-suenos-lucidos/) antes de "
             "practicar de noche."),
        ],
    }

    ES["guides"]["remember_dreams"] = {
        "slug": "como-recordar-tus-suenos",
        "nav": "Recordar tus sueños",
        "card": "Quiero recordar mis sueños: una rutina matinal en cuatro pasos, y por qué funciona un diario.",
        "title": "Cómo recordar tus sueños: rutina en 4 pasos | Onira",
        "desc": "Cómo recordar tus sueños: fija la intención al acostarte, no te muevas al despertar, repasa el "
                "sueño, anota una palabra. Y por qué funciona un diario.",
        "h1": "Cómo recordar tus sueños",
        "lede": "Todo el mundo sueña. Recordarlo es sobre todo cuestión de atención, y de lo que haces en el "
                "primer minuto después de despertar; por eso suele resultar más fácil con la práctica.",
        "answer": "Antes de dormirte, decide que vas a recordar tus sueños. Al despertar, no te muevas, mantén "
                  "los ojos cerrados y deja que vuelva la última imagen; síguela hacia atrás, escena por escena, "
                  "y luego anota algo antes de moverte o de pensar en el día, aunque sea una sola palabra. Hazlo "
                  "cada mañana, también las mañanas en que no vuelve nada: llevar un diario de sueños aumentó el "
                  "recuerdo en las personas que recordaban pocos o algunos de sus sueños {S1}.",
        "level": "beginner",
        "parent": "dreams_hub",
        "children": ["dream_journal"],
        "sources": sources("S1", "S2", "S3", "S4", "S7"),
        "cta": cta,
        "sections": [
            ("Por qué los sueños se borran tan rápido",
             ["Olvidar un sueño no significa que no lo hayas tenido. Lo que cambia de una persona a otra es "
              "cuánto de él sobrevive al despertar. En los primeros momentos el sueño es frágil, y todo lo que "
              "desvía tu atención (la alarma, levantarte, el primer pensamiento sobre el día) tiende a borrarlo.",
              "Por eso los primeros segundos importan más que cualquier cosa que hagas después, y por eso la "
              "rutina de abajo está construida en torno a ellos."],
             []),
            ("La rutina matinal en cuatro pasos",
             ["Es el consejo habitual en la literatura sobre el recuerdo de los sueños. No se ha probado paso a "
              "paso en un ensayo, pero cada paso se deduce de por qué se borran los sueños."],
             ["Fija la intención al acostarte. Dite, sencillamente, una o dos veces, que recordarás tus sueños "
              "al despertar. En estudios más antiguos, el simple hecho de animar a las personas bastaba para "
              "aumentar el recuerdo {S3}.",
              "Al despertar, no te muevas. Mantén los ojos cerrados y el cuerpo quieto: moverte, abrir los ojos "
              "y buscar el teléfono son los momentos en que los sueños se escapan.",
              "Deja que vuelva la última imagen y síguela hacia atrás. Parte de lo que veías o sentías justo "
              "antes de despertar y pregúntate qué venía antes, y antes de eso.",
              "Escribe antes que nada. Una palabra clave, una frase, una sensación, en papel o en el teléfono, "
              "antes de mirar un solo mensaje. Mientras escribes suelen volver más detalles."]),
            ("Por qué funciona un diario de sueños",
             ["Escribir cada mañana es la forma más fiable de recordar más. En un estudio con 285 personas, "
              "llevar un diario de sueños durante dos semanas aumentó el recuerdo en quienes recordaban pocos o "
              "algunos sueños; en quienes ya recordaban muchos, no añadió más {S1}. El mismo «efecto diario» "
              "volvió a observarse a lo largo de cuatro semanas {S2}.",
              "El efecto tiende a diluirse cuando la motivación baja después de la primera semana {S2}, así que "
              "hazlo sin esfuerzo: una libreta y un bolígrafo junto a la cama, o una nota en el teléfono, unas "
              "pocas líneas, sin la presión de escribir bien."],
             []),
            ("¿Y si no vuelve nada?",
             ["Escribe «ningún sueño» y la fecha de todos modos. Parece inútil, pero mantiene el hábito y la "
              "atención, que es en lo que se basa el efecto del diario. Los fragmentos cuentan: un color, un "
              "lugar, un ambiente, una cara.",
              "Las personas que recuerdan poco al principio son las que suelen ganar más con un diario {S1}, así "
              "que una primera semana en blanco no significa que no vaya a funcionarte."],
             []),
            ("¿Puede ayudar la hipnosis a recordar los sueños?",
             ["Puede ser una forma cómoda de dar el primer paso: relajarte al acostarte y fijar la intención con "
              "claridad. Las sugestiones hipnóticas para recordar los sueños se han usado en la práctica "
              "clínica, también con personas que rara vez los recuerdan {S4}.",
              "Eso es experiencia clínica, no un ensayo controlado: toma la hipnosis como una forma agradable de "
              "fijar la intención, no como un extra demostrado."],
             []),
        ],
        "faq": [
            ("¿Cuánto se tarda en empezar a recordar los sueños?",
             "No hay un plazo fijo. En el estudio del diario, el recuerdo aumentó a lo largo de dos semanas de "
             "notas diarias en las personas que recordaban pocos o algunos sueños {S1}. Si ya recuerdas tus "
             "sueños casi todas las mañanas, puede que un diario no añada más."),
            ("¿Es normal no recordar nunca los sueños?",
             "Es frecuente, y no significa que no sueñes. Normalmente quiere decir que poco del sueño sobrevive a "
             "los primeros momentos tras despertar, que es justo lo que trabajan la rutina matinal y el diario."),
            ("¿Papel o teléfono?",
             "Lo que vayas a usar con menos esfuerzo. El teléfono es práctico; solo escribe el sueño antes de "
             "abrir los mensajes o las noticias, porque todo lo que lleva tu atención al día puede borrar el "
             "sueño."),
            ("¿Recordar los sueños es el primer paso hacia el sueño lúcido?",
             "Sí. Recordar bien los sueños fue uno de los factores que predecían el éxito con las técnicas de "
             "sueño lúcido en el estudio más grande hasta la fecha {S7}. Mira "
             "[qué es un sueño lúcido](/es/guias/que-es-un-sueno-lucido/)."),
            ("¿Recordar los sueños tiene algún inconveniente?",
             "No se conoce ninguno. Es distinto de entrenar los sueños lúcidos, que implica despertarse de noche "
             "y [tiene costes para algunas personas](/es/guias/son-peligrosos-los-suenos-lucidos/)."),
        ],
    }

    ES["guides"]["what_is_lucid"] = {
        "slug": "que-es-un-sueno-lucido",
        "nav": "¿Qué es un sueño lúcido?",
        "card": "Quiero probar el sueño lúcido: qué es, quién lo tiene y qué técnicas tienen evidencia.",
        "title": "¿Qué es un sueño lúcido y se puede aprender? | Onira",
        "desc": "Un sueño lúcido es saber que sueñas mientras sueñas. Cuánta gente los tiene, cómo se viven, qué "
                "técnicas tienen evidencia y qué esperar.",
        "h1": "¿Qué es un sueño lúcido y se puede aprender a tenerlos?",
        "lede": "Una explicación sencilla del sueño lúcido: qué es, cuántas personas los tienen y qué dice la "
                "investigación sobre aprender a tener más.",
        "answer": "Un sueño lúcido es un sueño en el que sabes que estás soñando mientras todavía continúa. "
                  "Alrededor de la mitad de los adultos ha tenido al menos uno, y alrededor de una cuarta parte "
                  "tiene uno al mes o más {S14}. Mucha gente puede aumentar sus probabilidades con práctica; la "
                  "técnica mejor estudiada, la MILD, suele practicarse durante un breve despertar nocturno "
                  "{S6, S7}. Cuenta con semanas, no con noches, y sin garantía: ninguna técnica funciona de forma "
                  "fiable para todo el mundo {S5}.",
        "level": "beginner",
        "parent": "dreams_hub",
        "children": LUCID_CHILDREN,
        "safety_box": True,
        "sources": sources("S14", "S6", "S7", "S5", "S13", "S19", "S9", "S12", "S11"),
        "cta": cta,
        "sections": [
            ("Cómo se vive",
             ["Normalmente algo raro del sueño lo delata: un lugar que no tiene sentido, una persona que no "
              "podría estar ahí, un texto que cambia cuando lo vuelves a leer. Entonces llega la toma de "
              "conciencia: esto es un sueño. A veces, no siempre, eso viene con cierto margen para decidir lo "
              "que pasa después {S14}; a menudo simplemente sigues soñando, consciente de ello.",
              "Quienes practican también cuentan falsos despertares: soñar que te despiertas, te levantas y "
              "empiezas el día, antes de despertar de verdad."],
             []),
            ("Para qué se usa",
             ["La gente usa los sueños lúcidos para disfrutar del sueño, para ensayar un movimiento o una "
              "habilidad, o para explorar una idea {S13}. Hay investigación sobre estos usos, pero todavía es "
              "incipiente: tómalos como lo que la gente hace con los sueños lúcidos, no como beneficios "
              "demostrados.",
              "El sueño lúcido también se estudia como tratamiento de las pesadillas, pero esa evidencia es "
              "escasa e inconsistente {S19}. Las pesadillas recurrentes merecen la atención de un médico o de un "
              "especialista del sueño, no una técnica sacada de una web."],
             []),
            ("Cómo se aprende",
             ["La mayoría de las técnicas combinan dos cosas: un hábito más fuerte de notar que estás soñando y "
              "un momento de la noche en que es probable que sueñes. Las principales, y lo que dice la "
              "investigación de cada una:"],
             ["MILD (inducción mnemónica de sueños lúcidos). Tras despertarte de noche, recuerdas el sueño que "
              "acabas de dejar, repites una intención como «la próxima vez que sueñe, recordaré que estoy "
              "soñando» y te imaginas de vuelta en ese sueño, dándote cuenta de que lo es. Fue la que mejor salió "
              "en una revisión de los estudios de la última década {S6}.",
              "Despertar y volver a la cama (WBTB, «wake back to bed»). Te despiertas tras unas cinco horas de "
              "sueño, te levantas un rato breve y luego vuelves a la cama practicando MILD o SSILD. Las fases de "
              "sueño REM, en las que se sueña, son más largas al final de la noche, y por eso ayuda este momento "
              "{S7}. Resta algo de sueño.",
              "SSILD (sueño lúcido iniciado por los sentidos). Tras un despertar nocturno, llevas la atención por "
              "la vista, el oído y las sensaciones del cuerpo en unos pocos ciclos lentos, y luego te dejas "
              "llevar por el sueño. En el estudio más grande funcionó más o menos igual que la MILD {S7}.",
              "Pruebas de realidad. Comprobar varias veces al día si estás soñando, por ejemplo leyendo un texto "
              "dos veces. Muy populares en internet, y entre las más débiles por sí solas {S7, S9}; pueden ayudar "
              "como parte de una práctica combinada.",
              "Señales sonoras durante el sueño. Un sonido aprendido antes de dormir se reproduce suavemente "
              "durante la noche, para que lo reconozcas dentro del sueño. Prometedor en trabajos de laboratorio "
              "recientes {S12}, todavía experimental."]),
            ("¿Ayuda la hipnosis?",
             ["La hipnosis es una forma cómoda de relajarte, fijar la intención y ensayarla, que es justo lo que "
              "pide la MILD. Pero en la única prueba de laboratorio rigurosa, añadir hipnosis no produjo más "
              "sueños lúcidos que la misma sugestión sin ella {S11}. Así que la hipnosis es una forma agradable "
              "de practicar la técnica, no un atajo, y Onira no afirma lo contrario."],
             []),
            ("Qué esperar",
             ["Cuenta con semanas de práctica, no con un sueño lúcido esta noche. El estudio más grande probó una "
              "semana de práctica: en el grupo que combinó pruebas de realidad, un despertar nocturno y MILD, se "
              "registraron sueños lúcidos en el 17,4 % de las noches de la semana de práctica, frente al 9,4 % de "
              "la semana anterior {S7}.",
              "En ese estudio, a quienes se dormían rápido después de la técnica les fue mejor, igual que a "
              "quienes ya recordaban bien sus sueños {S7}. Así que el primer paso más útil suele ser el más "
              "sencillo: [aprender a recordar tus sueños](/es/guias/como-recordar-tus-suenos/)."],
             []),
        ],
        "faq": [
            ("¿Los sueños lúcidos son reales?",
             "Sí. Se estudian en laboratorios del sueño, donde un sueño lúcido puede confirmarse con una señal "
             "que la persona dormida hace desde dentro del sueño {S12}, y tienen su propia literatura en "
             "neurociencia {S13}."),
            ("¿Cualquiera puede aprender a tener sueños lúcidos?",
             "Mucha gente puede aumentar sus probabilidades con práctica, sobre todo si recuerda bien sus sueños "
             "y usa una técnica como la MILD. Ninguna técnica funciona de forma fiable para todo el mundo {S5}, "
             "así que es una habilidad que se practica, no un resultado que esperar."),
            ("¿Cuánto tiempo lleva?",
             "Nadie puede dar un plazo fiable: el estudio más grande probó una sola semana de práctica {S7}, y la "
             "mayoría de los estudios son pequeños {S5}. Toma cualquier promesa de un sueño lúcido «esta noche» "
             "o «en tres noches» como marketing."),
            ("¿Tengo que despertarme por la noche?",
             "No necesariamente, pero las técnicas con más respaldo se practican durante un breve despertar "
             "nocturno {S7}. Eso resta sueño, así que limítalo a dos o tres noches por semana, y no lo hagas si "
             "estás pasando por un insomnio."),
            ("¿Es peligroso?",
             "Para la mayoría de la gente, los sueños lúcidos en sí parecen inofensivos. Entrenarlos a propósito "
             "resta sueño y no se aconseja a todo el mundo: mira "
             "[¿son peligrosos los sueños lúcidos?](/es/guias/son-peligrosos-los-suenos-lucidos/)."),
        ],
    }

    ES["guides"]["lucid_safe"] = {
        "slug": "son-peligrosos-los-suenos-lucidos",
        "nav": "¿Son peligrosos los sueños lúcidos?",
        "card": "¿Es seguro? Quién no debería entrenar los sueños lúcidos, la parálisis del sueño y cuándo parar.",
        "title": "¿Son peligrosos los sueños lúcidos? Precauciones | Onira",
        "desc": "Recordar los sueños no tiene inconvenientes conocidos. Entrenar los sueños lúcidos resta sueño: "
                "quién no debería, parálisis del sueño, cuándo parar.",
        "h1": "¿Son peligrosos los sueños lúcidos?",
        "lede": "En resumen: recordar los sueños está bien para todo el mundo, los sueños lúcidos en sí parecen "
                "inofensivos para la mayoría, y entrenarlos a propósito tiene costes reales para algunas personas.",
        "answer": "Recordar tus sueños no tiene inconvenientes conocidos, y el sueño lúcido en sí parece "
                  "inofensivo para la mayoría de la gente. Entrenarlo a propósito es otra cosa: las técnicas "
                  "habituales te despiertan por la noche, lo que resta sueño {S16}, y la inducción deliberada se "
                  "ha asociado con más disociación en algunas personas {S17}. No entrenes si has tenido psicosis o "
                  "episodios en los que te costaba distinguir lo que era real, pesadillas tras un hecho "
                  "traumático, insomnio en este momento o parálisis del sueño que te asusta.",
        "level": "beginner",
        "parent": "dreams_hub",
        "children": ["lucid_risks"],
        "sources": sources("S16", "S17", "S19", "S21"),
        "cta": cta,
        "sections": [
            ("Recordar y entrenar son dos cosas distintas",
             ["Recordar los sueños es prestar atención por la mañana y escribir unas líneas. No se ha encontrado "
              "ningún riesgo en eso.",
              "Entrenar los sueños lúcidos suele añadir un despertar nocturno unas cuantas veces por semana y una "
              "práctica antes de volver a dormirte. Ahí están los costes, y de ellos trata el resto de esta "
              "página."],
             []),
            ("Lo que dice la investigación",
             ["Los despertares nocturnos fragmentan el sueño por definición, y algunos investigadores del sueño "
              "han advertido que el interés por los beneficios del sueño lúcido ha dejado de lado ese coste "
              "{S16}.",
              "En un estudio que siguió a un grupo de personas durante dos meses, los intentos deliberados de "
              "inducir sueños lúcidos predecían un aumento de la disociación (sentirte desconectado de ti mismo "
              "o de tu entorno) y de la esquizotipia (una tendencia a percepciones y creencias inusuales). La "
              "frecuencia de los sueños lúcidos, en cambio, no estaba ligada a problemas psicológicos {S17}. Son "
              "resultados preliminares, no un veredicto, pero bastan para ser prudente."],
             []),
            ("Quién no debería entrenar los sueños lúcidos",
             ["No empieces a entrenar los sueños lúcidos, o déjalo, si:"],
             ["has tenido psicosis, o episodios en los que te costaba distinguir lo que era real (disociación, "
              "desrealización), o estás en seguimiento por alguno de ellos;",
              "tienes pesadillas ligadas a un hecho traumático (pesadillas postraumáticas): merecen la atención "
              "de un profesional, y la terapia de pesadillas con sueños lúcidos sigue siendo experimental {S19};",
              "tienes insomnio en este momento, o sigues para ello el recorrido Sueño de Onira: los despertares "
              "nocturnos van en contra de lo que intentas reconstruir;",
              "tienes a menudo parálisis del sueño que te asustan;",
              "trabajas de noche, o tienes que conducir o estar plenamente alerta temprano la mañana siguiente a "
              "un despertar nocturno."]),
            ("La parálisis del sueño, con calma",
             ["La parálisis del sueño es despertar mentalmente mientras el cuerpo sigue en la inmovilidad de la "
              "fase en la que se sueña, a veces con imágenes vívidas y aterradoras. Está ligada al sueño lúcido: "
              "quienes cuentan más de uno de estos fenómenos tienden a contar más del otro {S21}. Pasa sola, y "
              "concentrarte en un pequeño movimiento, un dedo de la mano o del pie, o en un sonido de la "
              "habitación puede ayudar a que termine.",
              "Este último consejo es práctica habitual, no evidencia de ensayos. Si los episodios son frecuentes "
              "o te asustan, habla con un médico."],
             []),
            ("Cuándo parar",
             ["Para, y habla con un profesional, si empieza a costarte distinguir los sueños de la vida "
              "despierta, si duermes peor o si la práctica te genera ansiedad. Parar es sencillo: deja los "
              "despertares nocturnos y conserva el diario de la mañana si te gusta.",
              "Estas precauciones se basan en la investigación, no son criterios médicos; ante la duda, pregunta "
              "a tu médico. Y las sustancias que se venden para provocar sueños lúcidos son terreno médico: habla "
              "con un médico; no es algo que Onira ofrezca."],
             []),
        ],
        "faq": [
            ("¿Te puedes morir en un sueño lúcido?",
             "Soñar que mueres no te hace daño: sigue siendo un sueño, y no conocemos ningún estudio que "
             "describa una muerte causada por un sueño lúcido. Los riesgos reales son otros, y más "
             "corrientes: dormir menos por los despertares nocturnos {S16} y, en algunas personas, más "
             "disociación al entrenarlo a propósito {S17}."),
            ("¿Te puedes quedar atrapado en un sueño lúcido?",
             "No: el sueño termina y te despiertas, como con cualquier otro. Lo que a veces se vive como "
             "estar atrapado es la parálisis del sueño, que asusta pero pasa sola."),
            ("¿El sueño lúcido es malo para el descanso?",
             "No se sabe que los sueños lúcidos en sí perjudiquen el descanso. Los métodos de entrenamiento que "
             "te despiertan por la noche sí restan sueño {S16}: limítalos a dos o tres noches por semana, y "
             "nunca antes de un día en que debas conducir temprano o estar plenamente alerta."),
            ("¿El sueño lúcido puede causar parálisis del sueño?",
             "Ambos fenómenos están ligados: quienes cuentan más de uno tienden a contar más del otro {S21}. Un "
             "vínculo no prueba que uno cause el otro, pero si la parálisis del sueño te asusta, es una buena "
             "razón para no entrenar."),
            ("¿Es seguro recordar los sueños?",
             "Sí. No se ha encontrado ningún inconveniente en prestar atención a tus sueños y anotarlos. Las "
             "precauciones de esta página se refieren a entrenar los sueños lúcidos."),
            ("¿El sueño lúcido puede ayudar con las pesadillas?",
             "Se está estudiando, pero la evidencia es escasa e inconsistente {S19}. Las pesadillas recurrentes, "
             "sobre todo tras un hecho traumático, merecen la atención de un médico o de un especialista del "
             "sueño."),
            ("¿Y los suplementos para tener sueños lúcidos?",
             "Las sustancias son terreno médico. Habla con un médico; no es algo que Onira ofrezca."),
        ],
    }

    _adv_es.add(ES, sources, cta)

# --------------------------------------------------------------------- pt ----

def _pt(PT, sources):
    PT["ui"]["level_labels"] = {"beginner": "Iniciante", "advanced": "Aprofundado"}
    PT["ui"]["paths_title"] = "Por onde você quer começar?"
    PT["ui"]["go_further_title"] = "Para ir mais longe"
    PT["ui"]["sources_title"] = "Fontes"
    PT["ui"]["safety_box"] = {
        "title": "Antes de treinar o sonho lúcido",
        "lines": [
            "Treinar costuma exigir acordar durante a noite, o que custa sono: no máximo duas ou três noites por "
            "semana, nunca se você trabalha à noite nem antes de um dia em que precise dirigir cedo ou estar "
            "totalmente alerta.",
            "Não comece, ou pare, se você já teve psicose ou episódios em que era difícil saber o que era real, se "
            "tem pesadelos depois de um evento traumático, se está passando por uma fase de insônia ou se a "
            "paralisia do sono assusta você.",
            "Pare e converse com um profissional se os sonhos começarem a ficar difíceis de distinguir da vida "
            "acordada, se o seu sono piorar ou se a prática deixar você com ansiedade.",
        ],
        "guide": "lucid_safe",
        "link": "Sonho lúcido é perigoso? A resposta completa",
    }
    cta = {"title": 'Sonhos, agora no Onira',
           "body": 'O Onira agora tem uma sessão na hora de dormir para lembrar dos seus sonhos, uma sessão noturna curta para praticar o sonho lúcido e um diário de sonhos privado. [Abrir Sonhos no Onira](/app/session/dream_recall/).'}

    PT["guides"]["dreams_hub"] = {
        "slug": "lembrar-sonhos-e-sonho-lucido",
        "nav": "Sonhos: por onde começar",
        "card": "Lembrar dos sonhos e sonho lúcido, da primeira manhã ao que diz a pesquisa.",
        "title": "Lembrar dos sonhos e sonho lúcido | Onira",
        "desc": "Por onde começar para lembrar dos seus sonhos e treinar o sonho lúcido: o que funciona, o que "
                "diz a pesquisa e quando ter cuidado. Com fontes.",
        "h1": "Lembrar dos sonhos e sonho lúcido: por onde começar",
        "lede": "Três perguntas trazem a maioria das pessoas até aqui: como lembrar dos sonhos, se dá para "
                "aprender o sonho lúcido e se ele é seguro. Esta página leva você à resposta de cada uma e diz o "
                "que a pesquisa sustenta.",
        "answer": "Todo mundo sonha; o que muda é quanto do sonho sobrevive ao despertar, e lembrar exige só um "
                  "pouco de atenção a cada manhã. O sonho lúcido, saber que está sonhando enquanto o sonho "
                  "continua, é uma habilidade que algumas pessoas aprendem com semanas de prática. Nunca é "
                  "garantido: nenhuma técnica funciona de forma confiável para todo mundo {S5}. Comece lembrando "
                  "dos seus sonhos; todo o resto se apoia nisso.",
        "level": "beginner",
        "children": ["remember_dreams", "what_is_lucid", "lucid_safe"],
        "safety_box": True,
        "sources": sources("S5", "S6", "S7", "S11", "S14"),
        "cta": cta,
        "sections": [
            ("O que é um sonho lúcido",
             ["Um sonho lúcido é um sonho em que você sabe que está sonhando enquanto ele acontece. Às vezes, nem "
              "sempre, isso vem com algum controle sobre o que acontece depois. Não é sonhar acordado, que é a "
              "mente divagando enquanto você está acordado: você está dormindo, e sonhando.",
              "Não é raro. Cerca de metade dos adultos se lembra de pelo menos um sonho lúcido na vida, e cerca "
              "de um quarto tem um por mês ou mais {S14}."],
             []),
            ("Por que começar lembrando",
             ["Lembrar dos sonhos é a parte simples e de baixo risco, e vem primeiro por um motivo prático: no "
              "maior estudo feito até agora, lembrar bem dos sonhos foi um dos fatores que previam o sucesso com "
              "as técnicas de sonho lúcido {S7}. Um sonho de que você não se lembra é um sonho que você não "
              "consegue reconhecer, nem na hora nem depois.",
              "Lembrar dos sonhos também pode bastar por si só. Muita gente só quer saber do que são feitas as "
              "suas noites, e alguns minutos a cada manhã resolvem isso."],
             []),
            ("Quais técnicas têm mais evidências",
             ["As revisões da pesquisa concordam em dois pontos. A maioria dos estudos é pequena e curta, e "
              "nenhuma técnica produz sonhos lúcidos de forma confiável em todo mundo {S5}. Entre as técnicas "
              "testadas na última década, a MILD (repetir a intenção de perceber que está sonhando, geralmente "
              "durante um breve despertar no meio da noite) se saiu melhor {S6}.",
              "Os testes de realidade durante o dia, o conselho mais comum na internet, ficaram entre os mais "
              "fracos quando usados sozinhos {S7}. A página sobre "
              "[o que é sonho lúcido](/pt/guias/o-que-e-sonho-lucido/) explica cada técnica e o que esperar "
              "dela."],
             []),
            ("Onde a hipnose entra",
             ["A hipnose é uma forma confortável de fazer três coisas que essas técnicas pedem: relaxar na hora "
              "de dormir, definir a intenção com clareza e ensaiá-la na imaginação. É só isso que atribuímos a "
              "ela aqui. No único teste rigoroso em laboratório, acrescentar hipnose não produziu mais sonhos "
              "lúcidos do que a mesma sugestão sem ela {S11}. Se você tem curiosidade sobre o método em si, veja "
              "[como aprender auto-hipnose](/pt/guias/como-aprender-auto-hipnose/)."],
             []),
        ],
        "faq": [
            ("Todo mundo sonha?",
             "Sim. O que muda de uma pessoa para outra é quanto do sonho sobrevive ao despertar, e isso depende "
             "sobretudo da atenção e dos primeiros segundos depois de acordar. Quem diz que nunca sonha "
             "geralmente perde os sonhos nesses segundos."),
            ("Qualquer pessoa pode aprender a ter sonhos lúcidos?",
             "Muita gente consegue aumentar as chances com prática, principalmente depois de passar a lembrar bem "
             "dos sonhos {S7}. Nenhuma técnica funciona de forma confiável para todo mundo {S5}, então encare "
             "isso como uma habilidade a praticar, não como um resultado a esperar numa noite específica."),
            ("Sonho lúcido é a mesma coisa que sonhar acordado?",
             "Não. Sonhar acordado é a mente divagando enquanto você está acordado. O sonho lúcido acontece "
             "durante o sono: você está sonhando, e sabe disso."),
            ("A hipnose pode me dar sonhos lúcidos?",
             "Ela pode ajudar você a relaxar, definir a intenção e ensaiá-la, que é o que pede a técnica mais "
             "estudada. Não foi demonstrado que ela acrescente algo além da própria técnica {S11}, e o Onira não "
             "afirma isso."),
            ("É seguro?",
             "Lembrar dos sonhos não tem nenhuma desvantagem conhecida. Treinar o sonho lúcido custa um pouco de "
             "sono e não é para todo mundo: leia [sonho lúcido é perigoso?](/pt/guias/sonho-lucido-e-perigoso/) "
             "antes de praticar à noite."),
        ],
    }

    PT["guides"]["remember_dreams"] = {
        "slug": "como-lembrar-dos-sonhos",
        "nav": "Lembrar dos sonhos",
        "card": "Quero lembrar dos meus sonhos: uma rotina matinal em quatro passos, e por que um diário "
                "funciona.",
        "title": "Como lembrar dos sonhos: rotina em 4 passos | Onira",
        "desc": "Como lembrar dos sonhos: defina a intenção ao deitar, fique imóvel ao acordar, reconstrua o "
                "sonho, anote uma palavra. E por que um diário funciona.",
        "h1": "Como lembrar dos sonhos",
        "lede": "Todo mundo sonha. Lembrar é principalmente uma questão de atenção, e do que você faz no primeiro "
                "minuto depois de acordar; é por isso que costuma ficar mais fácil com a prática.",
        "answer": "Antes de dormir, decida que vai lembrar dos seus sonhos. Ao acordar, fique imóvel, de olhos "
                  "fechados, e deixe a última imagem voltar; siga o fio de trás para frente, cena por cena, e "
                  "então anote alguma coisa antes de se mexer ou de pensar no dia, nem que seja uma única "
                  "palavra. Faça isso toda manhã, inclusive nas manhãs em que nada volta: manter um diário de "
                  "sonhos aumentou a lembrança em pessoas que se lembravam de poucos ou de alguns dos seus "
                  "sonhos {S1}.",
        "level": "beginner",
        "parent": "dreams_hub",
        "children": ["dream_journal"],
        "sources": sources("S1", "S2", "S3", "S4", "S7"),
        "cta": cta,
        "sections": [
            ("Por que os sonhos somem tão rápido",
             ["Esquecer um sonho não quer dizer que você não sonhou. O que muda de uma pessoa para outra é quanto "
              "do sonho sobrevive ao despertar. Nos primeiros instantes, o sonho é frágil, e tudo o que desvia a "
              "sua atenção (o despertador, levantar, o primeiro pensamento sobre o dia) tende a apagá-lo.",
              "É por isso que os primeiros segundos contam mais do que qualquer coisa que você faça depois, e é "
              "em torno deles que a rotina abaixo foi construída."],
             []),
            ("A rotina matinal em quatro passos",
             ["Este é o conselho padrão da literatura sobre lembrança de sonhos. Ele não foi testado passo a passo "
              "num ensaio, mas cada passo decorre do motivo pelo qual os sonhos somem."],
             ["Defina a intenção ao deitar. Repita, de forma simples, uma ou duas vezes, que você vai lembrar dos "
              "seus sonhos ao acordar. Em estudos mais antigos, só o incentivo já bastava para aumentar a "
              "lembrança {S3}.",
              "Ao acordar, não se mexa. Mantenha os olhos fechados e o corpo parado: se mexer, abrir os olhos e "
              "pegar o celular são os momentos em que os sonhos escapam.",
              "Deixe a última imagem voltar e siga o fio de trás para frente. Comece pelo que você estava vendo "
              "ou sentindo logo antes de acordar e pergunte o que veio antes disso, e antes ainda.",
              "Escreva antes de qualquer outra coisa. Uma palavra-chave, uma frase, uma sensação, no papel ou no "
              "celular, antes de olhar uma única mensagem. Muitas vezes mais detalhes voltam enquanto você "
              "escreve."]),
            ("Por que um diário de sonhos funciona",
             ["Escrever toda manhã é a forma mais confiável de lembrar mais. Num estudo com 285 pessoas, manter "
              "um diário de sonhos por duas semanas aumentou a lembrança em quem se lembrava de poucos ou de "
              "alguns sonhos; em quem já se lembrava de muitos, não acrescentou nada {S1}. O mesmo “efeito "
              "diário” voltou a aparecer ao longo de quatro semanas {S2}.",
              "O efeito tende a diminuir quando a motivação cai depois da primeira semana {S2}, então deixe tudo "
              "fácil: um caderno e uma caneta ao lado da cama, ou uma nota no celular, algumas linhas, sem "
              "pressão para escrever bem."],
             []),
            ("E se nada voltar?",
             ["Escreva “nenhum sonho” e a data mesmo assim. Parece inútil, mas mantém o hábito e a atenção, que "
              "são a base do efeito do diário. Fragmentos contam: uma cor, um lugar, um clima, um rosto.",
              "Quem se lembra de pouco no início costuma ser quem mais ganha com um diário {S1}, então uma "
              "primeira semana em branco não é sinal de que não vai funcionar para você."],
             []),
            ("A hipnose pode ajudar a lembrar dos sonhos?",
             ["Ela pode ser uma forma confortável de dar o primeiro passo: relaxar na hora de dormir e definir a "
              "intenção com clareza. Sugestões hipnóticas para lembrar dos sonhos já foram usadas na prática "
              "clínica, inclusive com pessoas que raramente se lembram deles {S4}.",
              "Isso é experiência clínica, não um ensaio controlado: veja a hipnose como uma forma agradável de "
              "definir a intenção, e não como um extra comprovado."],
             []),
        ],
        "faq": [
            ("Quanto tempo leva para começar a lembrar dos sonhos?",
             "Não há um prazo fixo. No estudo do diário, a lembrança aumentou ao longo de duas semanas de "
             "anotações diárias em pessoas que se lembravam de poucos ou de alguns sonhos {S1}. Se você já se "
             "lembra dos seus sonhos na maioria das manhãs, talvez um diário não acrescente mais."),
            ("É normal nunca lembrar dos sonhos?",
             "É comum, e não quer dizer que você não sonhe. Geralmente quer dizer que pouco do sonho sobrevive "
             "aos primeiros instantes depois de acordar, e é exatamente nisso que a rotina matinal e o diário "
             "trabalham."),
            ("Papel ou celular?",
             "O que você for usar com menos esforço. O celular é prático; só escreva o sonho antes de abrir as "
             "mensagens ou as notícias, porque tudo o que puxa a sua atenção para o dia pode apagar o sonho."),
            ("Lembrar dos sonhos é o primeiro passo para o sonho lúcido?",
             "Sim. Lembrar bem dos sonhos foi um dos fatores que previam o sucesso com as técnicas de sonho "
             "lúcido no maior estudo feito até agora {S7}. Veja "
             "[o que é sonho lúcido](/pt/guias/o-que-e-sonho-lucido/)."),
            ("Lembrar dos sonhos tem alguma desvantagem?",
             "Nenhuma conhecida. É diferente de treinar o sonho lúcido, que envolve acordar durante a noite e "
             "[tem custos para algumas pessoas](/pt/guias/sonho-lucido-e-perigoso/)."),
        ],
    }

    PT["guides"]["what_is_lucid"] = {
        "slug": "o-que-e-sonho-lucido",
        "nav": "O que é sonho lúcido?",
        "card": "Quero experimentar o sonho lúcido: o que é, quem tem e quais técnicas têm evidências.",
        "title": "O que é sonho lúcido e dá para aprender? | Onira",
        "desc": "Sonho lúcido é saber que você está sonhando durante o sonho. Quão comum é, como é, quais "
                "técnicas têm evidências e o que esperar.",
        "h1": "O que é sonho lúcido, e qualquer pessoa pode aprender?",
        "lede": "Uma explicação simples do sonho lúcido: o que é, quantas pessoas têm e o que a pesquisa diz "
                "sobre aprender a ter mais.",
        "answer": "Um sonho lúcido é um sonho em que você sabe que está sonhando enquanto ele ainda continua. "
                  "Cerca de metade dos adultos já teve pelo menos um, e cerca de um quarto tem um por mês ou mais "
                  "{S14}. Muita gente consegue aumentar as chances com prática; a técnica mais estudada, a MILD, "
                  "costuma ser praticada durante um breve despertar no meio da noite {S6, S7}. Conte com semanas, "
                  "não com noites, e sem garantia: nenhuma técnica funciona de forma confiável para todo mundo "
                  "{S5}.",
        "level": "beginner",
        "parent": "dreams_hub",
        "children": LUCID_CHILDREN,
        "safety_box": True,
        "sources": sources("S14", "S6", "S7", "S5", "S13", "S19", "S9", "S12", "S11"),
        "cta": cta,
        "sections": [
            ("Como é a experiência",
             ["Geralmente algo estranho no sonho o denuncia: um lugar que não faz sentido, uma pessoa que não "
              "poderia estar ali, um texto que muda quando você lê de novo. Então vem a percepção: isto é um "
              "sonho. Às vezes, nem sempre, isso vem com algum controle sobre o que acontece depois {S14}; muitas "
              "vezes você simplesmente continua sonhando, consciente disso.",
              "Quem pratica também relata falsos despertares: sonhar que acordou, se levantou e começou o dia, "
              "antes de acordar de verdade."],
             []),
            ("Para que as pessoas usam",
             ["As pessoas usam o sonho lúcido para aproveitar o sonho, ensaiar um movimento ou uma habilidade, ou "
              "explorar uma ideia {S13}. Existe pesquisa sobre esses usos, mas ela ainda está no começo: veja-os "
              "como o que as pessoas fazem com o sonho lúcido, não como benefícios comprovados.",
              "O sonho lúcido também é estudado como forma de tratar pesadelos, mas essa evidência é escassa e "
              "inconsistente {S19}. Pesadelos recorrentes merecem um médico ou um especialista em sono, não uma "
              "técnica tirada de um site."],
             []),
            ("Como se aprende",
             ["A maioria das técnicas combina duas coisas: um hábito mais forte de perceber que você está "
              "sonhando, e um momento da noite em que é provável que você sonhe. As principais, e o que a "
              "pesquisa diz sobre cada uma:"],
             ["MILD (indução mnemônica de sonhos lúcidos). Depois de acordar no meio da noite, você relembra o "
              "sonho de onde acabou de sair, repete uma intenção como “da próxima vez que eu estiver sonhando, "
              "vou lembrar que estou sonhando” e se imagina de volta nesse sonho, percebendo que é um sonho. Foi "
              "a que se saiu melhor numa revisão dos estudos da última década {S6}.",
              "Acordar e voltar para a cama (WBTB, “wake back to bed”). Você acorda depois de cerca de cinco "
              "horas de sono, fica um pouco acordado e depois volta para a cama praticando MILD ou SSILD. As "
              "fases de sono REM, quando se sonha, ficam mais longas no fim da noite, e é por isso que esse "
              "momento ajuda {S7}. Custa um pouco de sono.",
              "SSILD (sonho lúcido iniciado pelos sentidos). Depois de um despertar noturno, você passa a atenção "
              "pela visão, pela audição e pelas sensações do corpo em alguns ciclos lentos, e depois se deixa "
              "levar pelo sono. No maior estudo, funcionou mais ou menos tão bem quanto a MILD {S7}.",
              "Testes de realidade. Verificar várias vezes por dia se você está sonhando, por exemplo lendo um "
              "texto duas vezes. Muito populares na internet, e entre os mais fracos quando usados sozinhos "
              "{S7, S9}; podem ajudar como parte de uma prática combinada.",
              "Sinais sonoros durante o sono. Um som aprendido antes de dormir é tocado baixinho durante a noite, "
              "para que você o reconheça dentro do sonho. Promissor em trabalhos de laboratório recentes {S12}, "
              "ainda experimental."]),
            ("A hipnose ajuda?",
             ["A hipnose é uma forma confortável de relaxar, definir a intenção e ensaiá-la, que é justamente o "
              "que a MILD pede. Mas no único teste rigoroso em laboratório, acrescentar hipnose não produziu mais "
              "sonhos lúcidos do que a mesma sugestão sem ela {S11}. Então a hipnose é uma forma agradável de "
              "praticar a técnica, não um atalho, e o Onira não afirma o contrário."],
             []),
            ("O que esperar",
             ["Conte com semanas de prática, não com um sonho lúcido hoje à noite. O maior estudo testou uma "
              "semana de prática: no grupo que combinou testes de realidade, um despertar noturno e MILD, houve "
              "relatos de sonhos lúcidos em 17,4% das noites da semana de prática, contra 9,4% na semana "
              "anterior {S7}.",
              "Nesse estudo, quem pegava no sono rapidamente depois da técnica se saiu melhor, assim como quem já "
              "se lembrava bem dos sonhos {S7}. Então o primeiro passo mais útil costuma ser o mais simples: "
              "[aprender a lembrar dos seus sonhos](/pt/guias/como-lembrar-dos-sonhos/)."],
             []),
        ],
        "faq": [
            ("Sonhos lúcidos existem mesmo?",
             "Sim. Eles são estudados em laboratórios do sono, onde um sonho lúcido pode ser confirmado por um "
             "sinal que a pessoa adormecida faz de dentro do sonho {S12}, e têm uma literatura própria em "
             "neurociência {S13}."),
            ("Qualquer pessoa pode aprender a ter sonhos lúcidos?",
             "Muita gente consegue aumentar as chances com prática, principalmente com uma boa lembrança dos "
             "sonhos e uma técnica como a MILD. Nenhuma técnica funciona de forma confiável para todo mundo "
             "{S5}, então é uma habilidade a praticar, não um resultado a esperar."),
            ("Quanto tempo leva?",
             "Ninguém pode dar um prazo confiável: o maior estudo testou uma única semana de prática {S7}, e a "
             "maioria dos estudos é pequena {S5}. Trate qualquer promessa de sonho lúcido “hoje à noite” ou "
             "“em três noites” como marketing."),
            ("Preciso acordar durante a noite?",
             "Não necessariamente, mas as técnicas com mais respaldo são praticadas durante um breve despertar "
             "noturno {S7}. Isso custa sono, então limite a duas ou três noites por semana, e não faça se estiver "
             "passando por uma fase de insônia."),
            ("É perigoso?",
             "Para a maioria das pessoas, os sonhos lúcidos em si parecem inofensivos. Treinar deliberadamente "
             "para tê-los custa sono e não é recomendado para todo mundo: veja "
             "[sonho lúcido é perigoso?](/pt/guias/sonho-lucido-e-perigoso/)."),
        ],
    }

    PT["guides"]["lucid_safe"] = {
        "slug": "sonho-lucido-e-perigoso",
        "nav": "Sonho lúcido é perigoso?",
        "card": "É seguro? Quem não deve treinar o sonho lúcido, paralisia do sono e quando parar.",
        "title": "Sonho lúcido é perigoso? Quem não deve tentar | Onira",
        "desc": "Lembrar dos sonhos não tem desvantagem conhecida. Treinar o sonho lúcido custa sono e não é para "
                "todos: quem não deve, paralisia do sono, quando parar.",
        "h1": "Sonho lúcido é perigoso?",
        "lede": "Em resumo: lembrar dos sonhos é tranquilo para todo mundo, os sonhos lúcidos em si parecem "
                "inofensivos para a maioria das pessoas, e treinar deliberadamente para tê-los tem custos reais "
                "para algumas.",
        "answer": "Lembrar dos seus sonhos não tem nenhuma desvantagem conhecida, e o sonho lúcido em si parece "
                  "inofensivo para a maioria das pessoas. Treinar deliberadamente é outra história: as técnicas "
                  "habituais fazem você acordar durante a noite, o que custa sono {S16}, e a indução deliberada "
                  "já foi associada a mais dissociação em algumas pessoas {S17}. Não treine se você já teve "
                  "psicose ou episódios em que era difícil saber o que era real, pesadelos depois de um evento "
                  "traumático, insônia neste momento ou paralisia do sono que assusta você.",
        "level": "beginner",
        "parent": "dreams_hub",
        "children": ["lucid_risks"],
        "sources": sources("S16", "S17", "S19", "S21"),
        "cta": cta,
        "sections": [
            ("Lembrar e treinar são coisas diferentes",
             ["Lembrar dos sonhos é prestar atenção de manhã e escrever algumas linhas. Nenhum risco foi "
              "encontrado nisso.",
              "Treinar o sonho lúcido geralmente acrescenta um despertar noturno algumas vezes por semana e uma "
              "prática antes de voltar a dormir. É aí que estão os custos, e eles são o assunto do resto desta "
              "página."],
             []),
            ("O que diz a pesquisa",
             ["Despertares noturnos fragmentam o sono por definição, e pesquisadores do sono alertaram que a "
              "atenção dada aos benefícios do sonho lúcido deixou esse custo de lado {S16}.",
              "Num estudo que acompanhou pessoas por dois meses, as tentativas deliberadas de induzir sonhos "
              "lúcidos previram um aumento da dissociação (sentir-se desligado de si mesmo ou do ambiente) e da "
              "esquizotipia (uma tendência a percepções e crenças incomuns). A frequência dos sonhos lúcidos, em "
              "si, não estava ligada a problemas psicológicos {S17}. São resultados iniciais, não um veredito, "
              "mas bastam para ter cautela."],
             []),
            ("Quem não deve treinar o sonho lúcido",
             ["Não comece a treinar o sonho lúcido, ou pare, se você:"],
             ["já teve psicose, ou episódios em que era difícil saber o que era real (dissociação, "
              "desrealização), ou faz acompanhamento por algum deles;",
              "tem pesadelos ligados a um evento traumático (pesadelos pós-traumáticos): eles merecem um "
              "profissional, e a terapia de pesadelos com sonho lúcido ainda é experimental {S19};",
              "está com insônia neste momento, ou segue para isso a jornada Sono do Onira: os despertares "
              "noturnos vão contra o que você está tentando reconstruir;",
              "tem paralisia do sono com frequência e ela assusta você;",
              "trabalha à noite, ou precisa dirigir ou estar totalmente alerta cedo na manhã seguinte a um "
              "despertar noturno."]),
            ("Paralisia do sono, com calma",
             ["A paralisia do sono é a mente acordar enquanto o corpo ainda está na imobilidade do sono em que se "
              "sonha, às vezes com imagens vívidas e assustadoras. Ela está ligada ao sonho lúcido: quem relata "
              "mais de um tende a relatar mais do outro {S21}. Ela passa sozinha, e concentrar-se num pequeno "
              "movimento, um dedo da mão ou do pé, ou num som do quarto pode ajudar a encerrá-la.",
              "Esse último conselho é prática comum, não evidência de ensaios. Se os episódios forem frequentes "
              "ou assustarem você, converse com um médico."],
             []),
            ("Quando parar",
             ["Pare, e converse com um profissional, se os sonhos começarem a ficar difíceis de distinguir da "
              "vida acordada, se o seu sono piorar ou se a prática deixar você com ansiedade. Parar é simples: "
              "deixe de lado os despertares noturnos e mantenha o diário da manhã se gostar dele.",
              "Essas precauções vêm da pesquisa, não são critérios médicos; na dúvida, pergunte ao seu médico. E "
              "substâncias vendidas para provocar sonhos lúcidos são assunto médico: converse com um médico; não "
              "é algo que o Onira oferece."],
             []),
        ],
        "faq": [
            ("Sonho lúcido faz mal para o sono?",
             "Não se sabe de nenhum mal que os sonhos lúcidos em si façam ao sono. Já os métodos de treino que "
             "fazem você acordar à noite custam sono {S16}: limite a duas ou três noites por semana, e nunca "
             "antes de um dia em que precise dirigir cedo ou estar totalmente alerta."),
            ("Sonho lúcido pode causar paralisia do sono?",
             "Os dois estão ligados: quem relata mais de um tende a relatar mais do outro {S21}. Uma ligação não "
             "prova que um cause o outro, mas se a paralisia do sono assusta você, é um bom motivo para não "
             "treinar."),
            ("Lembrar dos sonhos é seguro?",
             "Sim. Nenhuma desvantagem foi encontrada em prestar atenção aos seus sonhos e anotá-los. As "
             "precauções desta página são sobre treinar o sonho lúcido."),
            ("O sonho lúcido pode ajudar com pesadelos?",
             "Isso está sendo estudado, mas a evidência é escassa e inconsistente {S19}. Pesadelos recorrentes, "
             "principalmente depois de um evento traumático, merecem um médico ou um especialista em sono."),
            ("E os suplementos para ter sonhos lúcidos?",
             "Substâncias são assunto médico. Converse com um médico; não é algo que o Onira oferece."),
        ],
    }

    _adv_pt.add(PT, sources, cta)

# --------------------------------------------------------------------- de ----

def _de(DE, sources):
    DE["ui"]["level_labels"] = {"beginner": "Einstieg", "advanced": "Vertiefung"}
    DE["ui"]["paths_title"] = "Womit möchtest du anfangen?"
    DE["ui"]["go_further_title"] = "Tiefer einsteigen"
    DE["ui"]["sources_title"] = "Quellen"
    DE["ui"]["safety_box"] = {
        "title": "Bevor du Klarträume trainierst",
        "lines": [
            "Training heißt oft, nachts aufzuwachen, und das kostet Schlaf: höchstens zwei oder drei Nächte pro "
            "Woche, nie wenn du in Nachtschicht arbeitest oder vor einem Tag, an dem du früh Auto fahren oder voll "
            "wach sein musst.",
            "Fang nicht an, oder hör auf, wenn du eine Psychose oder Phasen hattest, in denen schwer zu sagen war, "
            "was real ist, wenn du nach einem traumatischen Erlebnis Albträume hast, wenn du gerade unter "
            "Schlafstörungen leidest oder wenn dir Schlafparalyse Angst macht.",
            "Hör auf und sprich mit einer Fachperson, wenn sich Träume kaum noch vom Wachleben unterscheiden "
            "lassen, wenn dein Schlaf schlechter wird oder wenn dich die Übung ängstlich macht.",
        ],
        "guide": "lucid_safe",
        "link": "Ist Klarträumen gefährlich? Die ausführliche Antwort",
    }
    cta = {"title": 'Träume, jetzt in Onira',
           "body": 'Onira hat jetzt eine Sitzung zum Zubettgehen, um sich an Träume zu erinnern, eine kurze Nachtsitzung zum Üben des Klarträumens und ein privates Traumtagebuch. [Träume in Onira öffnen](/app/session/dream_recall/).'}

    DE["guides"]["dreams_hub"] = {
        "slug": "traeume-erinnern-und-klartraeumen",
        "nav": "Träume: der Einstieg",
        "card": "Sich an Träume erinnern und Klarträumen, vom ersten Morgen bis zu dem, was die Forschung sagt.",
        "title": "Träume erinnern und Klarträumen: der Einstieg | Onira",
        "desc": "Wie du anfängst, dich an Träume zu erinnern und Klarträumen zu üben: was funktioniert, was die "
                "Forschung sagt, wann Vorsicht gilt. Mit Quellen.",
        "h1": "Sich an Träume erinnern und Klarträumen: wo du anfängst",
        "lede": "Drei Fragen führen die meisten hierher: wie man sich überhaupt an Träume erinnert, ob man "
                "Klarträumen lernen kann und ob es sicher ist. Diese Seite bringt dich zur passenden Antwort und "
                "sagt, was die Forschung stützt.",
        "answer": "Jeder Mensch träumt; der Unterschied liegt darin, wie viel davon das Aufwachen übersteht, und "
                  "sich zu erinnern braucht nur jeden Morgen ein wenig Aufmerksamkeit. Klarträumen, also zu "
                  "wissen, dass du träumst, während der Traum weiterläuft, ist eine Fähigkeit, die manche "
                  "Menschen mit wochenlanger Übung lernen. Eine Garantie gibt es nie: Keine Technik wirkt bei "
                  "allen zuverlässig {S5}. Fang damit an, dich an deine Träume zu erinnern; alles andere baut "
                  "darauf auf.",
        "level": "beginner",
        "children": ["remember_dreams", "what_is_lucid", "lucid_safe"],
        "safety_box": True,
        "sources": sources("S5", "S6", "S7", "S11", "S14"),
        "cta": cta,
        "sections": [
            ("Was ein Klartraum ist",
             ["Ein Klartraum (auch luzider Traum) ist ein Traum, in dem du weißt, dass du träumst, während er "
              "geschieht. Manchmal, nicht immer, kannst du dann ein Stück weit mitbestimmen, was als Nächstes "
              "passiert. Es ist kein Tagträumen, also kein Abschweifen der Gedanken im Wachzustand: Du schläfst "
              "und träumst.",
              "Selten ist das nicht. Etwa die Hälfte der Erwachsenen erinnert sich an mindestens einen Klartraum "
              "im Leben, und etwa ein Viertel hat einen pro Monat oder öfter {S14}."],
             []),
            ("Warum mit dem Erinnern anfangen",
             ["Sich an Träume zu erinnern ist der einfache Teil mit geringem Risiko, und er kommt aus einem "
              "praktischen Grund zuerst: In der bisher größten Studie gehörte eine gute Traumerinnerung zu den "
              "Faktoren, die den Erfolg mit Klartraumtechniken vorhersagten {S7}. Einen Traum, an den du dich "
              "nicht erinnerst, kannst du nicht als Traum erkennen, weder im Moment noch später.",
              "Das Erinnern kann auch für sich allein genügen. Viele wollen einfach wissen, woraus ihre Nächte "
              "bestehen, und dafür reichen ein paar Minuten jeden Morgen."],
             []),
            ("Welche Techniken am besten belegt sind",
             ["Übersichtsarbeiten sind sich in zwei Punkten einig. Die meisten Studien sind klein und kurz, und "
              "keine Technik führt bei allen zuverlässig zu Klarträumen {S5}. Unter den Techniken, die im letzten "
              "Jahrzehnt getestet wurden, schnitt MILD am besten ab {S6}: Dabei wiederholst du die Absicht, zu "
              "bemerken, dass du träumst, meist während eines kurzen nächtlichen Aufwachens.",
              "Realitätschecks am Tag, der häufigste Tipp im Netz, gehörten für sich allein zu den schwächsten "
              "{S7}. Die Seite [Was ist ein Klartraum?](/de/ratgeber/was-ist-ein-klartraum/) geht jede Technik "
              "durch und sagt, was du erwarten kannst."],
             []),
            ("Wo Hypnose ihren Platz hat",
             ["Hypnose ist ein angenehmer Weg, drei Dinge zu tun, die diese Techniken verlangen: dich beim "
              "Zubettgehen zu entspannen, die Absicht klar zu setzen und sie in der Vorstellung einzuüben. Mehr "
              "schreiben wir ihr hier nicht zu. Im einzigen strengen Labortest brachte zusätzliche Hypnose nicht "
              "mehr Klarträume als dieselbe Suggestion ohne Hypnose {S11}. Wenn dich die Methode selbst "
              "interessiert: [Selbsthypnose lernen](/de/ratgeber/selbsthypnose-lernen/)."],
             []),
        ],
        "faq": [
            ("Träumt jeder?",
             "Ja. Unterschiedlich ist, wie viel von einem Traum das Aufwachen übersteht, und das hängt vor allem "
             "von der Aufmerksamkeit und den ersten Sekunden nach dem Aufwachen ab. Wer sagt, nie zu träumen, "
             "verliert seine Träume meist genau in diesen Sekunden."),
            ("Kann jeder Klarträumen lernen?",
             "Viele können ihre Chancen durch Übung erhöhen, besonders wenn sie sich schon gut an ihre Träume "
             "erinnern {S7}. Keine Technik wirkt bei allen zuverlässig {S5}; sieh es also als Fähigkeit, die man "
             "übt, nicht als Ergebnis, das man in einer bestimmten Nacht erwarten kann."),
            ("Ist ein Klartraum dasselbe wie Tagträumen?",
             "Nein. Beim Tagträumen schweifen die Gedanken ab, während du wach bist. Ein Klartraum passiert im "
             "Schlaf: Du träumst und weißt es."),
            ("Kann Hypnose mir Klarträume verschaffen?",
             "Sie kann dir helfen, dich zu entspannen, die Absicht zu setzen und sie einzuüben, also genau das, "
             "was die am besten untersuchte Technik verlangt. Dass sie über die Technik selbst hinaus etwas "
             "bringt, wurde nicht gezeigt {S11}, und Onira behauptet das auch nicht."),
            ("Ist es sicher?",
             "Sich an Träume zu erinnern hat keinen bekannten Nachteil. Klarträume zu trainieren kostet etwas "
             "Schlaf und ist nicht für jeden: Lies [Ist Klarträumen gefährlich?](/de/ratgeber/ist-klartraeumen-gefaehrlich/), "
             "bevor du nachts übst."),
        ],
    }

    DE["guides"]["remember_dreams"] = {
        "slug": "wie-man-sich-an-traeume-erinnert",
        "nav": "Sich an Träume erinnern",
        "card": "Ich will mich an meine Träume erinnern: eine Morgenroutine in vier Schritten, und warum ein "
                "Traumtagebuch wirkt.",
        "title": "Wie man sich an Träume erinnert: 4 Schritte | Onira",
        "desc": "So erinnerst du dich an Träume: Absicht setzen, beim Aufwachen still liegen, den Traum "
                "zurückverfolgen, ein Wort notieren. Und warum ein Tagebuch wirkt.",
        "h1": "Wie man sich an Träume erinnert",
        "lede": "Jeder Mensch träumt. Sich zu erinnern ist vor allem eine Frage der Aufmerksamkeit und dessen, "
                "was du in der ersten Minute nach dem Aufwachen tust; deshalb wird es mit Übung meist leichter.",
        "answer": "Nimm dir vor dem Einschlafen vor, dich an deine Träume zu erinnern. Bleib beim Aufwachen still "
                  "liegen, mit geschlossenen Augen, und lass das letzte Bild zurückkommen; verfolge es rückwärts, "
                  "Szene für Szene, und schreib dann etwas auf, bevor du dich bewegst oder an den Tag denkst, und "
                  "sei es nur ein Wort. Mach das jeden Morgen, auch an den Morgen, an denen nichts zurückkommt: "
                  "Ein Traumtagebuch steigerte die Erinnerung bei Menschen, die sich an wenige oder einige ihrer "
                  "Träume erinnerten {S1}.",
        "level": "beginner",
        "parent": "dreams_hub",
        "children": ["dream_journal"],
        "sources": sources("S1", "S2", "S3", "S4", "S7"),
        "cta": cta,
        "sections": [
            ("Warum Träume so schnell verblassen",
             ["Einen Traum zu vergessen heißt nicht, dass du keinen hattest. Unterschiedlich ist, wie viel davon "
              "das Aufwachen übersteht. In den ersten Momenten ist ein Traum zerbrechlich, und alles, was deine "
              "Aufmerksamkeit woandershin lenkt (ein Wecker, das Aufstehen, der erste Gedanke an den Tag), "
              "verdrängt ihn leicht.",
              "Deshalb zählen die ersten Sekunden mehr als alles, was du danach tust, und deshalb ist die Routine "
              "unten um sie herum gebaut."],
             []),
            ("Die Morgenroutine in vier Schritten",
             ["Das ist der übliche Rat in der Fachliteratur zur Traumerinnerung. Er wurde nicht Schritt für "
              "Schritt in einer Studie getestet, aber jeder Schritt ergibt sich daraus, warum Träume verblassen."],
             ["Setz die Absicht beim Zubettgehen. Sag dir ein- oder zweimal ganz einfach, dass du dich beim "
              "Aufwachen an deine Träume erinnern wirst. In älteren Studien reichte schon Ermutigung allein, um "
              "die Erinnerung zu steigern {S3}.",
              "Beweg dich beim Aufwachen nicht. Lass die Augen zu und den Körper ruhig: Sich bewegen, die Augen "
              "öffnen und nach dem Handy greifen sind die Momente, in denen Träume entgleiten.",
              "Lass das letzte Bild zurückkommen und verfolge es dann rückwärts. Beginne bei dem, was du kurz vor "
              "dem Aufwachen gesehen oder gefühlt hast, und frag dich, was davor kam, und davor.",
              "Schreib zuerst, vor allem anderen. Ein Stichwort, ein Satz, ein Gefühl, auf Papier oder im Handy, "
              "bevor du auch nur eine Nachricht ansiehst. Beim Schreiben kommen oft weitere Details zurück."]),
            ("Warum ein Traumtagebuch wirkt",
             ["Jeden Morgen zu schreiben ist der verlässlichste Weg, sich an mehr zu erinnern. In einer Studie "
              "mit 285 Personen steigerte ein zweiwöchiges Traumtagebuch die Erinnerung bei denen, die sich an "
              "wenige oder einige Träume erinnerten; bei Menschen, die sich ohnehin an viel erinnerten, brachte "
              "es nichts zusätzlich {S1}. Derselbe „Tagebucheffekt“ zeigte sich erneut über vier Wochen {S2}.",
              "Der Effekt lässt oft nach, wenn die Motivation nach der ersten Woche sinkt {S2}; mach es dir also "
              "so leicht wie möglich: ein Notizbuch und ein Stift neben dem Bett oder eine Notiz im Handy, ein "
              "paar Zeilen, ohne den Anspruch, schön zu schreiben."],
             []),
            ("Und wenn nichts zurückkommt?",
             ["Schreib trotzdem „kein Traum“ und das Datum auf. Das klingt sinnlos, hält aber die Gewohnheit und "
              "die Aufmerksamkeit wach, und genau darauf beruht der Tagebucheffekt. Bruchstücke zählen: eine "
              "Farbe, ein Ort, eine Stimmung, ein Gesicht.",
              "Gerade wer sich anfangs an wenig erinnert, profitiert meist am meisten von einem Tagebuch {S1}; "
              "eine leere erste Woche heißt also nicht, dass es bei dir nicht funktioniert."],
             []),
            ("Kann Hypnose helfen, sich an Träume zu erinnern?",
             ["Sie kann ein angenehmer Weg sein, den ersten Schritt zu machen: dich beim Zubettgehen zu "
              "entspannen und die Absicht klar zu setzen. Hypnotische Suggestionen zur Traumerinnerung werden in "
              "der klinischen Praxis eingesetzt, auch bei Menschen, die sich selten an Träume erinnern {S4}.",
              "Das ist klinische Erfahrung, keine kontrollierte Studie: Sieh Hypnose als angenehme Art, die "
              "Absicht zu setzen, nicht als belegten Zusatznutzen."],
             []),
        ],
        "faq": [
            ("Wie lange dauert es, bis man sich an Träume erinnert?",
             "Einen festen Zeitrahmen gibt es nicht. In der Tagebuchstudie stieg die Erinnerung über zwei Wochen "
             "täglicher Notizen bei Menschen, die sich an wenige oder einige Träume erinnerten {S1}. Wenn du dich "
             "schon an den meisten Morgen an deine Träume erinnerst, bringt ein Tagebuch vielleicht nicht mehr."),
            ("Ist es normal, sich nie an Träume zu erinnern?",
             "Das ist häufig und heißt nicht, dass du nicht träumst. Meist bedeutet es, dass wenig vom Traum die "
             "ersten Momente nach dem Aufwachen übersteht, und genau daran arbeiten die Morgenroutine und das "
             "Tagebuch."),
            ("Papier oder Handy?",
             "Was du mit dem geringsten Aufwand nutzt. Das Handy ist praktisch; schreib den Traum nur auf, bevor "
             "du Nachrichten oder News öffnest, denn alles, was deine Aufmerksamkeit auf den Tag lenkt, kann den "
             "Traum verdrängen."),
            ("Ist Traumerinnerung der erste Schritt zum Klartraum?",
             "Ja. Gute Traumerinnerung gehörte in der bisher größten Studie zu den Faktoren, die den Erfolg mit "
             "Klartraumtechniken vorhersagten {S7}. Siehe [Was ist ein Klartraum?](/de/ratgeber/was-ist-ein-klartraum/)"),
            ("Hat es Nachteile, sich an Träume zu erinnern?",
             "Keine bekannten. Das ist etwas anderes als Klartraumtraining, bei dem du nachts aufwachst und das "
             "[für manche Menschen Nachteile hat](/de/ratgeber/ist-klartraeumen-gefaehrlich/)."),
        ],
    }

    DE["guides"]["what_is_lucid"] = {
        "slug": "was-ist-ein-klartraum",
        "nav": "Was ist ein Klartraum?",
        "card": "Ich will Klarträumen ausprobieren: was es ist, wer es erlebt und welche Techniken belegt sind.",
        "title": "Was ist ein Klartraum, und kann man ihn lernen? | Onira",
        "desc": "Ein Klartraum heißt: Du weißt im Traum, dass du träumst. Wie häufig das ist, wie es sich "
                "anfühlt, welche Techniken belegt sind und was dich erwartet.",
        "h1": "Was ist ein Klartraum, und kann man Klarträumen lernen?",
        "lede": "Klarträumen einfach erklärt: was es ist, wie viele Menschen Klarträume haben und was die "
                "Forschung dazu sagt, wie man mehr davon haben kann.",
        "answer": "Ein Klartraum ist ein Traum, in dem du weißt, dass du träumst, während er noch weitergeht. "
                  "Etwa die Hälfte der Erwachsenen hatte schon mindestens einen, und etwa ein Viertel hat einen "
                  "pro Monat oder öfter {S14}. Viele können ihre Chancen durch Übung erhöhen; die am besten "
                  "untersuchte Technik, MILD, wird meist während eines kurzen nächtlichen Aufwachens geübt "
                  "{S6, S7}. Rechne mit Wochen statt Nächten, und ohne Garantie: Keine Technik wirkt bei allen "
                  "zuverlässig {S5}.",
        "level": "beginner",
        "parent": "dreams_hub",
        "children": LUCID_CHILDREN,
        "safety_box": True,
        "sources": sources("S14", "S6", "S7", "S5", "S13", "S19", "S9", "S12", "S11"),
        "cta": cta,
        "sections": [
            ("Wie es sich anfühlt",
             ["Meist verrät etwas Merkwürdiges den Traum: ein Ort, der keinen Sinn ergibt, eine Person, die nicht "
              "da sein könnte, ein Text, der sich beim zweiten Lesen ändert. Dann kommt die Erkenntnis: Das ist "
              "ein Traum. Manchmal, nicht immer, kannst du dann ein Stück weit mitbestimmen, was als Nächstes "
              "passiert {S14}; oft träumst du einfach bewusst weiter.",
              "Wer übt, berichtet auch von falschem Erwachen: Du träumst, dass du aufwachst, aufstehst und in den "
              "Tag startest, bevor du wirklich aufwachst."],
             []),
            ("Wofür Menschen Klarträume nutzen",
             ["Menschen nutzen Klarträume, um den Traum zu genießen, um eine Bewegung oder eine Fähigkeit zu üben "
              "oder um einer Idee nachzugehen {S13}. Dazu gibt es Forschung, aber sie steht noch am Anfang: Lies "
              "das als das, was Menschen mit Klarträumen machen, nicht als belegten Nutzen.",
              "Klarträumen wird auch als Behandlung von Albträumen untersucht, doch die Belege sind spärlich und "
              "widersprüchlich {S19}. Wiederkehrende Albträume brauchen ärztlichen oder schlafmedizinischen Rat, "
              "keine Technik aus dem Internet."],
             []),
            ("Wie man es lernt",
             ["Die meisten Techniken verbinden zwei Dinge: eine stärkere Gewohnheit, zu bemerken, dass du "
              "träumst, und einen Moment in der Nacht, in dem du wahrscheinlich träumst. Die wichtigsten, und was "
              "die Forschung jeweils dazu sagt:"],
             ["MILD (Mnemonic Induction of Lucid Dreams). Nach einem nächtlichen Aufwachen rufst du dir den "
              "Traum in Erinnerung, aus dem du gerade kommst, wiederholst eine Absicht wie „Wenn ich das nächste "
              "Mal träume, merke ich, dass ich träume“ und stellst dir vor, wieder in diesem Traum zu sein und zu "
              "erkennen, dass es einer ist. In einer Übersicht über die Studien des letzten Jahrzehnts schnitt "
              "MILD am besten ab {S6}.",
              "Wake back to bed (WBTB). Du wachst nach etwa fünf Stunden Schlaf auf, bleibst kurz wach und gehst "
              "dann wieder ins Bett, wo du MILD oder SSILD übst. Die Traumschlafphasen (REM-Schlaf) werden gegen "
              "Ende der Nacht länger, deshalb hilft dieser Zeitpunkt {S7}. Es kostet etwas Schlaf.",
              "SSILD (Senses Initiated Lucid Dream). Nach einem nächtlichen Aufwachen lenkst du deine "
              "Aufmerksamkeit in ein paar langsamen Durchgängen auf Sehen, Hören und Körperempfindungen und lässt "
              "dich dann in den Schlaf gleiten. In der größten Studie wirkte SSILD etwa so gut wie MILD {S7}.",
              "Realitätschecks. Mehrmals am Tag prüfen, ob du träumst, zum Beispiel indem du einen Text zweimal "
              "liest. Im Netz sehr beliebt und für sich allein mit am schwächsten {S7, S9}; als Teil einer "
              "kombinierten Praxis können sie helfen.",
              "Klangreize im Schlaf. Ein vor dem Schlafen gelernter Klang wird nachts leise abgespielt, damit du "
              "ihn im Traum wiedererkennst. In neuerer Laborforschung vielversprechend {S12}, aber noch "
              "experimentell."]),
            ("Hilft Hypnose?",
             ["Hypnose ist ein angenehmer Weg, dich zu entspannen, die Absicht zu setzen und sie einzuüben, also "
              "genau das, was MILD verlangt. Im einzigen strengen Labortest brachte zusätzliche Hypnose aber nicht "
              "mehr Klarträume als dieselbe Suggestion ohne Hypnose {S11}. Hypnose ist also eine angenehme Art, "
              "die Technik zu üben, keine Abkürzung, und Onira behauptet nichts anderes."],
             []),
            ("Was dich erwartet",
             ["Rechne mit Wochen der Übung, nicht mit einem Klartraum heute Nacht. Die größte Studie testete eine "
              "Woche Übung: In der Gruppe, die Realitätschecks, ein nächtliches Aufwachen und MILD kombinierte, "
              "wurden in der Übungswoche in 17,4 % der Nächte Klarträume berichtet, gegenüber 9,4 % in der Woche "
              "davor {S7}.",
              "In dieser Studie schnitten diejenigen am besten ab, die nach der Technik schnell wieder "
              "einschliefen, und ebenso die, die sich schon gut an ihre Träume erinnerten {S7}. Der nützlichste "
              "erste Schritt ist also oft der einfachste: "
              "[lernen, dich an deine Träume zu erinnern](/de/ratgeber/wie-man-sich-an-traeume-erinnert/)."],
             []),
        ],
        "faq": [
            ("Gibt es Klarträume wirklich?",
             "Ja. Sie werden in Schlaflaboren untersucht, wo sich ein Klartraum durch ein Signal bestätigen "
             "lässt, das die schlafende Person aus dem Traum heraus gibt {S12}, und es gibt eine eigene "
             "neurowissenschaftliche Fachliteratur dazu {S13}."),
            ("Kann jeder Klarträumen lernen?",
             "Viele können ihre Chancen durch Übung erhöhen, besonders mit guter Traumerinnerung und einer "
             "Technik wie MILD. Keine Technik wirkt bei allen zuverlässig {S5}; es ist eine Fähigkeit, die man "
             "übt, kein Ergebnis, das man erwarten kann."),
            ("Wie lange dauert es?",
             "Niemand kann einen verlässlichen Zeitrahmen nennen: Die größte Studie testete eine einzige Woche "
             "Übung {S7}, und die meisten Studien sind klein {S5}. Versprechen wie „Klartraum noch heute Nacht“ "
             "oder „in drei Nächten“ sind Marketing."),
            ("Muss ich nachts aufwachen?",
             "Nicht unbedingt, aber die am besten belegten Techniken werden während eines kurzen nächtlichen "
             "Aufwachens geübt {S7}. Das kostet Schlaf: Beschränke es auf zwei oder drei Nächte pro Woche und "
             "lass es ganz, wenn du gerade unter Schlafstörungen leidest."),
            ("Ist es gefährlich?",
             "Für die meisten Menschen scheinen Klarträume selbst harmlos zu sein. Gezieltes Training kostet "
             "Schlaf und ist nicht für jeden ratsam: siehe "
             "[Ist Klarträumen gefährlich?](/de/ratgeber/ist-klartraeumen-gefaehrlich/)"),
        ],
    }

    DE["guides"]["lucid_safe"] = {
        "slug": "ist-klartraeumen-gefaehrlich",
        "nav": "Ist Klarträumen gefährlich?",
        "card": "Ist es sicher? Wer Klarträume nicht trainieren sollte, Schlafparalyse und wann du aufhören "
                "solltest.",
        "title": "Ist Klarträumen gefährlich? Wer es lassen sollte | Onira",
        "desc": "Sich an Träume zu erinnern hat keinen bekannten Nachteil. Klartraumtraining kostet Schlaf: wer "
                "es lassen sollte, Schlafparalyse, wann aufhören.",
        "h1": "Ist Klarträumen gefährlich?",
        "lede": "Kurz gesagt: Sich an Träume zu erinnern ist für alle in Ordnung, Klarträume selbst scheinen für "
                "die meisten harmlos, und gezieltes Training dafür hat für manche echte Kosten.",
        "answer": "Sich an deine Träume zu erinnern hat keinen bekannten Nachteil, und Klarträumen selbst scheint "
                  "für die meisten Menschen harmlos zu sein. Gezieltes Training ist etwas anderes: Die üblichen "
                  "Techniken wecken dich nachts, was Schlaf kostet {S16}, und gezieltes Herbeiführen von "
                  "Klarträumen wurde bei manchen Menschen mit mehr Dissoziation in Verbindung gebracht {S17}. "
                  "Trainiere nicht, wenn du eine Psychose oder Phasen hattest, in denen schwer zu sagen war, was "
                  "real ist, wenn du nach einem traumatischen Erlebnis Albträume hast, gerade unter "
                  "Schlafstörungen leidest oder dir Schlafparalyse Angst macht.",
        "level": "beginner",
        "parent": "dreams_hub",
        "children": ["lucid_risks"],
        "sources": sources("S16", "S17", "S19", "S21"),
        "cta": cta,
        "sections": [
            ("Erinnern und Trainieren sind zwei verschiedene Dinge",
             ["Sich an Träume zu erinnern heißt, morgens aufmerksam zu sein und ein paar Zeilen aufzuschreiben. "
              "Ein Risiko wurde dabei nicht gefunden.",
              "Klartraumtraining bringt meist ein paar Mal pro Woche ein nächtliches Aufwachen mit sich und eine "
              "Übung, bevor du wieder einschläfst. Dort liegen die Kosten, und um sie geht es im Rest dieser "
              "Seite."],
             []),
            ("Was die Forschung sagt",
             ["Nächtliches Aufwachen zerstückelt den Schlaf, das ist sein Prinzip, und Schlafforscher haben "
              "gewarnt, dass über dem Interesse am Nutzen des Klarträumens diese Kosten übersehen wurden {S16}.",
              "In einer Studie, die Menschen zwei Monate lang begleitete, sagten gezielte Versuche, Klarträume "
              "herbeizuführen, einen Anstieg von Dissoziation (sich von sich selbst oder der Umgebung losgelöst "
              "fühlen) und Schizotypie (eine Neigung zu ungewöhnlichen Wahrnehmungen und Überzeugungen) voraus. "
              "Wie oft jemand Klarträume hatte, hing dagegen nicht mit psychischen Problemen zusammen {S17}. Das "
              "sind frühe Befunde, kein Urteil, aber sie reichen, um vorsichtig zu sein."],
             []),
            ("Wer Klarträume nicht trainieren sollte",
             ["Fang nicht mit Klartraumtraining an, oder hör damit auf, wenn du:"],
             ["eine Psychose hattest oder Phasen, in denen schwer zu sagen war, was real ist (Dissoziation, "
              "Derealisation), oder deswegen in Behandlung bist;",
              "Albträume hast, die mit einem traumatischen Erlebnis zusammenhängen (posttraumatische Albträume): "
              "Sie gehören in fachliche Hände, und Klartraumtherapie gegen Albträume ist noch experimentell {S19};",
              "gerade unter Schlafstörungen leidest oder deswegen das Schlaf-Programm von Onira machst: "
              "Nächtliches Aufwachen arbeitet gegen das, was du wieder aufbauen willst;",
              "häufig Schlafparalysen hast, die dir Angst machen;",
              "in Nachtschicht arbeitest oder am Morgen nach einem nächtlichen Aufwachen früh Auto fahren oder "
              "voll wach sein musst."]),
            ("Schlafparalyse, ganz ruhig erklärt",
             ["Bei einer Schlafparalyse wacht dein Geist auf, während dein Körper noch in der Reglosigkeit des "
              "Traumschlafs steckt, manchmal mit lebhaften und beängstigenden Bildern. Sie hängt mit Klarträumen "
              "zusammen: Wer von dem einen mehr berichtet, berichtet meist auch von dem anderen mehr {S21}. Sie "
              "geht von selbst vorbei, und es kann helfen, dich auf eine kleine Bewegung zu konzentrieren, einen "
              "Finger oder einen Zeh, oder auf ein Geräusch im Raum.",
              "Dieser letzte Rat ist gängige Praxis, kein Studienergebnis. Wenn die Episoden häufig sind oder dir "
              "Angst machen, sprich mit einer Ärztin oder einem Arzt."],
             []),
            ("Wann du aufhören solltest",
             ["Hör auf und sprich mit einer Fachperson, wenn sich Träume kaum noch vom Wachleben unterscheiden "
              "lassen, wenn dein Schlaf schlechter wird oder wenn dich die Übung ängstlich macht. Aufhören ist "
              "einfach: Lass das nächtliche Aufwachen weg, und behalte das Traumtagebuch am Morgen, wenn es dir "
              "Freude macht.",
              "Diese Vorsichtsregeln stammen aus der Forschung, sie sind keine medizinischen Kriterien; frag im "
              "Zweifel deine Ärztin oder deinen Arzt. Und Substanzen, die verkauft werden, um Klarträume "
              "auszulösen, sind ein medizinisches Thema: Sprich mit einer Ärztin oder einem Arzt; Onira bietet so "
              "etwas nicht an."],
             []),
        ],
        "faq": [
            ("Ist Klarträumen schlecht für den Schlaf?",
             "Von Klarträumen selbst ist nicht bekannt, dass sie dem Schlaf schaden. Trainingsmethoden, die dich "
             "nachts wecken, kosten aber Schlaf {S16}: Beschränke sie auf zwei oder drei Nächte pro Woche, und "
             "nie vor einem Tag, an dem du früh Auto fahren oder voll wach sein musst."),
            ("Kann Klarträumen Schlafparalyse auslösen?",
             "Beides hängt zusammen: Wer von dem einen mehr berichtet, berichtet meist auch von dem anderen mehr "
             "{S21}. Ein Zusammenhang beweist nicht, dass das eine das andere verursacht, aber wenn dir "
             "Schlafparalyse Angst macht, ist das ein guter Grund, nicht zu trainieren."),
            ("Ist es sicher, sich an Träume zu erinnern?",
             "Ja. Es wurde kein Nachteil darin gefunden, auf seine Träume zu achten und sie aufzuschreiben. Die "
             "Vorsichtsregeln auf dieser Seite betreffen das Klartraumtraining."),
            ("Kann Klarträumen bei Albträumen helfen?",
             "Das wird untersucht, aber die Belege sind spärlich und widersprüchlich {S19}. Wiederkehrende "
             "Albträume, besonders nach einem traumatischen Erlebnis, brauchen ärztlichen oder "
             "schlafmedizinischen Rat."),
            ("Und Nahrungsergänzungsmittel für Klarträume?",
             "Substanzen sind ein medizinisches Thema. Sprich mit einer Ärztin oder einem Arzt; Onira bietet so "
             "etwas nicht an."),
        ],
    }
    _adv_de.add(DE, sources, cta)
