# -*- coding: utf-8 -*-
"""Advanced dreams guides (#68) in Spanish: dream journal, MILD, WBTB, SSILD, reality checks, hypnosis and lucid
dreams, sound cues (TLR) and the risk studies. Translated from the English and French pages in content.py, with the
vocabulary of the Spanish beginner pages in content_dreams_i18n.py. Wording rules as in content.py: lucid dreams are
only trained, never promised, and hypnosis is never said to make them more likely than the same technique without it.
`add()` takes the ES dict, the sources() helper and the Spanish dreams call-to-action."""


def add(ES, sources, cta):
    ES["guides"]["dream_journal"] = {
        "slug": "diario-de-suenos-metodo",
        "nav": "El diario de sueños",
        "card": "El diario de sueños a fondo: cómo llevar uno que dure y qué encontraron los estudios.",
        "title": "Diario de sueños: método y evidencia | Onira",
        "desc": "Cómo llevar un diario de sueños que funcione: qué escribir, cuándo, papel o teléfono, y qué "
                "encontraron los estudios sobre el recuerdo. Con fuentes.",
        "h1": "El diario de sueños: método y evidencia",
        "lede": "El diario de sueños es la herramienta más sencilla de la investigación sobre los sueños, y la "
                "que tiene los resultados más claros. Esta página explica cómo llevarlo, qué encontraron los "
                "estudios y dónde se detienen sus conclusiones.",
        "answer": "Ten una libreta o una nota en el teléfono al alcance de la cama, y escribe cada mañana antes "
                  "de levantarte: primero los detalles (imágenes, lugares, personas, sensaciones), luego la "
                  "historia y luego un título corto. Las mañanas en blanco, escribe «ningún sueño». En un "
                  "estudio con 285 personas, dos semanas de diario aumentaron el recuerdo en quienes recordaban "
                  "pocos o algunos de sus sueños, aunque no en quienes ya recordaban muchos {S1}.",
        "level": "advanced",
        "parent": "remember_dreams",
        "sources": sources("S1", "S2", "S3", "S7"),
        "cta": cta,
        "sections": [
            ("Por qué funciona un diario",
             ["Todo el mundo sueña; lo que cambia es cuánto del sueño sobrevive al despertar. El recuerdo "
              "depende sobre todo de la atención a los sueños y de lo que ocurre en los primeros segundos "
              "después de despertar. Un diario actúa sobre las dos cosas: le da a la mañana una primera tarea "
              "fija, y le dice a tu mente, noche tras noche, que los sueños merecen guardarse.",
              "La atención por sí sola ya hace algo. En estudios más antiguos, el simple hecho de animar a las "
              "personas a recordar sus sueños bastaba para aumentar el recuerdo {S3}. Escribir cada mañana "
              "convierte ese ánimo en un hábito, y ese hábito es lo que midieron los estudios con diarios "
              "{S1, S2}."],
             []),
            ("Método",
             ["Los pasos de abajo son la práctica habitual de la investigación sobre el recuerdo de los sueños "
              "y de quienes llevan un diario desde hace años. No se han probado uno por uno en un ensayo; cada "
              "uno se deduce de por qué se borran los sueños."],
             ["Prepáralo la noche anterior. La libreta abierta con un bolígrafo encima, o la app de notas lista "
              "en el teléfono, al alcance sin levantarte. Al acomodarte, dite una vez, sencillamente, que "
              "recordarás tus sueños.",
              "Al despertar, no te muevas. Ojos cerrados, cuerpo quieto, deja que vuelva la última imagen y "
              "síguela hacia atrás: qué venía antes, y antes de eso.",
              "Escribe primero, antes que nada. Antes del baño, antes de un solo mensaje. El mismo momento "
              "cada mañana lo vuelve automático.",
              "Los detalles antes que la historia. Apunta las imágenes, los lugares, las personas, los colores, "
              "las palabras que oíste y la sensación del sueño. Al principio tienes fragmentos, y escribirlos "
              "suele traer de vuelta la historia.",
              "Luego la historia, en presente: «Estoy en un tren, la estación no tiene nombre.» Escribir como si "
              "todavía estuviera ocurriendo te hace describir la escena en lugar de resumirla.",
              "Ponle una fecha, un título corto y algunas etiquetas: lugares, personas, ambientes, todo lo que "
              "se repite. El título te permite volver a encontrar un sueño; las etiquetas muestran patrones a "
              "lo largo de las semanas.",
              "Las mañanas en blanco, escribe «ningún sueño» y la fecha de todos modos, quizá con cómo has "
              "dormido. Mantiene el hábito y la atención, que es en lo que se basa el efecto del diario."]),
            ("Etiquetas y señales oníricas",
             ["Al cabo de unas semanas, lee tus etiquetas. Puede que encuentres lugares, personas o situaciones "
              "que se repiten: el antiguo colegio, una casa con demasiadas habitaciones, un teléfono que no "
              "consigue marcar. A estos elementos recurrentes se les suele llamar señales oníricas.",
              "Importan si te interesa el sueño lúcido. La técnica mejor estudiada, la "
              "[MILD](/es/guias/tecnica-mild-suenos-lucidos/), te pide imaginarte de vuelta en un sueño, "
              "notando algo raro; tus propias señales oníricas son las candidatas evidentes. Y recordar bien "
              "los sueños fue uno de los factores que predecían el éxito con las técnicas de sueño lúcido en "
              "el estudio más grande hasta la fecha {S7}. Un diario no es en sí una técnica de sueño lúcido, "
              "pero es donde suele empezar ese camino."],
             []),
            ("Papel, teléfono o voz",
             ["El papel tiene una ventaja: no hay pantalla, así que nada más compite por tu atención en el "
              "primer minuto. El teléfono siempre está a mano, pero las notificaciones son justo lo que lleva "
              "tu mente al día y empuja fuera el sueño; si lo usas, abre la nota antes que nada.",
              "Dictar funciona bien cuando todavía estás medio dormido: graba una nota de voz con las palabras "
              "clave y la historia, y pásala a limpio más tarde. Elijas lo que elijas, usa la misma herramienta "
              "y el mismo momento cada mañana, para que la rutina no pida ninguna decisión."],
             []),
            ("Mantenerlo privado",
             ["Un diario de sueños es íntimo. En los sueños aparecen a menudo personas que conoces, escenas "
              "embarazosas, violencia, la muerte o caídas; es material onírico corriente, no una señal de que "
              "algo vaya mal. Guarda el diario donde solo tú lo leas, y si tu app de notas se sincroniza en "
              "internet, ten claro adónde va.",
              "No le debes una interpretación a nadie. Los sueños no son predicciones ni mensajes, y ningún "
              "diccionario de sueños puede decirte qué significan los tuyos. Si quieres, añade una línea sobre "
              "lo que un sueño te recordó; eso lo juzgas tú."],
             []),
            ("Evidencia",
             ["El estudio principal comparaba cuestionarios y diarios como formas de medir el recuerdo de los "
              "sueños. Entre sus resultados: en 285 participantes, llevar un diario de sueños durante dos "
              "semanas aumentó el recuerdo en las personas que recordaban pocos o algunos de sus sueños. En las "
              "que ya recordaban muchos, el diario no lo aumentó {S1}.",
              "Un estudio más reciente sobre la misma cuestión encontró el mismo «efecto diario» a lo largo de "
              "cuatro semanas. También observó que el efecto tiende a diluirse después de la primera semana, "
              "cuando baja la motivación {S2}.",
              "Estudios más antiguos mostraron que el simple ánimo aumentaba el recuerdo (Halliday, 1992; "
              "Redfering y Keller, 1974). Los conocemos a través de una revisión posterior, no de los artículos "
              "originales {S3}."],
             []),
            ("Límites",
             ["Los estudios con diarios duraron de dos a cuatro semanas {S1, S2}; nadie ha medido lo que hace un "
              "diario a lo largo de un año. El recuerdo en estos estudios es lo que cuentan las personas, ya que "
              "un sueño olvidado no puede contarse directamente. Quien ya recuerda la mayoría de sus sueños no "
              "debería esperar que el diario añada más {S1}. Y los estudios sobre el ánimo son antiguos y los "
              "conocemos de segunda mano {S3}.",
              "Nada de esto hace el diario menos útil. Significa que su efecto demostrado es modesto y concreto: "
              "más sueños recordados, sobre todo en quienes recuerdan pocos, siempre que sigan escribiendo "
              "pasada la primera semana."],
             []),
        ],
        "faq": [
            ("¿Qué extensión debe tener una entrada?",
             "Lo que haga falta para anotar el sueño, y no más. Una palabra clave es una entrada válida en una "
             "mañana con prisa. Lo que importa es escribir cada día, no escribir bien."),
            ("¿Debo escribir en mitad de la noche?",
             "Si te despiertas de forma natural tras un sueño, una palabra clave a oscuras basta para traerlo de "
             "vuelta por la mañana. No necesitas despertarte a propósito para llevar un diario; los despertares "
             "nocturnos deliberados son cosa del entrenamiento de los sueños lúcidos, que resta sueño."),
            ("Ya recuerdo mis sueños casi todas las mañanas. ¿Merece la pena?",
             "El diario no aumentó el recuerdo en quienes ya recordaban mucho {S1}. Aun así puede merecer la "
             "pena por otras razones: encontrar patrones y señales oníricas, o prepararte para practicar el "
             "sueño lúcido."),
            ("Mi motivación bajó al cabo de una semana. ¿Es normal?",
             "Sí, y la investigación también lo vio: el efecto tiende a diluirse cuando la motivación baja "
             "después de la primera semana {S2}. Haz la tarea más pequeña en lugar de dejarla: una línea, o una "
             "palabra, cada mañana."),
            ("¿Qué significan mis sueños?",
             "Onira no interpreta los sueños ni usa diccionarios de sueños. Los sueños no son predicciones ni "
             "mensajes. Si un sueño vuelve una y otra vez, o si las pesadillas alteran tu descanso, habla con un "
             "médico o con un especialista del sueño."),
        ],
    }

    ES["guides"]["mild"] = {
        "slug": "tecnica-mild-suenos-lucidos",
        "nav": "La MILD, paso a paso",
        "card": "La MILD, la técnica de sueño lúcido mejor estudiada: los cuatro pasos, cuándo hacerlos y la "
                "evidencia.",
        "title": "Técnica MILD para sueños lúcidos, paso a paso | Onira",
        "desc": "La MILD, la técnica de sueño lúcido mejor estudiada: los cuatro pasos, cuándo practicarlos, "
                "errores frecuentes y qué dicen los estudios. Con fuentes.",
        "h1": "La MILD, paso a paso: la técnica de sueño lúcido mejor estudiada",
        "lede": "MILD significa inducción mnemónica de sueños lúcidos (Mnemonic Induction of Lucid Dreams): "
                "entrenas tu memoria para darte cuenta, la próxima vez, de que estás soñando. Es la técnica con "
                "más respaldo en la investigación reciente, y es más sencilla de lo que sugiere su nombre.",
        "answer": "Durante un breve despertar nocturno, normalmente tras unas cinco horas de sueño: recuerda el "
                  "sueño que acabas de dejar, repite una intención como «la próxima vez que sueñe, recordaré que "
                  "estoy soñando», imagínate de vuelta en ese sueño dándote cuenta de que lo es, y duérmete "
                  "manteniendo la intención. La MILD fue la que mejor salió en una revisión de los estudios de la "
                  "última década {S6}, pero es un entrenamiento, nunca una garantía: ninguna técnica funciona de "
                  "forma fiable para todo el mundo {S5}.",
        "level": "advanced",
        "parent": "what_is_lucid",
        "safety_box": True,
        "sources": sources("S5", "S6", "S7", "S9", "S11"),
        "cta": cta,
        "sections": [
            ("Qué es la MILD",
             ["«Mnemónico» quiere decir «relacionado con la memoria». La MILD trabaja con el tipo de memoria que "
              "usas para acordarte de hacer algo más tarde, como echar una carta al volver a casa: ensayas el "
              "momento que quieres notar, para que te venga a la mente cuando llegue. Aquí, el momento es el "
              "próximo sueño, y lo que quieres notar es que es un sueño.",
              "Se practica durante un despertar nocturno, normalmente tras unas cinco horas de sueño {S7}. Ese "
              "momento, llamado [despertar y volver a la cama](/es/guias/tecnica-wbtb-despertar-y-volver-a-dormir/), "
              "es donde se obtuvieron los mejores resultados de la investigación."],
             []),
            ("Método",
             ["Los cuatro pasos, tal como se practicaron en los estudios {S7}, con lo que te pide cada uno:"],
             ["Recuerda con detalle el sueño del que acabas de despertar. Quédate quieto, con los ojos cerrados, "
              "y recórrelo: lugares, personas, lo que pasó, cómo se sentía. Si no vuelve nada, usa un sueño "
              "reciente de tu [diario](/es/guias/diario-de-suenos-metodo/).",
              "Repite la intención: «La próxima vez que sueñe, recordaré que estoy soñando.» Dila en silencio, "
              "despacio, y piénsala de verdad cada vez; puedes usar tus propias palabras mientras el sentido "
              "sea el mismo.",
              "Imagínate de vuelta en ese sueño, notando algo raro y dándote cuenta de que es un sueño. Elige el "
              "detalle que no tenía sentido (un lugar, una persona, un texto que cambiaba) y vete deteniéndote "
              "ante él y pensando: esto es un sueño. Luego imagina con calma lo que harías: mirar alrededor, "
              "dejar que el sueño continúe.",
              "Duérmete manteniendo la intención. No la fuerces ni sigas recitándola; deja que sea lo último que "
              "tengas en mente al quedarte dormido."]),
            ("Cuándo y cuánto tiempo",
             ["Al final de la noche, las fases de sueño en las que se sueña (REM) son más largas, y un breve "
              "despertar deja la mente más alerta al volver a entrar en ellas {S7, S9}. Por eso la MILD suele "
              "practicarse tras unas cinco horas de sueño, durante un breve despertar, y no al acostarse.",
              "Que ese despertar sea corto. En el estudio más grande, dormirse rápido después de la técnica fue "
              "uno de los factores que predecían el éxito: los participantes que terminaron la MILD y se "
              "durmieron en menos de cinco minutos contaron un sueño lúcido en el 45,8 % de esas noches {S7}. "
              "Es una cifra condicional, sobre las noches en que la gente se durmió rápido, no una tasa de éxito "
              "global.",
              "Los pasos en sí llevan unos minutos. Como el despertar nocturno resta sueño, limita la práctica a "
              "dos o tres noches por semana, y lee la nota de seguridad de abajo antes de empezar."],
             []),
            ("Errores frecuentes",
             ["Quedarte despierto demasiado tiempo. Los despertares largos hacen más difícil dormirse rápido, y "
              "dormirse rápido iba de la mano del éxito {S7}.",
              "Saltarte el paso del recuerdo. Recordar bien los sueños también predecía el éxito {S7}; el primer "
              "paso es lo que da material al ensayo.",
              "Recitar la frase de forma mecánica. La intención funciona como una decisión, no como una fórmula; "
              "unas pocas veces con atención valen más que muchas sin ella.",
              "Practicar todas las noches. Resta sueño, y las noches de mal descanso no ayudan a nadie.",
              "Esperar resultados en pocas noches. Los estudios probaron una semana de práctica {S7} y ninguna "
              "técnica funciona de forma fiable para todo el mundo {S5}. Piensa en semanas, y cuéntalo como "
              "entrenamiento incluso las noches en que no pasa nada."],
             []),
            ("Evidencia",
             ["Una revisión sistemática de 2012 reunió 35 estudios sobre la inducción de sueños lúcidos. La "
              "mayoría eran de baja calidad metodológica, y ninguna técnica inducía sueños lúcidos de forma "
              "fiable y constante; algunas eran prometedoras {S5}.",
              "Un estudio australiano con 169 personas encontró que las pruebas de realidad, despertar y volver "
              "a la cama y la MILD, juntas, aumentaban los sueños lúcidos, y que las pruebas de realidad solas "
              "eran las menos eficaces {S9}.",
              "El International Lucid Dream Induction Study (ILDIS, 355 participantes) siguió una semana de "
              "referencia y luego una semana de práctica. La MILD y la SSILD fueron igual de eficaces, y un "
              "híbrido de las dos no añadió nada. En el grupo que combinó pruebas de realidad, despertar y "
              "volver a la cama y MILD, se registraron sueños lúcidos en el 17,4 % de las noches de la semana "
              "de práctica, frente al 9,4 % de la semana de referencia. Dormirse rápido después de la técnica y "
              "recordar bien los sueños predecían el éxito {S7}.",
              "Una revisión sistemática de 2023 sobre 19 estudios más recientes, que cubrían 14 técnicas, "
              "encontró que la MILD era la más eficaz {S6}."],
             []),
            ("Límites",
             ["Los estudios más sólidos probaron una sola semana de práctica {S7}, así que nadie puede decir "
              "cómo cambian los resultados a lo largo de meses. Los sueños lúcidos los contaban los propios "
              "participantes, sin verificación en laboratorio. En el grupo combinado, la MILD se practicaba junto "
              "con pruebas de realidad y un despertar nocturno, así que su parte exacta en el resultado no puede "
              "separarse. La cifra del 45,8 % describe una parte de las noches, no lo que cabe esperar una noche "
              "cualquiera {S7}. Y el panorama general sigue en pie: ninguna técnica funciona de forma fiable "
              "para todo el mundo {S5}."],
             []),
            ("Dónde encaja la hipnosis",
             ["Los pasos dos y tres son una intención y un ensayo mental, justo lo que una sesión de hipnosis "
              "ofrece de forma natural, y una sesión que termina dejándote dormir encaja con el último paso. Eso "
              "hace de la hipnosis una forma cómoda de practicar la MILD.",
              "No hace la MILD más eficaz. En la única prueba de laboratorio rigurosa, añadir hipnosis no produjo "
              "más sueños lúcidos que la misma sugestión sin ella {S11}. Los detalles están en "
              "[hipnosis y sueños lúcidos](/es/guias/hipnosis-y-suenos-lucidos/)."],
             []),
        ],
        "faq": [
            ("¿Puedo hacer la MILD al acostarme en lugar de despertarme de noche?",
             "Puedes, pero los estudios con mejores resultados la practicaban durante un despertar nocturno, "
             "tras unas cinco horas de sueño {S7, S9}. Al acostarte, la siguiente fase en la que se sueña está "
             "más lejos y es más corta."),
            ("¿Tengo que usar la frase exacta?",
             "No. «La próxima vez que sueñe, recordaré que estoy soñando» es la fórmula clásica; cualquier frase "
             "corta con tus propias palabras y el mismo sentido sirve. Usa la misma de una noche a otra."),
            ("¿Cuánto tarda la MILD en funcionar?",
             "Nadie puede dar un plazo fiable. El estudio más grande probó una semana de práctica {S7}, y ninguna "
             "técnica funciona de forma fiable para todo el mundo {S5}. Tómalo como una habilidad que entrenas "
             "durante semanas."),
            ("¿MILD o SSILD?",
             "En el estudio más grande fueron igual de eficaces, y combinarlas no añadió nada {S7}. Elige la que "
             "te vaya mejor: la MILD si te gusta una intención clara, la "
             "[SSILD](/es/guias/tecnica-ssild/) si prefieres simplemente seguir tus sentidos."),
            ("¿Necesito además pruebas de realidad?",
             "Por sí solas fueron la técnica menos eficaz {S9}. Formaban parte de la práctica combinada de los "
             "estudios, así que pueden ayudar junto a la MILD, pero no son lo esencial. Mira "
             "[¿funcionan las pruebas de realidad?](/es/guias/funcionan-las-pruebas-de-realidad/)"),
        ],
    }

    ES["guides"]["wbtb"] = {
        "slug": "tecnica-wbtb-despertar-y-volver-a-dormir",
        "nav": "Despertar y volver a la cama (WBTB)",
        "card": "Despertar y volver a la cama: cuándo poner la alarma, cuánto rato quedarte despierto, qué hacer "
                "y lo que cuesta.",
        "title": "Técnica WBTB: cuándo despertar y qué cuesta | Onira",
        "desc": "Despertar y volver a la cama (WBTB) para sueños lúcidos: cuándo despertarte, cuánto rato quedarte "
                "despierto, qué hacer y lo que resta al sueño.",
        "h1": "Despertar y volver a la cama (WBTB): momento, método y coste",
        "lede": "Despertar y volver a la cama es menos una técnica que un momento de la noche: un breve despertar "
                "al final de la noche en el que se practica la MILD o la SSILD. Forma parte de lo que dio los "
                "mejores resultados en la investigación, y es también lo que resta sueño.",
        "answer": "Pon una alarma suave unas cinco horas después de dormirte, quédate despierto solo un rato "
                  "breve, practica la MILD o la SSILD y vuelve a dormirte rápido: en el estudio más grande, "
                  "dormirse rápido después de la técnica predecía el éxito {S7}. Fragmenta el sueño por definición "
                  "{S16}, así que limítalo a dos o tres noches por semana, y no lo hagas si estás pasando por un "
                  "insomnio ni antes de un día en que debas conducir temprano o estar plenamente alerta.",
        "level": "advanced",
        "parent": "what_is_lucid",
        "safety_box": True,
        "sources": sources("S7", "S9", "S16", "S17"),
        "cta": cta,
        "sections": [
            ("Por qué despertarse de noche",
             ["El sueño llega en ciclos, y las fases de sueño en las que se sueña (REM) son más largas al final "
              "de la noche. Un breve despertar en ese momento deja la mente más alerta al volver a entrar en el "
              "sueño en el que se sueña {S7, S9}. Despertar y volver a la cama aprovecha las dos cosas: te "
              "despiertas cuando los sueños largos están cerca, y vuelves a entrar con la mente más despejada.",
              "Rara vez se usa sola. Es el momento en el que se practican las técnicas con mejor evidencia, la "
              "[MILD](/es/guias/tecnica-mild-suenos-lucidos/) y la [SSILD](/es/guias/tecnica-ssild/) "
              "{S7, S9}."],
             []),
            ("Método",
             [],
             ["Elige la noche. No antes de un día en que debas conducir temprano o estar plenamente alerta, no "
              "si trabajas de noche, no durante una temporada de insomnio, y no más de dos o tres noches por "
              "semana.",
              "Pon una alarma unas cinco horas después de dormirte, no a una hora fija del reloj. Elige un sonido "
              "suave a volumen bajo, colocado donde puedas apagarlo sin levantarte.",
              "Al despertar, recuerda el sueño en el que estabas y anota unas palabras en tu "
              "[diario](/es/guias/diario-de-suenos-metodo/), con poca luz.",
              "Quédate despierto solo un rato breve. Mantén la luz baja y no mires mensajes ni noticias; el "
              "objetivo es una mente despejada, no empezar el día.",
              "Túmbate y practica la MILD o la SSILD, unos minutos como mucho.",
              "Déjate dormir. Si el sueño no llega, deja la práctica por esa noche y simplemente descansa; una "
              "noche de sueño perdida es peor resultado que no tener un sueño lúcido."]),
            ("Cuánto rato quedarte despierto",
             ["Poco. Los estudios en los que nos basamos describen el momento del despertar, unas cinco horas "
              "después de dormirse, y encontraron que dormirse rápido después de la técnica iba de la mano del "
              "éxito: en el estudio más grande, los participantes que terminaron la MILD y se durmieron en menos "
              "de cinco minutos contaron un sueño lúcido en el 45,8 % de esas noches {S7}. Esa cifra es "
              "condicional, solo sobre esas noches, no una tasa de éxito global.",
              "No hemos encontrado evidencia de que quedarse mucho tiempo despierto ayude, y un despertar largo "
              "resta más sueño y hace más difícil volver a dormirse."],
             []),
            ("Lo que cuesta",
             ["Despertar y volver a la cama interrumpe el sueño por definición. Algunos investigadores del sueño "
              "han advertido que la atención prestada a los beneficios del sueño lúcido ha dejado de lado los "
              "riesgos de inducirlo a propósito con frecuencia, empezando por la alteración del sueño {S16}.",
              "Hay un segundo coste, menos evidente. En un estudio que siguió a un grupo de personas durante dos "
              "meses, los intentos deliberados de inducir sueños lúcidos predecían un aumento de los síntomas de "
              "disociación y de esquizotipia, mientras que la frecuencia de los sueños lúcidos no estaba ligada "
              "en sí a problemas psicológicos {S17}. Son resultados preliminares, pero son una razón para que la "
              "práctica sea ocasional.",
              "De ahí nuestra prudencia: dos o tres noches por semana como máximo, nunca durante un insomnio, "
              "nunca antes de conducir temprano o de un día en que debas estar plenamente alerta. El panorama "
              "completo está en "
              "[los riesgos de los sueños lúcidos](/es/guias/riesgos-de-los-suenos-lucidos-estudios/)."],
             []),
            ("Evidencia",
             ["Un estudio australiano con 169 personas encontró que las pruebas de realidad, despertar y volver "
              "a la cama y la MILD, juntas, aumentaban los sueños lúcidos; las pruebas de realidad solas eran "
              "las menos eficaces {S9}.",
              "En el International Lucid Dream Induction Study (355 participantes, una semana de referencia y "
              "luego una semana de práctica), el grupo que combinó pruebas de realidad, despertar y volver a la "
              "cama y MILD registró sueños lúcidos en el 17,4 % de las noches de la semana de práctica, frente al "
              "9,4 % de la semana de referencia {S7}."],
             []),
            ("Límites",
             ["En estos estudios, despertar y volver a la cama siempre va combinado con otra técnica, así que su "
              "efecto propio no puede separarse {S7, S9}. La práctica duró una semana {S7}. Los sueños lúcidos "
              "los contaban los propios participantes. Y «unas cinco horas» es una cifra típica, no ajustada a "
              "tus noches: si sueles despertarte de un sueño a otra hora, ese puede ser tu momento."],
             []),
        ],
        "faq": [
            ("¿Qué significa WBTB?",
             "Son las siglas de Wake Back To Bed, en español «despertar y volver a la cama»: te despiertas "
             "al final de la noche, sigues despierto un rato breve y vuelves a dormirte practicando una "
             "técnica de sueño lúcido."),
            ("¿A qué hora pongo la alarma?",
             "Cuenta unas cinco horas desde el momento en que te duermes, no una hora fija del reloj. Si te "
             "duermes a las 11 de la noche, son más o menos las 4 de la madrugada."),
            ("¿Puedo hacerlo todas las noches?",
             "No lo aconsejamos. Fragmenta el sueño por definición {S16}; limítalo a dos o tres noches por semana, "
             "y para si tu descanso o tus días empeoran."),
            ("¿Y si no consigo volver a dormirme?",
             "Deja la práctica por esa noche y descansa. Si te pasa a menudo, despertar y volver a la cama no es "
             "para ti en este momento, y si estás pasando por un insomnio, no lo hagas en absoluto."),
            ("¿Tengo que despertarme de noche para tener sueños lúcidos?",
             "No. Algunas personas tienen sueños lúcidos sin ninguna práctica. Pero los mejores resultados de la "
             "investigación vinieron de técnicas practicadas durante un despertar nocturno {S7, S9}."),
            ("¿Puedo usar el teléfono mientras estoy despierto?",
             "Solo para apagar la alarma o anotar tu sueño. Los mensajes y las noticias llevan la mente hacia el "
             "día, justo lo contrario de lo que buscas antes de volver a dormirte."),
        ],
    }

    ES["guides"]["ssild"] = {
        "slug": "tecnica-ssild",
        "nav": "SSILD: la técnica de los sentidos",
        "card": "La SSILD, la técnica de los sentidos: los pasos, por qué encaja con un audio guiado y qué dice "
                "la evidencia.",
        "title": "Técnica SSILD: pasos y evidencia | Onira",
        "desc": "La SSILD, la técnica de sueño lúcido por los sentidos: los pasos (vista, oído, tacto), cuándo "
                "practicarla y cómo se comparó con la MILD en los estudios.",
        "h1": "SSILD: la técnica de los sentidos para el sueño lúcido",
        "lede": "La SSILD (Senses Initiated Lucid Dream, sueño lúcido iniciado por los sentidos) no pide ninguna "
                "frase que repetir ni ninguna escena que imaginar: solo una atención que recorre despacio tus "
                "sentidos, tras un despertar nocturno. En el estudio más grande hasta la fecha, funcionó tan bien "
                "como la MILD.",
        "answer": "Tras un breve despertar nocturno, túmbate cómodamente y lleva la atención por la vista (la "
                  "oscuridad tras los párpados cerrados), el oído (los sonidos a tu alrededor) y el tacto (las "
                  "sensaciones del cuerpo): unos cuantos ciclos rápidos, luego varios lentos, y después para y "
                  "déjate dormir. En el estudio más grande, la SSILD fue más o menos igual de eficaz que la MILD "
                  "{S7}; una revisión posterior la considera una candidata prometedora que todavía necesita "
                  "replicarse {S6}. Es un entrenamiento, nunca una garantía.",
        "level": "advanced",
        "parent": "what_is_lucid",
        "safety_box": True,
        "sources": sources("S7", "S6", "S5"),
        "cta": cta,
        "sections": [
            ("Qué es la SSILD",
             ["La SSILD no salió de un laboratorio. Se difundió entre practicantes en internet, y los "
              "investigadores la probaron después, junto a la MILD, en el International Lucid Dream Induction "
              "Study {S7}.",
              "Donde la MILD trabaja con una intención y una escena imaginada, la SSILD trabaja solo con la "
              "atención. No intentas ver, oír ni sentir nada especial; solo notas lo que ya está ahí, un sentido "
              "tras otro, y luego te sueltas. No hay frase que recordar, ni respiración que controlar, ni nada "
              "que hacer bien."],
             []),
            ("Método",
             ["Practícala durante un "
              "[despertar nocturno](/es/guias/tecnica-wbtb-despertar-y-volver-a-dormir/), tras unas cinco horas "
              "de sueño, como en los estudios {S7}."],
             ["Acomódate en la postura en la que sueles dormir, con los ojos cerrados.",
              "Vista: lleva la atención a la oscuridad tras los párpados. No busques imágenes; simplemente nota "
              "lo que hay, aunque solo sea oscuridad.",
              "Oído: lleva la atención a los sonidos, en la habitación, fuera, en tu propio cuerpo. Solo "
              "nótalos, sin ponerles nombre ni juzgarlos.",
              "Tacto: lleva la atención al cuerpo, su peso sobre el colchón, la manta, el calor, un hormigueo, "
              "cualquier sensación.",
              "Haz primero unos cuantos ciclos rápidos: unos segundos en cada sentido, y luego el siguiente.",
              "Después, varios ciclos lentos: quédate más tiempo en cada sentido, sin prisa.",
              "Suéltate. Deja los ciclos y duérmete como lo harías normalmente, sin intentar retener nada."]),
            ("Lo que puedes notar",
             ["Al ir quedándote dormido, puede que veas imágenes o sientas sensaciones del adormecimiento: las "
              "imágenes hipnagógicas que la mayoría de la gente conoce del borde del sueño. Son normales. "
              "Déjalas estar, sin perseguirlas.",
              "No te preocupes por contar los ciclos con exactitud ni por hacerlos a la perfección. Si te "
              "duermes en mitad de un ciclo, está bien: dormirse rápido después de la técnica iba de la mano del "
              "éxito en el estudio más grande {S7}."],
             []),
            ("Por qué encaja con un audio guiado",
             ["La SSILD es la técnica más fácil de seguir con un narrador. La voz marca el ritmo de los ciclos, "
              "así que no tienes nada que contar ni que recordar, y puede ir más despacio a medida que los "
              "ciclos se alargan, y luego callarse cuando llega el momento de soltarse.",
              "Además no necesita ninguna indicación sobre la respiración, lo que la hace adecuada para quienes "
              "notan que prestar atención a la respiración les pone en tensión."],
             []),
            ("Evidencia",
             ["El International Lucid Dream Induction Study tuvo 355 participantes, una semana de referencia y "
              "luego una semana de práctica. La MILD y la SSILD fueron igual de eficaces, y un híbrido de las "
              "dos no añadió nada. Dormirse rápido después de la técnica y recordar bien los sueños predecían el "
              "éxito {S7}.",
              "Una revisión sistemática de 2023 sobre 19 estudios más recientes, que cubrían 14 técnicas, "
              "encontró que la MILD era la más eficaz, y citó la SSILD entre las candidatas competitivas que "
              "necesitan replicarse {S6}."],
             []),
            ("Límites",
             ["La mayor parte de la evidencia sobre la SSILD viene de un solo estudio grande, con una semana de "
              "práctica y sueños lúcidos contados por los propios participantes {S7}. La revisión posterior "
              "pidió replicaciones antes de sacar conclusiones firmes {S6}. Y, como con toda técnica, ningún "
              "método funciona de forma fiable para todo el mundo {S5}."],
             []),
            ("¿MILD o SSILD?",
             ["La investigación no las distingue, así que elige según tu carácter. Si te gusta una intención "
              "clara y una escena que ensayar, prueba la [MILD](/es/guias/tecnica-mild-suenos-lucidos/). Si "
              "repetir una frase te parece un esfuerzo, o tu mente se dispersa cuando imaginas, puede que la "
              "SSILD te vaya mejor. Combinarlas en la misma noche no añadió nada en el estudio {S7}: elige una "
              "y mantenla unas semanas."],
             []),
        ],
        "faq": [
            ("¿Qué significa SSILD?",
             "Son las siglas de Senses Initiated Lucid Dream, sueño lúcido iniciado por los sentidos. El "
             "método SSILD consiste en pasar la atención por la vista, el oído y el tacto durante un "
             "despertar nocturno, y luego dejarse dormir."),
            ("¿Cuántos ciclos debo hacer?",
             "La descripción habitual es unos cuantos ciclos rápidos y luego varios lentos. No hay un número "
             "probado; no cuentes con precisión, y para cuando sientas que llega el sueño."),
            ("¿Y si me duermo durante los ciclos?",
             "Está bien. Dormirse rápido después de la técnica iba de la mano del éxito en el estudio más grande "
             "{S7}."),
            ("¿Puedo hacer la SSILD al acostarme?",
             "Puedes, pero se probó tras un despertar nocturno, unas cinco horas después de dormirse {S7}, cuando "
             "las fases en las que se sueña son más largas."),
            ("¿Puedo combinar la SSILD con la MILD?",
             "Un híbrido MILD/SSILD no añadió nada en el estudio más grande {S7}. Elige la que prefieras."),
            ("¿La SSILD incluye ejercicios de respiración?",
             "No. Solo lleva la atención por la vista, el oído y el tacto, así que sirve para quienes prefieren "
             "no ocuparse de su respiración."),
        ],
    }

    ES["guides"]["reality_checks"] = {
        "slug": "funcionan-las-pruebas-de-realidad",
        "nav": "Pruebas de realidad",
        "card": "Pruebas de realidad: las más populares, qué encontraron los estudios y cuándo pueden ayudar "
                "aún así.",
        "title": "¿Funcionan las pruebas de realidad? | Onira",
        "desc": "Las pruebas de realidad son el consejo sobre sueños lúcidos más popular en internet. Qué son, "
                "qué encontraron dos grandes estudios y cuándo valen la pena.",
        "h1": "Pruebas de realidad: ¿funcionan?",
        "lede": "Leer un texto dos veces, empujar un dedo contra la palma, mirar un reloj: las pruebas de "
                "realidad son lo primero que encuentra casi todo el mundo al informarse sobre el sueño lúcido. La "
                "investigación les da un lugar modesto.",
        "answer": "Por sí solas, no mucho. En dos de los estudios más grandes, las pruebas de realidad solas "
                  "fueron la técnica menos eficaz {S9} y no funcionaron en una semana de práctica {S7}. Aun así "
                  "pueden ayudar como parte de una práctica combinada: el grupo que las unió a un despertar "
                  "nocturno y a la MILD registró sueños lúcidos en el 17,4 % de las noches de la semana de "
                  "práctica, frente al 9,4 % de la semana anterior {S7}. Si solo tienes tiempo para una técnica, "
                  "elige la MILD.",
        "level": "advanced",
        "parent": "what_is_lucid",
        "safety_box": True,
        "sources": sources("S9", "S7", "S5", "S6"),
        "cta": cta,
        "sections": [
            ("Qué son las pruebas de realidad",
             ["Una prueba de realidad es una comprobación breve, hecha varias veces al día, de si estás soñando. "
              "La idea es que un hábito practicado a menudo durante la vigilia pasará a los sueños: una noche "
              "harás la prueba dentro de un sueño, fallará, y te darás cuenta de que estás soñando.",
              "Es una idea atractiva y fácil de explicar, y probablemente por eso es el consejo más repetido en "
              "internet. La cuestión es si funciona."],
             []),
            ("Las pruebas más populares",
             ["Las habituales se basan en cosas que tienden a comportarse de forma rara en los sueños. Leer un "
              "texto, apartar la mirada y volver a leerlo, para ver si ha cambiado. Empujar un dedo contra la "
              "palma de la otra mano, para ver si la atraviesa. Mirar un reloj dos veces, para ver si la hora "
              "tiene sentido.",
              "Que sepamos, ningún estudio ha comparado unas pruebas con otras, así que no hay una prueba «mejor». "
              "Elige una o dos que puedas hacer con discreción, en cualquier sitio."],
             []),
            ("Método, si las haces",
             [],
             ["Elige una o dos pruebas y quédate con ellas; cambiar cada día dispersa tu atención.",
              "Átalas a momentos en lugar de a un temporizador: cuando algo te sorprende, cuando cruzas una "
              "puerta, cuando coges el teléfono.",
              "Hazte la pregunta de verdad: «¿Estoy soñando ahora mismo?» Busca a tu alrededor algo raro antes de "
              "responder. Una prueba hecha de forma mecánica difícilmente volverá dentro de un sueño.",
              "Anota en tu [diario](/es/guias/diario-de-suenos-metodo/) lo que se repite en tus sueños. Hacer una "
              "prueba cuando te encuentras con alguno de esos elementos estando despierto vincula el hábito a "
              "tus propios sueños.",
              "Combínalas con una práctica nocturna, la MILD tras un breve despertar, unas pocas noches por "
              "semana. Ese es el contexto en el que formaron parte de un resultado {S7, S9}."]),
            ("Evidencia",
             ["Un estudio australiano con 169 personas comparó las pruebas de realidad, despertar y volver a la "
              "cama y la MILD. Las tres juntas aumentaron los sueños lúcidos; las pruebas de realidad solas "
              "fueron las menos eficaces {S9}.",
              "El International Lucid Dream Induction Study (355 participantes, una semana de referencia y luego "
              "una semana de práctica) encontró que las pruebas de realidad no eran eficaces en una semana. En "
              "el grupo que combinó pruebas de realidad, despertar y volver a la cama y MILD, se registraron "
              "sueños lúcidos en el 17,4 % de las noches de la semana de práctica, frente al 9,4 % de la semana "
              "de referencia {S7}.",
              "Las revisiones apuntan en la misma dirección: ninguna técnica induce sueños lúcidos de forma "
              "fiable {S5}, y entre las técnicas estudiadas en la última década, la MILD fue la que mejor salió "
              "{S6}."],
             []),
            ("Cuándo pueden ayudar aún así",
             ["Como parte de una práctica combinada. Las pruebas de realidad estaban en el grupo combinado que "
              "mejoró {S7}, aunque por sí solas hicieran poco. No cuestan nada de noche, llevan unos segundos y "
              "entrenan el hábito de notar lo raro, que es lo que la MILD ensaya en la imaginación.",
              "Si te gustan, mantenlas como complemento. Si te resultan una carga, déjalas y pon el esfuerzo en "
              "recordar tus sueños y en una técnica nocturna."],
             []),
            ("Límites",
             ["La evidencia cubre periodos cortos, una semana de práctica en el estudio más grande {S7}, así que "
              "no puede descartarse un efecto más lento a lo largo de meses. Los sueños lúcidos los contaban los "
              "propios participantes. Y dentro del grupo combinado, la parte de cada técnica no puede separarse "
              "con exactitud {S7, S9}."],
             []),
            ("Un veredicto honesto",
             ["Las pruebas de realidad no son inútiles, pero no son el método que a menudo se presenta. Por sí "
              "solas hicieron poco en los mejores estudios; su lugar está junto a una técnica nocturna, no en su "
              "lugar. Si tienes poco tiempo, dedícalo a recordar tus sueños y a la "
              "[MILD](/es/guias/tecnica-mild-suenos-lucidos/)."],
             []),
        ],
        "faq": [
            ("¿Cuál es la mejor prueba de realidad?",
             "Que sepamos, ningún estudio las compara. Elige una que puedas hacer en cualquier sitio, y hazla con "
             "atención de verdad."),
            ("¿Cuántas pruebas de realidad al día?",
             "No hay un número probado. Unas cuantas pruebas atentas, atadas a momentos de tu día, son más útiles "
             "que docenas hechas en piloto automático."),
            ("¿Funcionan las pruebas de realidad por sí solas?",
             "No en los mejores estudios: las menos eficaces en uno {S9}, sin efecto en una semana en el otro "
             "{S7}."),
            ("¿Pueden ser perjudiciales las pruebas de realidad?",
             "No restan sueño. Pero si comprobar te hace dudar de lo que es real cuando estás despierto, o te "
             "genera ansiedad, para, y habla con un profesional si la sensación persiste."),
            ("Entonces, ¿por qué se recomiendan en todas partes?",
             "Son fáciles de explicar y no necesitan despertarse de noche. La investigación solo las respalda "
             "como parte de una práctica combinada {S7}."),
        ],
    }

    ES["guides"]["hypnosis_lucid"] = {
        "slug": "hipnosis-y-suenos-lucidos",
        "nav": "Hipnosis y sueños lúcidos",
        "card": "Hipnosis y sueños lúcidos: lo que muestran los estudios, lo que no y lo que afirma Onira.",
        "title": "Hipnosis y sueños lúcidos: qué dice la ciencia | Onira",
        "desc": "¿Puede la hipnosis provocar sueños lúcidos? Qué encontraron un estudio de 1984 y una "
                "replicación rigurosa de 2023, qué no muestran y qué afirma Onira.",
        "h1": "Hipnosis y sueños lúcidos: lo que muestra la investigación",
        "lede": "Onira es una app de hipnosis, así que esta página nos importa más que la mayoría. Dice "
                "claramente lo que encontró la investigación sobre la hipnosis y el sueño lúcido, incluido el "
                "resultado que no favorece a la hipnosis.",
        "answer": "No se ha demostrado que la hipnosis produzca más sueños lúcidos que la misma técnica sin ella. "
                  "Un pequeño estudio de 1984 contó resultados llamativos con la sugestión poshipnótica {S10}, "
                  "pero una replicación de laboratorio más rigurosa en 2023 encontró que una señal sonora durante "
                  "el sueño ayudaba mientras que la hipnosis no añadía nada: el 3 %, el 6 % y el 6 % de los "
                  "relatos de sueños fueron lúcidos en las condiciones de control, señal sonora e hipnosis {S11}. "
                  "Lo que la hipnosis puede ofrecer es una forma cómoda de relajarte, fijar la intención y "
                  "ensayarla.",
        "level": "advanced",
        "parent": "what_is_lucid",
        "safety_box": True,
        "sources": sources("S10", "S11", "S5", "S4", "S6", "S7"),
        "cta": cta,
        "sections": [
            ("La idea: una sugestión que actúa más tarde",
             ["Una sugestión poshipnótica es una sugestión dada durante la hipnosis que debe hacer efecto "
              "después. Aplicada al sueño lúcido, sería algo así como: «esta noche, cuando pase algo raro en un "
              "sueño, te darás cuenta de que estás soñando».",
              "La idea es antigua y atractiva, y una revisión sistemática de 2012 incluyó la sugestión "
              "poshipnótica entre los métodos prometedores pero sin confirmar {S5}. Dos estudios la probaron "
              "directamente."],
             []),
            ("El estudio de 1984",
             ["La tesis de J. R. Dane en la Universidad de Virginia, de la que se publicó un resumen en Lucidity "
              "Letter, comparó dos grupos de 15 personas: uno recibió instrucciones para el sueño lúcido estando "
              "despierto, el otro las mismas instrucciones más una sugestión poshipnótica. Contó resultados "
              "llamativos para el grupo con hipnosis {S10}.",
              "Este resultado se cita a menudo, pero no puede soportar mucho peso: dos grupos pequeños, una tesis "
              "en lugar de un artículo revisado por pares, y solo un resumen disponible."],
             []),
            ("La replicación de 2023",
             ["Peters, Erlacher, Müller y Schredl llevaron a cabo un estudio de laboratorio más riguroso, "
              "publicado en Somnologie. Durante el sueño, los participantes oían una señal acústica que decía "
              "«estás soñando» o una señal neutra (su propio nombre), con o sin un refuerzo hipnótico previo "
              "{S11}.",
              "La señal acústica dio más sueños lúcidos que la neutra. El refuerzo hipnótico no añadió nada. Con "
              "criterios estrictos, la lucidez apareció en el 3 % de los relatos de sueños en la condición de "
              "control, el 6 % con la señal acústica y el 6 % con hipnosis {S11}.",
              "Dicho de otro modo, lo que importó fue una señal que llegaba a la persona dormida durante el "
              "sueño, no la hipnosis. E incluso con esa señal, los sueños lúcidos siguieron siendo raros con "
              "criterios estrictos."],
             []),
            ("Lo que muestran los estudios, y lo que no",
             ["Muestran que en la prueba más rigurosa hasta la fecha, la hipnosis no añadió sueños lúcidos a la "
              "misma sugestión sin ella {S11}. Es el resultado que sigue la forma de expresarse de Onira.",
              "No muestran que la hipnosis sea inútil para todo lo que rodea al sueño lúcido. Nadie ha medido si "
              "una sesión de hipnosis hace la MILD más fácil de practicar, más agradable o más fácil de mantener "
              "durante semanas. Tampoco un solo estudio de laboratorio es la última palabra. Pero hasta que "
              "llegue mejor evidencia, la postura honesta es que la hipnosis es una forma de hacer una técnica, "
              "no una forma de mejorar sus resultados."],
             []),
            ("Hipnosis y recordar los sueños",
             ["La hipnosis también se ha usado para recordar los sueños. Deirdre Barrett, psicóloga de Harvard, "
              "ha descrito cómo daba sugestiones directas para recordar los sueños a personas que rara vez los "
              "recuerdan {S4}. Son observaciones clínicas, no un ensayo controlado: muestran un uso, no un efecto "
              "demostrado."],
             []),
            ("Cómo encaja la hipnosis con las técnicas que funcionan",
             ["La técnica mejor estudiada, la MILD, fue la más eficaz en una revisión de los estudios de la "
              "última década {S6}. Su núcleo es una intención y un ensayo mental: imaginarte de vuelta en un "
              "sueño, notar algo raro, darte cuenta de que es un sueño. Es justo lo que una sesión de hipnosis "
              "ofrece de forma natural. La SSILD, que funcionó tan bien como la MILD en el estudio más grande "
              "{S7}, es un ciclo pausado de atención por los sentidos, que un narrador puede guiar.",
              "Y en ese estudio, dormirse rápido después de la técnica iba de la mano del éxito {S7}. Una sesión "
              "que termina dejándote dormir, en lugar de despertarte, encaja con eso."],
             []),
            ("Método: una práctica de MILD guiada por la hipnosis",
             ["Si quieres combinar las dos, esta es la forma que recomendamos, durante un breve despertar tras "
              "unas cinco horas de sueño, unas pocas noches por semana:"],
             ["Acomódate y relájate: una inducción corta, o tu propia rutina de "
              "[autohipnosis](/es/guias/aprender-autohipnosis/).",
              "Recuerda con detalle el sueño del que acabas de despertar.",
              "Fija la intención: «la próxima vez que sueñe, recordaré que estoy soñando».",
              "Ensaya: imagínate de vuelta en el sueño, notando un detalle raro y dándote cuenta, con calma, de "
              "que es un sueño.",
              "Deja que la sesión se funda en el sueño, sin despertar al final."]),
            ("Lo que Onira afirma y lo que no",
             ["Onira usa la hipnosis para lo que hace bien aquí: relajarte, fijar la intención con claridad, "
              "ensayarla y dejarte dormir. No afirmamos que la hipnosis haga los sueños lúcidos más probables que "
              "la misma técnica sin ella, no prometemos un sueño lúcido ninguna noche y no ofrecemos sustancias "
              "ni suplementos.",
              "Si lees en otro sitio que la hipnosis es un atajo hacia los sueños lúcidos, comprueba la fuente. "
              "El estudio más riguroso que conocemos dice lo contrario {S11}."],
             []),
        ],
        "faq": [
            ("¿La hipnosis puede darme sueños lúcidos?",
             "No se ha demostrado. En el estudio más riguroso, el refuerzo hipnótico no añadió nada a la misma "
             "señal sin él {S11}. La hipnosis puede ayudarte a relajarte, fijar la intención y ensayarla."),
            ("¿Está equivocado el estudio de 1984?",
             "No podemos decirlo. Contó resultados llamativos con dos grupos de 15 personas {S10}, pero era una "
             "tesis conocida a través de un resumen, y la replicación más rigurosa de 2023 no encontró efecto de "
             "la hipnosis {S11}."),
            ("¿La hipnosis es el mismo estado que un sueño lúcido?",
             "No. La hipnosis se practica despierto, con la atención concentrada; un sueño lúcido ocurre durante "
             "el sueño. La hipnosis puede llevarte hacia el sueño, y por eso una sesión puede terminar dejándote "
             "dormir."),
            ("¿La hipnosis puede ayudarme a recordar mis sueños?",
             "Las sugestiones hipnóticas para recordar los sueños se han usado en la práctica clínica, también "
             "con personas que rara vez los recuerdan {S4}. Es experiencia clínica, no un ensayo."),
            ("¿Por qué Onira usa entonces la hipnosis para los sueños?",
             "Porque las técnicas con mejor evidencia piden relajación, una intención y un ensayo mental "
             "{S6, S7}, y una sesión guiada es una forma cómoda de hacer las tres cosas. Decimos lo que hace, y "
             "nada más."),
        ],
    }

    ES["guides"]["tlr"] = {
        "slug": "sonidos-y-suenos-lucidos-tlr",
        "nav": "Señales sonoras durante el sueño (TLR)",
        "card": "Señales sonoras durante el sueño (TLR): cómo funciona, los estudios en laboratorio y en casa, y "
                "lo que puede hacer un teléfono.",
        "title": "Señales sonoras para sueños lúcidos (TLR) | Onira",
        "desc": "Reactivación dirigida de la lucidez (TLR): un sonido aprendido antes de dormir y repetido en la "
                "fase en que se sueña. Estudios, límites y qué hace un teléfono.",
        "h1": "Señales sonoras durante el sueño (TLR): el método más reciente",
        "lede": "El enfoque más reciente del sueño lúcido no depende solo de lo que haces antes de dormir: envía "
                "un recordatorio dentro del propio sueño. Los primeros resultados son prometedores, y el método "
                "sigue siendo experimental.",
        "answer": "La reactivación dirigida de la lucidez (TLR, «targeted lucidity reactivation») asocia un "
                  "sonido, a veces con una luz, a un breve ejercicio de disposición lúcida antes de dormir, y "
                  "luego lo reproduce suavemente durante la fase en la que se sueña para que lo reconozcas dentro "
                  "del sueño. En una siesta en laboratorio, el 50 % de los participantes que recibieron las "
                  "señales tuvo un sueño lúcido verificado, frente al 17 % sin señales {S12}; con una app en casa, "
                  "los sueños lúcidos pasaron de 0,74 a 2,11 por semana de media {S15}. Prometedor, todavía "
                  "experimental.",
        "level": "advanced",
        "parent": "what_is_lucid",
        "safety_box": True,
        "sources": sources("S12", "S15", "S11"),
        "cta": cta,
        "sections": [
            ("Cómo funciona",
             ["Antes de dormir, haces un ejercicio pensado para ponerte en una disposición lúcida mientras suena "
              "un sonido concreto (y en algunos estudios se enciende una luz). La señal queda asociada a esa "
              "disposición. Más tarde, durante la fase en la que se sueña (REM), la misma señal se reproduce "
              "suavemente. El objetivo es que la persona la reconozca dentro del sueño y se acuerde de "
              "preguntarse si esto es un sueño {S12, S15}.",
              "El nombre lo dice: la señal reactiva, en un momento elegido, lo que se entrenó antes de dormir."],
             []),
            ("Método, tal como lo aplicaron los estudios",
             ["Así funcionaban los protocolos de investigación. Es una descripción, no instrucciones para usar "
              "en casa."],
             ["Antes de dormir: una sesión de entrenamiento en la que suena la señal mientras el participante "
              "practica el ejercicio de disposición lúcida {S12, S15}.",
              "Durante el sueño: la señal se reproduce suavemente. En el laboratorio se registraba el sueño para "
              "poder reproducir la señal durante la fase en la que se sueña {S12}; en casa, una app de teléfono "
              "la reproducía sin conocer la fase del sueño {S15}.",
              "En el sueño: la persona puede reconocer la señal y darse cuenta de que está soñando.",
              "En el laboratorio, un sueño lúcido se confirmaba con una señal que la persona dormida hacía desde "
              "dentro del sueño {S12}."]),
            ("El estudio de laboratorio",
             ["Carr, Konkoly, Mallett y sus colegas probaron la TLR durante una siesta matinal en el laboratorio. "
              "Entre los participantes que recibieron las señales durante el sueño, el 50 % tuvo un sueño lúcido "
              "verificado por la señal, frente al 17 % de quienes no recibieron señales durante el sueño. La "
              "muestra era pequeña {S12}."],
             []),
            ("El estudio en casa",
             ["Konkoly, Whitmore, Mallett, Mazurek y Paller llevaron el método a casa, con una app de teléfono y "
              "sin registro de las fases del sueño. De media, los sueños lúcidos pasaron de 0,74 a 2,11 por "
              "semana. En noches alternas, la señal entrenada funcionó mejor que señales de control o que la "
              "ausencia de señales: el 17 % frente al 5 % de los participantes en una de las comparaciones {S15}."],
             []),
            ("Un resultado cercano",
             ["Un estudio de laboratorio de 2023 encontró algo parecido: una señal hablada durante el sueño, "
              "«estás soñando», dio más sueños lúcidos que una señal neutra, mientras que añadir hipnosis antes "
              "no ayudó {S11}. En ese estudio, lo que importó fue la señal durante el sueño; la hipnosis, no."],
             []),
            ("Límites",
             ["La muestra del laboratorio era pequeña {S12}. En casa, los propios autores señalan dos límites: "
              "sin registro de las fases del sueño, la app no puede apuntar a la fase en la que se sueña, y las "
              "señales pueden despertar a la persona {S15}. Las cifras en casa son medias, y estos son solo los "
              "primeros estudios del método."],
             []),
            ("Lo que un teléfono puede hacer y lo que no",
             ["Un teléfono puede llevar a cabo el entrenamiento antes de dormir y reproducir la señal durante la "
              "noche. Eso hace de la TLR el método «tecnológico» más prometedor, y el único que un teléfono puede "
              "hacer en parte.",
              "Lo que no puede hacer, sin una forma de medir las fases del sueño, es saber cuándo estás en la "
              "fase en la que se sueña. Una señal reproducida en mal momento puede no hacer nada, y una señal "
              "demasiado fuerte puede despertarte {S15}, lo que resta sueño como cualquier despertar nocturno. "
              "Onira no ofrece señales sonoras hoy."],
             []),
        ],
        "faq": [
            ("¿Puedo probar la TLR en casa?",
             "El estudio en casa usó una app de investigación {S15}. No conocemos evidencia sobre otras apps, así "
             "que toma cualquier montaje casero como un experimento, mantén el sonido bajo y para si te despierta."),
            ("¿El sonido me despertará?",
             "Puede: los autores del estudio en casa citan el despertar del usuario como un límite {S15}. Es la "
             "principal contrapartida de reproducir señales sin conocer la fase del sueño."),
            ("¿La TLR es mejor que la MILD?",
             "No se han comparado directamente en los estudios en los que nos basamos. La TLR añade una señal "
             "durante el sueño a un ejercicio antes de dormir; los resultados hasta ahora son prometedores, pero "
             "vienen de estudios pequeños o iniciales {S12, S15}."),
            ("¿Es lo mismo que escuchar hipnosis mientras duermes?",
             "No. La TLR usa una señal breve asociada a un ejercicio de entrenamiento. En un estudio cercano, una "
             "señal durante el sueño ayudó y la hipnosis no añadió nada {S11}."),
            ("¿Es seguro?",
             "Los estudios no detallaron los riesgos. Las señales que te despiertan restan sueño, así que se "
             "aplican las precauciones para la práctica nocturna de abajo."),
        ],
    }

    ES["guides"]["lucid_risks"] = {
        "slug": "riesgos-de-los-suenos-lucidos-estudios",
        "nav": "Riesgos de los sueños lúcidos: los estudios",
        "card": "Los riesgos de entrenar los sueños lúcidos, estudio por estudio: sueño, disociación, parálisis "
                "del sueño, pesadillas.",
        "title": "Riesgos de los sueños lúcidos: los estudios | Onira",
        "desc": "Los estudios sobre los riesgos de los sueños lúcidos: sueño fragmentado, disociación, parálisis "
                "del sueño, pesadillas. Qué muestran y cómo valorarlos.",
        "h1": "Riesgos de los sueños lúcidos: qué dicen los estudios",
        "lede": "La página para principiantes sobre la seguridad da la respuesta práctica. Esta repasa los "
                "estudios en los que se apoya, lo que encontró cada uno y cuánto peso puede soportar.",
        "answer": "El principal coste conocido es el sueño: las técnicas basadas en despertares nocturnos lo "
                  "fragmentan por definición {S16}. En un estudio que siguió a un grupo de personas durante dos "
                  "meses, la inducción deliberada predecía más síntomas de disociación y de esquizotipia, mientras "
                  "que la frecuencia de los sueños lúcidos no estaba ligada a la psicopatología {S17}. La parálisis "
                  "del sueño y el sueño lúcido tienden a ir juntos {S21}. La evidencia es preliminar y dispar "
                  "{S18}: suficiente para ser prudente, no para alarmarse.",
        "level": "advanced",
        "parent": "lucid_safe",
        "safety_box": True,
        "sources": sources("S16", "S17", "S18", "S21", "S19", "S13", "S14"),
        "cta": cta,
        "sections": [
            ("Dos preguntas distintas",
             ["«¿Es arriesgado el sueño lúcido?» mezcla dos preguntas. Una trata de tener sueños lúcidos, algo "
              "que alrededor de la mitad de los adultos ha vivido al menos una vez {S14}. La otra trata de "
              "entrenarlos a propósito, con despertares nocturnos, técnicas y semanas de esfuerzo.",
              "La investigación hasta ahora separa las dos, y la diferencia importa: los costes encontrados se "
              "refieren al entrenamiento deliberado, no a los sueños lúcidos en sí {S17}."],
             []),
            ("Sueño fragmentado",
             ["Las técnicas con más respaldo se practican durante un despertar nocturno, que interrumpe el sueño "
              "por definición. Vallat y Ruby sostienen que la atención puesta en los beneficios del sueño lúcido "
              "ha dejado de lado los riesgos de inducirlo a propósito con frecuencia, empezando por la alteración "
              "del sueño {S16}.",
              "Es el coste que paga, en alguna medida, todo el que entrena. Por eso aconsejamos no más de dos o "
              "tres noches por semana, y ninguna durante un insomnio."],
             []),
            ("Disociación y esquizotipia",
             ["Aviram y Soffer-Dudek estudiaron a 187 personas, 78 de las cuales fueron seguidas dos meses "
              "después. Los intentos deliberados de inducir sueños lúcidos predecían un aumento de la disociación "
              "(sentirte desconectado de ti mismo o de tu entorno) y de la esquizotipia (una tendencia a "
              "percepciones y creencias inusuales) a lo largo de esos dos meses. La frecuencia de los sueños "
              "lúcidos en sí no estaba ligada a la psicopatología, y la intensidad de los sueños lúcidos estaba "
              "inversamente relacionada con varios síntomas {S17}.",
              "En un comentario posterior, Soffer-Dudek se pregunta si los sueños lúcidos nos hacen bien y "
              "califica la evidencia de dispar {S18}. Leídos juntos: no se ha demostrado que los sueños lúcidos "
              "perjudiquen, pero perseguirlos a propósito puede no convenir a todo el mundo, sobre todo a las "
              "personas propensas a la disociación."],
             []),
            ("Parálisis del sueño",
             ["La parálisis del sueño es despertar mentalmente mientras el cuerpo sigue en la inmovilidad de la "
              "fase en la que se sueña, a veces con imágenes vívidas y aterradoras. En una encuesta a 1.928 "
              "personas, Denis y Poerio encontraron que la frecuencia de la parálisis del sueño y la de los "
              "sueños lúcidos estaban relacionadas positivamente, sobre todo en los episodios con sensaciones "
              "vestibulomotoras (sensaciones de movimiento, como flotar). Las experiencias disociativas "
              "predecían ambas {S21}.",
              "Un vínculo en una encuesta no demuestra que una cosa cause la otra. Pero si la parálisis del sueño "
              "te asusta, es una buena razón para no entrenar. Pasa sola; concentrarte en un pequeño movimiento, "
              "un dedo de la mano o del pie, o en un sonido de la habitación puede ayudar a que termine. Ese "
              "consejo es práctica habitual, no evidencia de ensayos. Los episodios frecuentes o que asustan "
              "merecen la atención de un médico."],
             []),
            ("Pesadillas y terapia con sueños lúcidos",
             ["El sueño lúcido se estudia como tratamiento de las pesadillas. Una revisión de 2019 encontró 10 "
              "estudios, en su mayoría casos clínicos, y calificó la evidencia de escasa e inconsistente {S19}.",
              "Así que sigue siendo investigación, no un tratamiento para probar por tu cuenta. Las pesadillas "
              "recurrentes, sobre todo tras un hecho traumático, merecen la atención de un médico o de un "
              "especialista del sueño; Onira no ofrece sesiones para las pesadillas."],
             []),
            ("Lo que los estudios no muestran",
             ["No muestran que los sueños lúcidos en sí sean perjudiciales. En el estudio de seguimiento, la "
              "frecuencia de los sueños lúcidos no estaba ligada a la psicopatología, y los sueños lúcidos más "
              "intensos iban con menos síntomas {S17}. La mayoría de los resultados son asociaciones procedentes "
              "de encuestas, que no pueden decir qué causa qué {S18, S21}.",
              "Tampoco muestran que entrenar sea seguro para todo el mundo. El seguimiento a dos meses incluyó a "
              "78 personas {S17}: una señal de alerta que merece tomarse en serio, no una medida del riesgo."],
             []),
            ("Sustancias",
             ["Algunas sustancias se venden o se comentan como ayudas para el sueño lúcido. Son terreno médico: "
              "habla con un médico. Onira no ofrece nada de eso."],
             []),
            ("Cómo valorarlo",
             ["Una forma sensata de llevar la investigación a la práctica:"],
             ["Empieza por recordar tus sueños. No se conoce ningún inconveniente, y recordar bien va primero de "
              "todos modos.",
              "Revisa las contraindicaciones del recuadro de abajo. Si alguna te afecta, no entrenes.",
              "Si entrenas, limita los despertares nocturnos a dos o tres noches por semana, nunca antes de un "
              "día en que debas conducir temprano o estar plenamente alerta.",
              "Vigila tres señales: duermes peor, la práctica te genera ansiedad, o empieza a costarte distinguir "
              "los sueños de la vida despierta.",
              "Si aparece una, deja la práctica nocturna y habla con un profesional. Conserva el diario si te "
              "gusta."]),
            ("Los beneficios, en pocas palabras",
             ["La gente usa los sueños lúcidos para disfrutar del sueño, para ensayar un movimiento o para "
              "explorar una idea {S13}. La investigación sobre estos usos es incipiente, así que son razones por "
              "las que la gente practica, no beneficios demostrados que poner frente a los costes."],
             []),
        ],
        "faq": [
            ("¿El sueño lúcido puede hacerte perder el contacto con la realidad?",
             "La investigación no muestra que los sueños lúcidos lo hagan. Sí relaciona el entrenamiento "
             "deliberado con más disociación en algunas personas {S17}. Si empieza a costarte distinguir los "
             "sueños de la vida despierta, para y habla con un profesional."),
            ("¿El sueño lúcido es malo para el descanso?",
             "No se sabe que los sueños lúcidos en sí perjudiquen el descanso. El entrenamiento que te despierta "
             "por la noche sí resta sueño {S16}, y por eso proponemos dos o tres noches por semana como máximo."),
            ("¿Es peligrosa la parálisis del sueño?",
             "Asusta más de lo que se sabe que sea peligrosa, y pasa sola. Está ligada al sueño lúcido {S21}. Si "
             "los episodios son frecuentes o te asustan, habla con un médico, y no entrenes los sueños lúcidos."),
            ("¿El sueño lúcido puede curar las pesadillas?",
             "Se está estudiando, pero la evidencia es escasa e inconsistente {S19}. Para las pesadillas "
             "recurrentes, consulta a un médico o a un especialista del sueño."),
            ("¿Y la galantamina o los suplementos?",
             "Son terreno médico. Habla con un médico; Onira no ofrece nada de eso."),
        ],
    }
